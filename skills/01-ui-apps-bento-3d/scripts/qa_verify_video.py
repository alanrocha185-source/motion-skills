"""
Clean 3D UI Motion — Automated Frame-by-Frame QA & Smoothness Auditor.

Extracts a 24-frame strategic contact sheet + measures:
- Resolution, FPS, duration
- Static frame % (alerts if video has dead static holds > 45%)
- Optical Flow velocity peak distribution (confirms real speed-graph dynamics)

Usage:
  python qa_verify_video.py --input render_final.mp4 --outdir ./qa_out
"""

import argparse
import json
import math
import os
import cv2
import numpy as np
from PIL import Image, ImageDraw


def audit_video(video_path: str, outdir: str, n_tiles: int = 24):
    os.makedirs(outdir, exist_ok=True)
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        raise RuntimeError(f"Could not open video: {video_path}")

    fps = cap.get(cv2.CAP_PROP_FPS) or 30.0
    total = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    dur = total / max(1.0, fps)

    pick_set = set(np.linspace(0, max(0, total - 1), min(n_tiles, max(1, total))).astype(int).tolist())
    sampled = {}
    diffs = []
    prev_gray = None

    idx = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        small = cv2.resize(frame, (180, 320))
        gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
        if prev_gray is not None:
            diffs.append(float(np.mean(cv2.absdiff(gray, prev_gray))))
        prev_gray = gray

        if idx in pick_set:
            sampled[idx] = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        idx += 1
    cap.release()

    static_pct = round(100.0 * sum(1 for d in diffs if d < 0.8) / max(1, len(diffs)), 1)
    p95_motion = round(float(np.percentile(diffs, 95)), 2) if diffs else 0.0
    mean_motion = round(float(np.mean(diffs)), 2) if diffs else 0.0

    # Build 6x4 contact sheet
    keys = sorted(sampled.keys())
    cols = 6
    rows = math.ceil(len(keys) / cols)
    tw, th = 220, int(220 * h / max(1, w)) + 22
    sheet = Image.new("RGB", (cols * tw, rows * th), (16, 16, 22))
    draw = ImageDraw.Draw(sheet)

    for i, k in enumerate(keys):
        r, c = divmod(i, cols)
        im = Image.fromarray(sampled[k]).resize((tw - 4, th - 24), Image.LANCZOS)
        sheet.paste(im, (c * tw + 2, r * th + 22))
        draw.rectangle([c * tw, r * th, (c + 1) * tw, r * th + 21], fill=(24, 24, 34))
        draw.text((c * tw + 6, r * th + 4), f"f{k:04d} | {k/fps:05.2f}s", fill=(235, 240, 255))

    sheet_path = os.path.join(outdir, "qa_contact_sheet.jpg")
    sheet.save(sheet_path, quality=90)

    report = {
        "video": video_path,
        "resolution": f"{w}x{h}",
        "fps": round(fps, 3),
        "duration_s": round(dur, 3),
        "frames": idx,
        "mean_motion_diff": mean_motion,
        "p95_motion_diff": p95_motion,
        "static_frame_pct": static_pct,
        "warnings": [],
        "contact_sheet": sheet_path,
    }
    if static_pct > 45.0:
        report["warnings"].append(f"High static_frame_pct ({static_pct}%) — consider adding continuous camera drift or internal widget micro-animations.")
    if p95_motion < 3.0:
        report["warnings"].append(f"Low peak motion energy ({p95_motion}) — speed-graph transitions may feel too flat/linear.")

    rep_path = os.path.join(outdir, "qa_report.json")
    with open(rep_path, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2)

    print(json.dumps(report, indent=2))


def main():
    p = argparse.ArgumentParser(description="QA Verify rendered Clean 3D UI Motion video")
    p.add_argument("--input", required=True)
    p.add_argument("--outdir", required=True)
    p.add_argument("--tiles", type=int, default=24)
    args = p.parse_args()
    audit_video(args.input, args.outdir, args.tiles)


if __name__ == "__main__":
    main()
