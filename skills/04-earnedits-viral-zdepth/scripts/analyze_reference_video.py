"""
EarnEdits Viral Motion — Forensic Reference Video Analyzer (v2.0).
Extracts 6fps timestamped contact sheets, HSV scene cuts, K-Means 1Hz HEX palettes,
Farneback Optical Flow velocity windows & directional vectors, step-hold histograms,
per-5s effective FPS (detecting 12fps Post-Blur, 15fps Hybrid, 30fps Silky, and
Selective Mixed Cadence), audio metadata, and Laplacian sharpness stats.

Usage:
  python analyze_reference_video.py --inputs ref1.mp4 ref2.mp4 --outdir ./ref_analysis
"""

import argparse
import json
import subprocess
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageDraw


def classify_cadence(eff_fps: float, hold_hist: dict, win_fps: list) -> str:
    total_steps = sum(hold_hist.values()) or 1
    h1_ratio = hold_hist.get(1, 0) / total_steps
    h2_ratio = hold_hist.get(2, 0) / total_steps
    h3_ratio = hold_hist.get(3, 0) / total_steps
    fps_vals = [w["eff_fps"] for w in win_fps if w["eff_fps"] > 5.0]
    fps_spread = (max(fps_vals) - min(fps_vals)) if len(fps_vals) >= 2 else 0.0

    if h1_ratio >= 0.78 and eff_fps >= 22.0:
        return "Mode B — Silky 30fps Smooth (zero global posterize)"
    if fps_spread >= 6.5 and (14.0 <= eff_fps <= 22.0):
        return "Mode D — Selective Mixed Cadence (12fps dioramas + 24-30fps FX/UI)"
    if eff_fps <= 14.2 and h3_ratio >= 0.20:
        return "Mode C — 12fps Post-Blur Puppet/Collage (alternating 2f/3f holds)"
    if 13.5 <= eff_fps <= 17.5 and h2_ratio >= 0.40:
        return "Mode A — 15fps Hybrid Editorial Post-Blur (consistent 2f holds)"
    return f"Custom Hybrid ({eff_fps} eff. fps)"


