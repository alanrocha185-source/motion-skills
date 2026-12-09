"""
Commercial Brand Motion — Forensic Frame-by-Frame & Inner-Canvas ROI Analyzer.
Extracts:
- Full video/audio metadata + audio SFX transient timestamps
- Timestamped contact sheets (4–6fps) + 5-frame 1:1 sequential transition strips
- Inner-canvas ROI analysis (ignores dark device/laptop borders on screen-recorded Reels)
- Unpolluted K-Means brand HEX palettes, active effective FPS, beat durations,
  and Optical Flow Speed-Graph curve classifications (EXPO_OUT_SNAP / S_CURVE / WHIP_EXIT).

Usage:
  python analyze_brand_reference.py --input ref.mp4 --outdir ./ref_analysis
  python analyze_brand_reference.py --input reel.mp4 --outdir ./ref_analysis --roi 0.28,0.16,0.72,0.72 --active-end 25.0
"""

import argparse
import json
import subprocess
import wave
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageDraw


def kmeans_hex(bgr_stack, k=8):
    rgb = cv2.cvtColor(bgr_stack, cv2.COLOR_BGR2RGB).reshape(-1, 3).astype(np.float32)
    if len(rgb) > 60000:
        idx = np.linspace(0, len(rgb) - 1, 60000).astype(int)
        rgb = rgb[idx]
    criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 12, 1.0)
    _, labels, centers = cv2.kmeans(rgb, k, None, criteria, 3, cv2.KMEANS_PP_CENTERS)
    counts = np.bincount(labels.flatten(), minlength=k)
    order = np.argsort(-counts)
    total = float(len(labels))
    return [
        {"hex": f"#{int(centers[c][0]):02X}{int(centers[c][1]):02X}{int(centers[c][2]):02X}", "pct": round(counts[c] / total * 100, 1)}
        for c in order
    ]


