---
name: earnedits-viral-motion
description: >-
  Replicates the viral EarnEdits 9:16 motion editing style decoded frame-by-frame
  from reference videos: combines Editorial Documentary Collage + Rotoscoping (15fps
  post-blur hybrid), Clean 3D UI Dark/Light Contrast (30fps smooth), and Museum
  Collage 3D Studio Lighting (30fps smooth). Use whenever the user asks to replicate
  the EarnEdits style, analyze new reference videos frame-by-frame, or produce a
  high-retention 9:16 edit with smooth Speed-Graph curves, halo-free cutouts,
  flicker-free rotoscoping (behind-subject text & Selective Color Pop), 3D camera
  depth, and tactile mixed-media transitions in After Effects or HyperFrames/GSAP.
---

# EarnEdits Viral Motion Studio (Hybrid 3-Pillar Workflow)

Replicates the exact craft, pacing, color-luminance rhythm, camera physics, rotoscoping, and smooth Speed-Graph engineering extracted via frame-by-frame Optical Flow analysis (`3,470 frames @ 30fps`) across 3 EarnEdits benchmark edits (*Netflix*, *They Copied Your Product*, *Edvard Munch — The Scream*).

Before authoring beats, consult:
- [references/original_style_workflow.md](./references/original_style_workflow.md) — Complete 6-step Anti-Clone production workflow, HyperFrames/GSAP seek-safety guardrails, and Self-Approval Rubric (READ THIS whenever creating an original edit on a new topic).
- [references/style_tokens.json](./references/style_tokens.json) — Measured Speed-Graph curves (AE/CSS/GSAP), exact HEX palettes, cadence specs, typography pairings.
- [references/visual_playbook.md](./references/visual_playbook.md) — Complete catalog of the 3 Visual Pillars, luminance contrast rhythm, and 24 signature scene/transition devices.
- [references/ae_and_gsap_recipes.md](./references/ae_and_gsap_recipes.md) — Copy-paste implementation recipes for After Effects (`after-effects` MCP) and HyperFrames/GSAP.

---

## Core Craft Laws (Non-Negotiable)

1. **Choose the Exact Cadence Mode (Never Accidental Stutter):**
   - **Mode A — Hybrid Editorial 15fps (*Netflix* look):** Animate 100% smoothly at `30fps` with real motion blur (`Shutter 180°–240°`), then apply **`Posterize Time = 15 fps`** as the final adjustment layer (every step holds 2 frames while carrying real 30fps motion blur).
   - **Mode B — Silky Real-Time 30fps (*Copied Product* / *The Scream* look):** Full `30fps` smooth playback (`>= 80%` frames in motion, `< 20%` static) with zero global posterize; optionally keep isolated organic overlays (e.g., opening smoke) at `15fps`.
2. **Luminance Contrast Rhythm (Beat-to-Beat Visual Breath):**
   - Never run 3 consecutive beats with identical brightness or texture. Alternate **Dark Obsidian/Noir (`L=15–60`)** ↔ **Warm Tactile Wood/Gallery (`L=65–130`)** ↔ **Crisp Light-Mode UI / Brushed Paper Palette Cleanser (`L=185–250`)**.
3. **Never-Dead Camera & 4-Layer Z-Parallax:**
   - Maintain continuous subtle drift (`scale 100% → 104%`, `rotate ±1.2°`, `0.3–1.8 px/frame`) during reading beats.
   - Build scenes across 4 optical depth planes: `Z0` (lit textured surface / B&W backdrop, subtle DoF), `Z1` (spatial typography / behind-subject text / props), `Z2` (sharp hero cutout / rotoscoped subject / 3D phone / painting), `Z3` (foreground DoF occluder: caution tape, smoke, swinging phone cord, real hands).
4. **Measured Speed-Graph Curves Only (Zero Linear / Zero Default 33% Easy-Ease):**
   - `EXPO_OUT_SNAP` (`AE 10/88`, `expo.out`) — Hero entrances & match-velocity landings.
   - `AGGRESSIVE_S_WHIP` (`AE 82/88`, `expo.inOut`, `240°` blur) — Whip-pans, match-scale pullbacks, zoom-throughs.
   - `SILKY_CAMERA_GLIDE` (`AE 72/78`, `power3.inOut`) — 3D gallery glides & cursor-follow camera tracking.
   - `PENDULUM_DAMPED` (`elastic.out(1, 0.45)`) — Physical hanging frames & swinging props.
   - `MATCH_VELOCITY_EXIT` (`AE 85/0.1`, `power4.in`, `270°` blur) — 5–7 frame exit acceleration straight into cut.
   - `NEVER_DEAD_DRIFT` (`linear`) — Constant subtle camera breath.
5. **Zero-Halo Cutouts & Flicker-Free Rotoscoping:**
   - Every cutout must pass checkerboard inspection (zero opaque boxes, zero white fringes).
   - Every rotoscoped video must use 3-frame temporal alpha smoothing before sandwiching text behind the subject.

---

## End-to-End 5-Phase Production Procedure