def analyze_video(path: Path, out_root: Path, sheet_fps: int = 6) -> dict:
    name = path.stem
    vout = out_root / name
    vout.mkdir(parents=True, exist_ok=True)

    probe = json.loads(
        subprocess.check_output(
            [
                "ffprobe", "-v", "error", "-print_format", "json",
                "-show_format", "-show_streams", str(path),
            ],
            text=True,
        )
    )
    vstream = next((s for s in probe["streams"] if s["codec_type"] == "video"), {})
    astream = next((s for s in probe["streams"] if s["codec_type"] == "audio"), None)
    dur = float(probe["format"]["duration"])
    num, den = map(float, vstream.get("r_frame_rate", "30/1").split("/"))
    fps = num / den if den else 30.0
    w, h = int(vstream.get("width", 0)), int(vstream.get("height", 0))

    # 1. Extract frames and build 6x4 timestamped contact sheets
    frames_dir = vout / f"frames_{sheet_fps}fps"
    frames_dir.mkdir(exist_ok=True)
    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error", "-i", str(path),
            "-vf", f"fps={sheet_fps},scale=270:-2",
            str(frames_dir / "f_%04d.jpg"),
        ],
        check=True,
    )

    frame_files = sorted(frames_dir.glob("f_*.jpg"))
    sheets = []
    if frame_files:
        cols, rows = 6, 4
        per_sheet = cols * rows
        with Image.open(frame_files[0]) as im0:
            tw, th = im0.size
        for s_idx in range(0, len(frame_files), per_sheet):
            chunk = frame_files[s_idx : s_idx + per_sheet]
            sheet = Image.new("RGB", (cols * tw, rows * th), (15, 15, 18))
            draw = ImageDraw.Draw(sheet)
            for i, fpath in enumerate(chunk):
                r, c = divmod(i, cols)
                with Image.open(fpath) as im:
                    sheet.paste(im, (c * tw, r * th))
                t_sec = (s_idx + i) / float(sheet_fps)
                draw.rectangle([c * tw + 4, r * th + 4, c * tw + 88, r * th + 26], fill=(0, 0, 0))
                draw.text((c * tw + 10, r * th + 8), f"{t_sec:05.2f}s", fill=(255, 240, 80))
            spath = vout / f"sheet_{s_idx // per_sheet + 1:02d}.jpg"
            sheet.save(spath, quality=88)
            sheets.append(str(spath))

    # 2. Frame-by-frame Optical Flow, HSV cuts, step-hold cadence, sharpness, and 1Hz HEX palettes
    cap = cv2.VideoCapture(str(path))
    prev_gray = None
    prev_hist = None
    idx = 0
    mads, flows, flow_dirs, laplacians, cuts, palette_timeline = [], [], [], [], [], []

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        t = idx / fps
        small = cv2.resize(frame, (180, 320))
        gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
        hsv = cv2.cvtColor(small, cv2.COLOR_BGR2HSV)
        hist = cv2.calcHist([hsv], [0, 1], None, [16, 8], [0, 180, 0, 256])
        cv2.normalize(hist, hist)
        sharp = float(cv2.Laplacian(gray, cv2.CV_64F).var())
        laplacians.append(sharp)

        if prev_gray is not None:
            mad = float(np.mean(np.abs(gray.astype(np.float32) - prev_gray.astype(np.float32))))
            hist_diff = float(cv2.compareHist(prev_hist, hist, cv2.HISTCMP_BHATTACHARYYA))
            mads.append(mad)
            if (hist_diff > 0.38 or mad > 36.0) and (not cuts or (t - cuts[-1]["t"]) > 0.22):
                cuts.append({"frame": idx, "t": round(t, 3), "mad": round(mad, 2), "hist_diff": round(hist_diff, 3)})

            flow = cv2.calcOpticalFlowFarneback(prev_gray, gray, None, 0.5, 2, 11, 2, 5, 1.1, 0)
            mag = np.sqrt(flow[..., 0] ** 2 + flow[..., 1] ** 2)
            flows.append((idx, round(t, 3), round(float(np.median(mag)), 2), round(float(np.percentile(mag, 90)), 2)))
            flow_dirs.append((round(float(np.mean(flow[..., 0])), 2), round(float(np.mean(flow[..., 1])), 2)))

        if idx % max(1, int(round(fps))) == 0:
            rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB).reshape(-1, 3).astype(np.float32)
            criteria = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 10, 1.0)
            _, labels, centers = cv2.kmeans(rgb, 4, None, criteria, 3, cv2.KMEANS_PP_CENTERS)
            order = np.argsort(-np.bincount(labels.flatten()))
            top3 = [f"#{int(centers[c][0]):02X}{int(centers[c][1]):02X}{int(centers[c][2]):02X}" for c in order[:3]]
            palette_timeline.append(f"{int(round(t)):02d}s(L={int(np.mean(gray))},S={int(np.mean(hsv[:,:,1]))}): {','.join(top3)}")

        prev_gray = gray
        prev_hist = hist
        idx += 1
    cap.release()

    near_dup = sum(1 for m in mads if m < 0.8)
    eff_fps = round(fps * (1.0 - near_dup / max(1, len(mads))), 1)

    # Step-hold histogram (distinguishes 30fps vs 15fps vs 12fps vs selective mixed)
    holds, cur = [], 0
    for m in mads:
        if m < 0.8:
            cur += 1
        else:
            holds.append(cur + 1)
            cur = 0
    hold_hist = {}
    for h_len in holds:
        k = min(h_len, 6)
        hold_hist[k] = hold_hist.get(k, 0) + 1

    # Per-5s effective FPS (exposes selective cadence changes across acts)
    win_fps = []
    step = int(round(fps * 5))
    for s in range(0, len(mads), step):
        seg = mads[s : s + step]
        if not seg:
            continue
        nd = sum(1 for m in seg if m < 0.8)
        win_fps.append({"t_start": round(s / fps, 1), "eff_fps": round(fps * (1.0 - nd / len(seg)), 1)})

    cadence_mode = classify_cadence(eff_fps, hold_hist, win_fps)

    cut_times = [0.0] + [c["t"] for c in cuts] + [dur]
    shot_durs = [round(cut_times[i + 1] - cut_times[i], 2) for i in range(len(cut_times) - 1)]
    p90s = [f[3] for f in flows]

    peaks = []
    for i in range(4, len(flows) - 7):
        if flows[i][3] > 7.5 and flows[i][3] == max(flows[j][3] for j in range(i - 4, i + 5)):
            t_ev = flows[i][1]
            if not peaks or (t_ev - peaks[-1]["t"]) >= 1.0:
                peaks.append({
                    "t": t_ev,
                    "peak_p90": flows[i][3],
                    "curve_window": [flows[j][3] for j in range(max(0, i - 4), min(len(flows), i + 7))],
                    "mean_dx_dy": flow_dirs[i],
                })

    return {
        "source": str(path),
        "resolution": [w, h],
        "fps": round(fps, 3),
        "effective_fps": eff_fps,
        "cadence_mode": cadence_mode,
        "step_hold_histogram": {str(k): v for k, v in sorted(hold_hist.items())},
        "eff_fps_by_5s": win_fps,
        "duration_s": round(dur, 3),
        "audio": {
            "codec": astream.get("codec_name"),
            "sample_rate": astream.get("sample_rate"),
            "channels": astream.get("channels"),
        } if astream else None,
        "beats_count": len(shot_durs),
        "median_beat_s": round(float(np.median(shot_durs)), 2) if shot_durs else 0,
        "shot_durs": shot_durs,
        "cuts": cuts,
        "motion_breakdown_pct": {
            "static_lt_0.25px": round(sum(1 for x in p90s if x < 0.25) / max(1, len(p90s)) * 100, 1),
            "subtle_drift_0.25_2px": round(sum(1 for x in p90s if 0.25 <= x < 2.0) / max(1, len(p90s)) * 100, 1),
            "smooth_motion_2_8px": round(sum(1 for x in p90s if 2.0 <= x < 8.0) / max(1, len(p90s)) * 100, 1),
            "whip_burst_gt_8px": round(sum(1 for x in p90s if x >= 8.0) / max(1, len(p90s)) * 100, 1),
        },
        "sharpness_p10_p50_p90": [round(float(np.percentile(laplacians, p)), 1) for p in (10, 50, 90)],
        "top_motion_peaks": peaks[:12],
        "palette_timeline": palette_timeline,
        "contact_sheets": sheets,
    }


def main():
    parser = argparse.ArgumentParser(description="Forensic frame-by-frame reference video analyzer (v2.0).")
    parser.add_argument("--inputs", nargs="+", required=True, help="One or more MP4 video paths.")
    parser.add_argument("--outdir", required=True, help="Output directory for sheets and JSON report.")
    parser.add_argument("--sheet-fps", type=int, default=6, help="Contact sheet sampling FPS (default: 6).")
    args = parser.parse_args()

    out_root = Path(args.outdir)
    out_root.mkdir(parents=True, exist_ok=True)
    report = {}
    for inp in args.inputs:
        p = Path(inp)
        res = analyze_video(p, out_root, sheet_fps=args.sheet_fps)
        report[p.stem] = res
        print(
            f"[OK] {p.name}: {res['duration_s']}s | effFPS={res['effective_fps']} | "
            f"{res['cadence_mode']} | beats={res['beats_count']} (med {res['median_beat_s']}s) | sheets={len(res['contact_sheets'])}"
        )

    out_json = out_root / "curves_and_palettes.json"
    out_json.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"[DONE] Saved forensic report to: {out_json}")


if __name__ == "__main__":
    main()