def extract_audio_peaks(video_path: Path, tmp_wav: Path):
    try:
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-i", str(video_path), "-ac", "1", "-ar", "16000", str(tmp_wav)],
            check=True,
        )
        with wave.open(str(tmp_wav), "rb") as wf:
            raw = wf.readframes(wf.getnframes())
            sr = wf.getframerate()
        samples = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
        tmp_wav.unlink(missing_ok=True)
        if len(samples) == 0:
            return {"has_audio": False}
        win = int(sr * 0.05)
        rms = np.array([float(np.sqrt(np.mean(samples[i * win : (i + 1) * win] ** 2))) for i in range(len(samples) // win)])
        diff = np.diff(rms, prepend=rms[0])
        thr = max(0.05, float(np.percentile(diff, 92)))
        peaks = []
        for i in range(1, len(diff) - 1):
            if diff[i] > thr and diff[i] >= diff[i - 1] and diff[i] >= diff[i + 1]:
                t = round(i * 0.05, 2)
                if not peaks or t - peaks[-1]["t"] > 0.25:
                    peaks.append({"t": t, "rms": round(float(rms[i]), 3), "delta": round(float(diff[i]), 3)})
        return {"has_audio": True, "transient_count": len(peaks), "top_transients": sorted(peaks, key=lambda x: -x["delta"])[:15]}
    except Exception as e:
        return {"has_audio": False, "error": str(e)}


def analyze(path: Path, out_dir: Path, roi_box, active_end_s: float | None, sheet_fps: int):
    out_dir.mkdir(parents=True, exist_ok=True)
    probe = json.loads(
        subprocess.check_output(
            ["ffprobe", "-v", "error", "-print_format", "json", "-show_format", "-show_streams", str(path)],
            text=True,
        )
    )
    vstream = next((s for s in probe["streams"] if s["codec_type"] == "video"), {})
    dur = float(probe["format"]["duration"])
    num, den = map(float, vstream.get("r_frame_rate", "30/1").split("/"))
    fps = num / den if den else 30.0
    w, h = int(vstream.get("width", 0)), int(vstream.get("height", 0))
    end_s = min(dur, active_end_s) if active_end_s else dur

    # 1. Contact sheets
    fdir = out_dir / f"frames_{sheet_fps}fps"
    fdir.mkdir(exist_ok=True)
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-i", str(path), "-vf", f"fps={sheet_fps},scale=260:-2", str(fdir / "f_%04d.jpg")],
        check=True,
    )
    files = sorted(fdir.glob("f_*.jpg"))
    sheets = []
    if files:
        cols, rows = 6, 4
        with Image.open(files[0]) as im0:
            tw, th = im0.size
        for s_idx in range(0, len(files), cols * rows):
            chunk = files[s_idx : s_idx + cols * rows]
            sheet = Image.new("RGB", (cols * tw, rows * th), (12, 12, 15))
            draw = ImageDraw.Draw(sheet)
            for i, fp in enumerate(chunk):
                r, c = divmod(i, cols)
                with Image.open(fp) as im:
                    sheet.paste(im, (c * tw, r * th))
                draw.rectangle([c * tw + 2, r * th + 2, c * tw + 74, r * th + 22], fill=(0, 0, 0))
                draw.text((c * tw + 6, r * th + 5), f"{(s_idx + i) / float(sheet_fps):05.2f}s", fill=(255, 240, 80))
            sp = out_dir / f"sheet_{s_idx // (cols * rows) + 1:02d}.jpg"
            sheet.save(sp, quality=88)
            sheets.append(str(sp))

    # 2. Inner-canvas ROI Optical Flow, Effective FPS, Cuts & Palettes
    x1, y1, x2, y2 = int(w * roi_box[0]), int(h * roi_box[1]), int(w * roi_box[2]), int(h * roi_box[3])
    cap = cv2.VideoCapture(str(path))
    prev_gray, prev_hist = None, None
    idx, max_f = 0, int(end_s * fps)
    mads, p90s, cuts, color_samples = [], [], [], []

    while idx < max_f:
        ret, frame = cap.read()
        if not ret:
            break
        small = cv2.resize(frame[y1:y2, x1:x2], (160, 280))
        gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
        hsv = cv2.cvtColor(small, cv2.COLOR_BGR2HSV)
        hist = cv2.calcHist([hsv], [0, 1], None, [16, 8], [0, 180, 0, 256])
        cv2.normalize(hist, hist)
        if idx % max(1, int(round(fps * 0.25))) == 0:
            color_samples.append(small)
        if prev_gray is not None:
            mad = float(np.mean(np.abs(gray.astype(np.float32) - prev_gray.astype(np.float32))))
            hdiff = float(cv2.compareHist(prev_hist, hist, cv2.HISTCMP_BHATTACHARYYA))
            mads.append(mad)
            t = idx / fps
            if (hdiff > 0.35 or mad > 30.0) and (not cuts or t - cuts[-1]["t"] > 0.30):
                cuts.append({"frame": idx, "t": round(t, 2), "mad": round(mad, 1), "hdiff": round(hdiff, 2)})
            flow = cv2.calcOpticalFlowFarneback(prev_gray, gray, None, 0.5, 2, 11, 2, 5, 1.1, 0)
            mag = np.sqrt(flow[..., 0] ** 2 + flow[..., 1] ** 2)
            p90s.append(float(np.percentile(mag, 90)))
        prev_gray, prev_hist = gray, hist
        idx += 1
    cap.release()

    near_dup = sum(1 for m in mads if m < 0.6)
    eff_fps = round(fps * (1.0 - near_dup / max(1, len(mads))), 1)
    cut_times = [0.0] + [c["t"] for c in cuts] + [end_s]
    durs = [round(cut_times[i + 1] - cut_times[i], 2) for i in range(len(cut_times) - 1)]

    peaks = []
    for i in range(4, len(p90s) - 6):
        if p90s[i] > 8.0 and p90s[i] == max(p90s[i - 3 : i + 4]):
            pre = [round(x, 1) for x in p90s[i - 4 : i]]
            pk = round(p90s[i], 1)
            post = [round(x, 1) for x in p90s[i + 1 : i + 7]]
            ratio = (sum(post) + 1e-5) / (sum(pre) + 1e-5)
            shape = "EXPO_OUT_SNAP" if ratio > 1.5 else ("MATCH_VELOCITY_EXIT" if ratio < 0.6 else "AGGRESSIVE_S_CURVE")
            peaks.append({"frame": i + 1, "t": round((i + 1) / fps, 2), "peak_px": pk, "shape": shape, "curve": pre + [pk] + post})
    top_peaks = sorted(peaks, key=lambda x: -x["peak_px"])[:8]

    # 3. 1:1 5-frame transition strips around top 4 peaks
    strip_path = None
    strip_targets = sorted(top_peaks[:4], key=lambda x: x["t"])
    if strip_targets:
        cap = cv2.VideoCapture(str(path))
        sw, sh = 220, int(round(220 * h / max(1, w)))
        rows_imgs = []
        for pt in strip_targets:
            row = []
            for df in (-2, -1, 0, 1, 2):
                ff = max(0, pt["frame"] + df)
                cap.set(cv2.CAP_PROP_POS_FRAMES, ff)
                ret, frm = cap.read()
                if ret:
                    im = Image.fromarray(cv2.cvtColor(cv2.resize(frm, (sw, sh)), cv2.COLOR_BGR2RGB))
                    dr = ImageDraw.Draw(im)
                    dr.rectangle([2, 2, 130, 22], fill=(0, 0, 0))
                    dr.text((5, 5), f"f{ff} ({ff/fps:.2f}s)", fill=(0, 255, 180) if df == 0 else (255, 255, 255))
                    row.append(im)
            if len(row) == 5:
                rows_imgs.append(row)
        cap.release()
        if rows_imgs:
            strip = Image.new("RGB", (5 * sw, len(rows_imgs) * sh), (10, 10, 12))
            for ri, row in enumerate(rows_imgs):
                for ci, im in enumerate(row):
                    strip.paste(im, (ci * sw, ri * sh))
            strip_path = str(out_dir / "transition_strips.jpg")
            strip.save(strip_path, quality=90)

    report = {
        "source": str(path),
        "resolution": [w, h],
        "fps": round(fps, 2),
        "active_effective_fps": eff_fps,
        "duration_s": round(dur, 2),
        "active_end_s": round(end_s, 2),
        "roi_box": roi_box,
        "beats_count": len(durs),
        "median_beat_s": round(float(np.median(durs)), 2),
        "motion_pct": {
            "static_hold": round(sum(1 for x in p90s if x < 0.3) / max(1, len(p90s)) * 100, 1),
            "gentle_drift": round(sum(1 for x in p90s if 0.3 <= x < 2.0) / max(1, len(p90s)) * 100, 1),
            "smooth_glide": round(sum(1 for x in p90s if 2.0 <= x < 8.0) / max(1, len(p90s)) * 100, 1),
            "whip_burst": round(sum(1 for x in p90s if x >= 8.0) / max(1, len(p90s)) * 100, 1),
        },
        "brand_palette": kmeans_hex(np.vstack(color_samples), k=8) if color_samples else [],
        "audio": extract_audio_peaks(path, out_dir / "tmp.wav"),
        "cuts": cuts,
        "top_speed_peaks": top_peaks,
        "contact_sheets": sheets,
        "transition_strip": strip_path,
    }
    out_json = out_dir / "brand_forensic_report.json"
    out_json.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"[OK] {path.name}: effFPS={eff_fps} | beats={len(durs)} (med {report['median_beat_s']}s) | saved {out_json}")


def main():
    p = argparse.ArgumentParser(description="Commercial Brand Motion Forensic Analyzer")
    p.add_argument("--input", required=True, help="Path to reference MP4 video.")
    p.add_argument("--outdir", required=True, help="Output directory.")
    p.add_argument("--roi", default="0,0,1,1", help="Optional inner-canvas ROI x1,y1,x2,y2 (0..1).")
    p.add_argument("--active-end", type=float, default=None, help="Optional active end timestamp in seconds.")
    p.add_argument("--sheet-fps", type=int, default=4, help="Contact sheet FPS (default: 4).")
    args = p.parse_args()
    roi = tuple(float(v) for v in args.roi.split(","))
    analyze(Path(args.input), Path(args.outdir), roi, args.active_end, args.sheet_fps)


if __name__ == "__main__":
    main()
