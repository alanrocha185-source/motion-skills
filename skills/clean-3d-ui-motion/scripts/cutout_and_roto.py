"""
Clean 3D UI Motion — Precision Cutout & Temporally Smoothed Rotoscoping CLI.

Usage:
  # Still cutout (halo-free + optional contact shadow + checkerboard QA)
  python cutout_and_roto.py cutout --input photo.jpg --output out.png --model birefnet-general --erode 1 --shadow

  # Video rotoscoping (frame-by-frame sequential CPU + temporal alpha smoothing -> PNG RGBA + ProRes 4444 .mov)
  python cutout_and_roto.py roto --input clip.mp4 --outdir ./roto_out --model u2net_human_seg --erode 1 --temporal-window 3
"""

import argparse
import os
import subprocess
import numpy as np
import cv2
from PIL import Image, ImageFilter
from rembg import remove, new_session


def refine_alpha(rgba: np.ndarray, alpha_thresh: int = 110, erode_px: int = 1, keep_largest: bool = False) -> np.ndarray:
    """Clean white halos via gentle alpha erosion + soft feather + optional main-contour isolation."""
    out = rgba.copy()
    alpha = out[:, :, 3]

    if keep_largest:
        mask = (alpha > alpha_thresh).astype(np.uint8)
        num_labels, labels, stats, _ = cv2.connectedComponentsWithStats(mask, connectivity=8)
        if num_labels > 1:
            largest_label = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
            keep_mask = (labels == largest_label).astype(np.uint8)
            alpha = (alpha * keep_mask).astype(np.uint8)

    if erode_px > 0:
        kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * erode_px + 1, 2 * erode_px + 1))
        eroded = cv2.erode(alpha, kernel, iterations=1)
        alpha = cv2.GaussianBlur(eroded, (3, 3), 0.7)

    # Zero out near-transparent dust pixels
    alpha[alpha < 12] = 0
    out[:, :, 3] = alpha
    return out


