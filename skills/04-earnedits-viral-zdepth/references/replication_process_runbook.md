# End-to-End Style Decoding & Replication Runbook (Learned Process)

This runbook captures the **exact repeatable engineering workflow** for decoding ANY new reference videos frame-by-frame and replicating their motion physics, cadence, colors, textures, cutouts, rotoscoping, and transitions in future edits.

---

## Stage 1 — Forensic Reference Extraction (When Absorbing New Videos)
1. **Run Forensic Analyzer (`v2.0`) at `6 fps`:**
   ```powershell
   python C:\Users\alan2\.gemini\config\skills\04-earnedits-viral-zdepth\scripts\analyze_reference_video.py --inputs ref1.mp4 ref2.mp4 --outdir ./scratch/ref_analysis --sheet-fps 6
   ```
   - Outputs `sheet_01.jpg ... sheet_NN.jpg` (6×4 timestamped grids every `0.167s` so 5–6 frame whips, rack-focuses, and color flips are never missed).
   - Outputs `curves_and_palettes.json` with:
     - `step_hold_histogram` + `eff_fps_by_5s` → automatically classifies **Mode A (15fps Hybrid)**, **Mode B (30fps Silky)**, **Mode C (12fps Post-Blur Puppet)**, or **Mode D (Selective Mixed Cadence)**.
     - `top_motion_peaks` (`p90` Optical Flow + `mean_dx_dy` vectors) → maps directly to the 6 Speed-Graph curves.
     - `palette_timeline` (1Hz K-Means HEX + Luminance `L` + Saturation `S`) → maps exact luminance contrast rhythm.
2. **Mandatory Visual Inspection:** Read **ALL** generated `sheet_XX.jpg` contact sheets via `read_file` to decode physical storytelling devices, Z-depth planes (`Z0–Z3`), rotoscoping masks, typography placement, and exact transition seams (never rely on JSON metrics alone).
3. **Persist Learnings:** Save any newly discovered palettes/metrics into `references/style_tokens.json`, devices into `references/visual_playbook.md`, and build recipes into `references/ae_and_gsap_recipes.md`.

---

## Stage 2 — Beat Architecture & Cadence Locking (Before Building)
1. **Select Target Visual DNA & Cadence Mode:**
   - **Mode A (`15fps` Post-Blur):** Animate smooth 30fps + motion blur (`180°–240°`), then `Posterize Time = 15` on master.
   - **Mode B (`30fps` Silky — *Sequoia / Copied Product / The Scream*):** Zero global posterize; `>= 80%` frames in motion (`48%` continuous camera drift + `10%` whip bursts).
   - **Mode C (`12fps` Post-Blur — *Mona Lisa Puppet Theater*):** Animate smooth 30fps + heavy directional blur (`240°`), then `Posterize Time = 12` (alternating 2f/3f holds).
   - **Mode D (`Selective Mixed` — *The Odyssey*):** Narrative editorial dioramas precomped at `12fps` post-blur; keep 4-point sparkles, `Trim Paths` neon ribbons, rack-focus pulses, and final UI flat-lay at native `24–30fps`.
2. **Enforce Luminance Contrast Rhythm:** Never run 3 consecutive beats with identical luminance or texture. Alternate **Dark Noir/Grid (`L=15–60`)** ↔ **Warm Tactile Wood/Kodachrome (`L=65–130`)** ↔ **High-Luminance Brushed Paper / Light UI Palette Cleanser (`L=170–248`)**.
3. **Enforce 4-Plane Optical Depth (`Z0–Z3`):**
   - `Z0`: Tactile physical backdrop (walnut wood, obsidian 48px square grid, museum wall, archival footage with subtle DoF).
   - `Z1`: Behind-subject typography, giant blurred passing logos, back half of 3D orbiting ribbons, rising skyline.
   - `Z2`: Sharp hero cutout, articulated paper puppet, rotoscoped video subject, or 3D UI device.
   - `Z3`: Shallow-DoF lens occluders (walking fedora pedestrians, clapping/pointing crowd hands, volumetric smoke, caution tape, front half of 3D ribbons).

---

## Stage 3 — Zero-Halo Cutouts & Flicker-Free Rotoscoping
Run `cutout_and_roto.py` **sequentially on CPU** (`CPUExecutionProvider`, never run two `rembg` processes concurrently):
1. **Still Cutouts (hands, portraits, buildings, props, frames):**
   ```powershell
   python C:\Users\alan2\.gemini\config\skills\01-ui-apps-bento-3d\scripts\cutout_and_roto.py cutout --input in.jpg --output out_cut.png --model birefnet-general --erode 1 --shadow
   ```