### Phase 0 — (Optional) Decode Any New Reference Video Frame-by-Frame
When the user supplies new reference videos to absorb, run:
```powershell
python C:\Users\alan2\.gemini\config\skills\earnedits-viral-motion\scripts\analyze_reference_video.py --inputs video1.mp4 video2.mp4 --outdir ./ref_analysis
```
Inspect the generated `sheet_XX.jpg` (4fps contact sheets) via `read_file` and read `curves_and_palettes.json` to verify effective FPS, Optical Flow velocity windows, cut timings, and HEX palettes.

### Phase 1 — Beat Sheet & Visual Pillar Selection (`1.6s–2.5s` median beat)
1. Pick the dominant pillar (or hybrid mix) based on the topic:
   - **Pillar 1 (Editorial & Rotoscopia):** Business stories, biographies, brand turnarounds (*Netflix* style).
   - **Pillar 2 (Clean 3D UI & Contrast):** SaaS, creator mindset, apps, offers (*Copied Product* style).
   - **Pillar 3 (Museum Collage & 3D Lighting):** Art, history, psychology, storytelling (*The Scream* style).
2. Present the Editing Plan in a scannable 6-column table (`BEAT | TEMPO | DURAÇÃO | NARRAÇÃO | CENÁRIO & PALETA | MOVIMENTO & TRANSIÇÃO`) ensuring luminance contrast between adjacent beats and 1–4 punchy words per visual beat.

### Phase 2 — Precision Cutouts, Video Rotoscoping & Asset Prep
Use [cutout_and_roto.py](../../clean-3d-ui-motion/scripts/cutout_and_roto.py) sequentially on CPU (`providers=["CPUExecutionProvider"]`, never run concurrent `rembg` processes):
- **Still Cutouts (portraits, hands with brush/pen, props, phones, planes):**
  ```powershell
  python C:\Users\alan2\.gemini\config\skills\clean-3d-ui-motion\scripts\cutout_and_roto.py cutout --input asset.jpg --output asset_cut.png --model birefnet-general --erode 1 --shadow
  ```
- **Video Rotoscoping (for Behind-Subject Text & Selective Color Pop):**
  ```powershell
  python C:\Users\alan2\.gemini\config\skills\clean-3d-ui-motion\scripts\cutout_and_roto.py roto --input clip.mp4 --outdir ./roto_out --model u2net_human_seg --erode 1 --temporal-window 3
  ```
- **Validation Gate 1:** Visually inspect every `*_qa_checkerboard.jpg` with `read_file` before compositing.

### Phase 3 — Build in After Effects (MCP) or HyperFrames + GSAP
- **Engine A — Adobe After Effects (Editable `.aep`):**
  1. Check `ae_health` via `after-effects` MCP.
  2. Include [ae_motion_lib.jsx](../../clean-3d-ui-motion/scripts/ae_motion_lib.jsx) for Speed-Graph easing (`applyCurve`), 3D Camera Drift + DoF (`setup3DCameraDrift`), and `enableMotionBlur(comp, 180)`.
  3. Build modular pre-comps per beat using recipes in [references/ae_and_gsap_recipes.md](./references/ae_and_gsap_recipes.md) (Portal Zoom-Through, Behind-Subject Roto Sandwich, Selective Color Pop Flicker, Whip-Pan Office Diorama, Match-Scale UI Pullback, Camera-Follow-Typing, Gobo Light Sweep, Match-Cut Background Swap).
  4. Apply `Posterize Time (15 fps)` adjustment layer **only** when targeting Mode A (Editorial Hybrid).
- **Engine B — HyperFrames + GSAP (Deterministic MP4):**
  1. Set `data-motion-blur="on"`, `data-fps="30"`, `data-width="720"`, `data-height="1280"`.
  2. Load exact curves and HEX values from [references/style_tokens.json](./references/style_tokens.json).
  3. Never overlap GSAP camera tweens; enforce paired velocity across every non-flash cut (`MATCH_VELOCITY_EXIT` → `EXPO_OUT_SNAP`).

### Phase 4 — Audio-Sync Micro-SFX & Final Render
Pair every physical beat with tactile audio punctuation: paper/tape rip, shutter click, subtle mechanical typing, whoosh aligned to `AGGRESSIVE_S_WHIP` velocity peaks, soft bass thud on `EXPO_OUT_SNAP` landings, and subtle film grain/dust overlay (`opacity 6–12%`).

### Phase 5 — Mandatory Frame-by-Frame QA Gate (Never Skip)
Before delivering any render, run [qa_verify_video.py](../../clean-3d-ui-motion/scripts/qa_verify_video.py) on the exported MP4:
```powershell
python C:\Users\alan2\.gemini\config\skills\clean-3d-ui-motion\scripts\qa_verify_video.py --input render_final.mp4 --outdir ./qa_out
```
Inspect `qa_contact_sheet.jpg` via `read_file` and confirm:
- Zero cutout halos or rotoscoping flicker;
- Clear luminance contrast rhythm across beats;
- Crisp typography margins and legible behind-subject hierarchy;
- Real motion blur visible on whip peaks and zero dead static holds.