def add_studio_shadow(pil_rgba: Image.Image, offset=(0, 18), blur_radius=26, opacity=0.28) -> Image.Image:
    """Add soft studio elevation shadow matching Apple/Fintech UI cards."""
    pad = blur_radius * 2 + max(abs(offset[0]), abs(offset[1]))
    w, h = pil_rgba.size
    canvas = Image.new("RGBA", (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    alpha = pil_rgba.split()[3]
    shadow = Image.new("RGBA", pil_rgba.size, (18, 22, 38, 255))
    shadow_alpha = alpha.point(lambda p: int(p * opacity))
    shadow.putalpha(shadow_alpha)
    shadow_layer = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    shadow_layer.paste(shadow, (pad + offset[0], pad + offset[1]))
    shadow_layer = shadow_layer.filter(ImageFilter.GaussianBlur(radius=blur_radius))
    canvas = Image.alpha_composite(canvas, shadow_layer)
    canvas.paste(pil_rgba, (pad, pad), pil_rgba)
    return canvas


def save_checkerboard_qa(pil_rgba: Image.Image, qa_path: str, cell: int = 20):
    """Render cutout over a checkerboard so halos or opaque boxes are immediately visible."""
    w, h = pil_rgba.size
    bg = Image.new("RGBA", (w, h), (220, 220, 226, 255))
    arr = np.array(bg)
    yy, xx = np.indices((h, w))
    dark = ((xx // cell) + (yy // cell)) % 2 == 1
    arr[dark] = [175, 175, 184, 255]
    checker = Image.fromarray(arr, mode="RGBA")
    comp = Image.alpha_composite(checker, pil_rgba).convert("RGB")
    comp.save(qa_path, quality=92)


def cmd_cutout(args):
    session = new_session(args.model, providers=["CPUExecutionProvider"])
    img = Image.open(args.input).convert("RGBA")
    cut = remove(img, session=session)
    rgba = refine_alpha(
        np.array(cut),
        alpha_thresh=args.thresh,
        erode_px=args.erode,
        keep_largest=args.keep_largest,
    )
    pil_out = Image.fromarray(rgba, mode="RGBA")

    # Tight crop to non-transparent bounding box with small breathing pad
    bbox = pil_out.getbbox()
    if bbox:
        pil_out = pil_out.crop(bbox)

    if args.shadow:
        pil_out = add_studio_shadow(pil_out)

    os.makedirs(os.path.dirname(os.path.abspath(args.output)), exist_ok=True)
    pil_out.save(args.output)

    qa_path = os.path.splitext(args.output)[0] + "_qa_checkerboard.jpg"
    save_checkerboard_qa(pil_out, qa_path)
    print(f"[OK] Cutout saved: {args.output}")
    print(f"[QA] Checkerboard saved: {qa_path}")


def cmd_roto(args):
    os.makedirs(args.outdir, exist_ok=True)
    frames_dir = os.path.join(args.outdir, "frames_rgba")
    os.makedirs(frames_dir, exist_ok=True)

    cap = cv2.VideoCapture(args.input)
    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    print(f"[ROTO] Input: {args.input} | {fps:.2f} fps | {total} frames | model={args.model}")

    # Always run sequentially on CPUExecutionProvider to prevent deadlocks
    session = new_session(args.model, providers=["CPUExecutionProvider"])

    raw_rgb = []
    raw_alpha = []
    idx = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        if args.max_frames and idx >= args.max_frames:
            break
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        pil_in = Image.fromarray(rgb)
        cut = remove(pil_in, session=session)
        rgba = refine_alpha(np.array(cut), alpha_thresh=args.thresh, erode_px=args.erode, keep_largest=args.keep_largest)
        raw_rgb.append(rgba[:, :, :3])
        raw_alpha.append(rgba[:, :, 3].astype(np.float32))
        idx += 1
        if idx % 10 == 0 or idx == total:
            print(f"  segmented {idx}/{total} frames...")
    cap.release()

    if not raw_rgb:
        raise RuntimeError("No frames decoded from input video.")

    # Temporal alpha smoothing (eliminates frame-to-frame edge flicker)
    n = len(raw_alpha)
    win = max(1, args.temporal_window)
    smoothed_alphas = []
    for i in range(n):
        if win == 1 or n < 3:
            smoothed_alphas.append(raw_alpha[i].astype(np.uint8))
        else:
            prev_a = raw_alpha[max(0, i - 1)]
            curr_a = raw_alpha[i]
            next_a = raw_alpha[min(n - 1, i + 1)]
            # Weighted temporal blend preserving crisp subject motion
            blended = (0.20 * prev_a + 0.60 * curr_a + 0.20 * next_a)
            smoothed_alphas.append(np.clip(blended, 0, 255).astype(np.uint8))

    # Write PNG RGBA sequence + sample checkerboard QA strip (up to 6 frames)
    qa_tiles = []
    qa_indices = set(np.linspace(0, n - 1, min(6, n)).astype(int).tolist())
    for i in range(n):
        rgba_out = np.dstack([raw_rgb[i], smoothed_alphas[i]])
        pil_f = Image.fromarray(rgba_out, mode="RGBA")
        pil_f.save(os.path.join(frames_dir, f"frame_{i:05d}.png"))
        if i in qa_indices:
            qa_tiles.append(pil_f)

    # Save QA contact sheet over checkerboard
    if qa_tiles:
        tw, th = 240, int(240 * qa_tiles[0].height / max(1, qa_tiles[0].width))
        sheet = Image.new("RGB", (tw * len(qa_tiles), th), (200, 200, 205))
        for k, tile in enumerate(qa_tiles):
            tmp = os.path.join(args.outdir, f"_tmp_qa_{k}.jpg")
            save_checkerboard_qa(tile.resize((tw, th), Image.LANCZOS), tmp, cell=14)
            sheet.paste(Image.open(tmp), (k * tw, 0))
            os.remove(tmp)
        qa_sheet = os.path.join(args.outdir, "roto_qa_checkerboard.jpg")
        sheet.save(qa_sheet, quality=90)
        print(f"[QA] Checkerboard strip saved: {qa_sheet}")

    # Pack into ProRes 4444 .mov with Alpha channel (ready for After Effects / Premiere)
    if not args.skip_mov:
        mov_path = os.path.join(args.outdir, "roto_alpha_prores4444.mov")
        cmd = [
            "ffmpeg", "-y",
            "-framerate", f"{fps:.6f}",
            "-i", os.path.join(frames_dir, "frame_%05d.png"),
            "-c:v", "prores_ks",
            "-profile:v", "4444",
            "-pix_fmt", "yuva444p10le",
            mov_path,
        ]
        subprocess.run(cmd, check=True)
        print(f"[OK] ProRes 4444 Alpha MOV saved: {mov_path}")


def main():
    p = argparse.ArgumentParser(description="Clean 3D UI Motion Cutout & Rotoscoping CLI")
    sub = p.add_subparsers(dest="cmd", required=True)

    p_cut = sub.add_parser("cutout", help="Halo-free static image cutout")
    p_cut.add_argument("--input", required=True)
    p_cut.add_argument("--output", required=True)
    p_cut.add_argument("--model", default="birefnet-general")
    p_cut.add_argument("--thresh", type=int, default=110)
    p_cut.add_argument("--erode", type=int, default=1)
    p_cut.add_argument("--keep-largest", action="store_true")
    p_cut.add_argument("--shadow", action="store_true")
    p_cut.set_defaults(func=cmd_cutout)

    p_roto = sub.add_parser("roto", help="Temporally smoothed video rotoscoping")
    p_roto.add_argument("--input", required=True)
    p_roto.add_argument("--outdir", required=True)
    p_roto.add_argument("--model", default="u2net_human_seg")
    p_roto.add_argument("--thresh", type=int, default=110)
    p_roto.add_argument("--erode", type=int, default=1)
    p_roto.add_argument("--keep-largest", action="store_true")
    p_roto.add_argument("--temporal-window", type=int, default=3)
    p_roto.add_argument("--max-frames", type=int, default=0)
    p_roto.add_argument("--skip-mov", action="store_true")
    p_roto.set_defaults(func=cmd_roto)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