2. **Video Rotoscoping (Behind-Subject Text, Logos Behind Hand, 3D Ribbon Wrap):**
   ```powershell
   python C:\Users\alan2\.gemini\config\skills\01-ui-apps-bento-3d\scripts\cutout_and_roto.py roto --input clip.mp4 --outdir ./roto_out --model u2net_human_seg --erode 1 --temporal-window 3
   ```
3. **4 Proven Rotoscoping Architectures:**
   - *Behind-Subject Text Sandwich:* `BG Noir (Z0)` → `Kinetic Serif/Grotesk (Z1)` → `Roto Subject (Z2)`.
   - *Sky-Cutout Behind-Building:* Mask roofline cleanly onto obsidian square grid (`Z0`) so logos/odometers/skylines rise from behind the building (`Z1`).
   - *B&W Roto Hand + Giant Color Logos Passing Behind:* Desaturate rotoscoped hand-on-phone (`Z2`) while blurred full-color brand icons glide horizontally behind it (`Z1`).
   - *3D Figure-8 Ribbon Wrap:* Duplicate one synchronized `Trim Paths` neon ribbon into `Ribbon_Back` (`Z1`, unmasked) and `Ribbon_Front` (`Z3`, masked only over front-crossing segments).
4. **Gate 1 QA (Zero-Ghost & Studio Bokeh Guardrails):**
   - **True Empty Plate Rule:** If any subject moves/articulates in `Z2`, `Z0` MUST have that subject 100% removed (never stack a moving cutout over a background containing the same person).
   - **Studio-Clean `Z3` Rule:** Generate blurred foreground occluders (pedestrians, clapping/pointing hands) sharp on `#FFFFFF` via `gemini-nano-banana-2.1`, cut with `isnet-general-use` (`erode=1`), then apply CSS optical bokeh (`blur(5–8.5px)`). Never use cartoon blobs or holey pixel-diff masks.
   - **Articulation Rule:** Slice key characters into feathered overlapping layers (body + pivoted head + pivoted arm/prop) for subtle organic motion.
   - Visually inspect **every** empty plate and `*_qa_checkerboard.jpg` via `read_file` before writing scene HTML.

---

## Stage 4 — Smooth Speed-Graph Animation (Dual Engine)
Never use linear motion (except `NEVER_DEAD_DRIFT`) or default `33%` Easy-Ease. Use ONLY the 6 measured curves (`EXPO_OUT_SNAP`, `AGGRESSIVE_S_WHIP`, `SILKY_CAMERA_GLIDE`, `PENDULUM_DAMPED`, `MATCH_VELOCITY_EXIT`, `NEVER_DEAD_DRIFT`) and pair every cut with `MATCH_VELOCITY_EXIT` → `EXPO_OUT_SNAP`.
- **Engine A (After Effects MCP `.aep`):** Verify `ae_health` → load `ae_motion_lib.jsx` → build per-beat modular precomps → apply `Posterize Time` strictly according to chosen Cadence Mode (A/B/C/D).
- **Engine B (HyperFrames + GSAP MP4):** `data-motion-blur="on"`, isolated `.scene` sub-compositions, GSAP owns all animated transforms, add `immediateRender: false` to every subsequent `tl.fromTo()` on the same target, use `.m4a`/`.wav` inside `<audio>` (never `.mp4`), 100% seek-safe deterministic timelines (zero `Math.random()`, zero `requestAnimationFrame`), and `npx -y hyperframes check` = `0 errors`.

---

## Stage 5 — Mandatory Pre-Render & Final MP4 QA Gates
1. **Gate 2 (Pre-Render Audit):** Capture 18–24 strategic timestamps via `hyperframes snapshot` (or AE `ae_capture_frames`) and inspect every contact sheet via `read_file` for margins, alignment, contrast, and motion blur.
2. **Gate 3 (Final Graded MP4 Audit):** Run `qa_verify_video.py` on the rendered MP4, inspect `qa_contact_sheet.jpg` via `read_file`, and verify effective FPS matches the chosen cadence mode, zero cutout halos, zero rotoscoping flicker, and audio-synced impacts before delivering.
