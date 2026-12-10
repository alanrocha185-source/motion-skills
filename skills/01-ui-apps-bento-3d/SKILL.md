---
name: 01-ui-apps-bento-3d
description: >-
  Creates studio-grade 9:16 Clean 3D UI Motion Graphics, SaaS/Fintech showcases,
  Apple Bento Grid 3D animations, Liquid Glass UI, Kinetic Typography, and clean
  cutouts/rotoscoping with smooth speed-graph curves (60fps or 30fps with real
  motion blur). Use whenever the user asks to create, replicate, animate, or edit
  a clean modern UI motion video (NatDemy / GatesFX / Bento Grid / Wise UI style),
  or needs smooth After Effects / GSAP motion with precision cutouts and rotoscoping.
---

# Clean 3D UI Motion & Kinetic Typography Studio

Replicates the exact craft standard of high-end **Apple / Linear / SaaS / Fintech 9:16 motion graphics** (60 FPS smooth fluid motion, Liquid Glass, 3D Bento Grids, isometric Mind-Maps, kinetic voice-over typography, clean product cutouts, and flicker-free video rotoscoping).

Before building any scene, consult [references/style-blueprint.md](./references/style-blueprint.md), [references/production-playbook.md](./references/production-playbook.md), and [references/style_tokens.json](./references/style_tokens.json) for the full step-by-step workflow, anti-clone art direction rules, exact HEX palettes, and measured speed-graph ratios.

---

## Original Art Direction Law (Anti-Template)
- **Replicate the MOTION ENGINEERING, never blindly clone the same visual skin.**
- Unless the user explicitly asks for a 1:1 replica of a reference, invent a **fresh, topic-born visual territory** (new lighting atmosphere, new background geometry, new surface materiality, new color system) while keeping 100% of the craft standards below.
- Never let GSAP camera tweens overlap in time (`t0 + dur === next_t0`), and keep 3D background planes `<= 3.5x` the stage dimensions (`<= 1400×2200` for `720×1280`) for clean GPU rendering.

---

## Non-Negotiable Craft Laws

1. **Zero Dead Static Frames (Continuous Momentum)**:
   - Even while the viewer reads a card or headline, maintain subtle continuous motion: slow camera drift (`scale 100% → 103.5%`, 3D tilt `±2°–4°`), floating DoF background elements, or simultaneous internal widget micro-animations.
2. **Extreme Speed-Graph Curves (Never Linear, Never Default 33% Easy-Ease)**:
   - **Entrances (`snappyExpoOut`)**: AE `10% Out / 88% In` | CSS `cubic-bezier(0.16, 1, 0.3, 1)` | GSAP `expo.out`. Peak velocity occurs in the first `15%–25%` of duration, followed by a silky deceleration tail.
   - **Camera / Zoom-Through Transitions (`aggressiveSCurve`)**: AE `82% Out / 85% In` | CSS `cubic-bezier(0.85, 0, 0.15, 1)` | GSAP `expo.inOut`.
   - **3D Mind-Map Pan / Bento Pullback (`silkyCameraGlide`)**: AE `72% Out / 78% In` | CSS `cubic-bezier(0.76, 0, 0.24, 1)` | GSAP `power3.inOut`.
   - **Widget / Pill Pop (`elasticPop`)**: subtle `104%–106%` overshoot, smooth settle | GSAP `back.out(1.4)`.
   - **Whip-Out Exit (`whipOut`)**: AE `85% Out / 0% In` | GSAP `power4.in`, cutting on peak velocity into the next beat's `snappyExpoOut` landing (*match-velocity cut*).
3. **Real Motion Blur & 60 FPS Smoothness**:
   - Prefer **60 FPS** for 3D Bento/SaaS UI showcases, or **30 FPS** with real shutter motion blur (`Shutter Angle 180°` for smooth UI, `240°–270°` for 7-frame explosive wipes and whip-pans).
4. **Optical Depth (Z-Layers + Depth of Field)**:
   - Never use flat unlit backgrounds. Always use illuminated studio gradients (e.g., Ice-Blue `#F3F6FD → #CFDBFC`, Royal Purple `#692AB9 → #532093`, Bento Teal Grid `#6399AB → #11282F`) or crisp `#FEFEFE` paired with layered soft shadows, Z-offset elements, and foreground bokeh/DoF blur.
5. **Morphing Continuity Over Lazy Fades**:
   - Avoid default `opacity: 0 → 1` fades. Connect beats physically: phone screen zoom-through → glass ripple → pill morph; stacked photos → organic wavy mask → `"Done ✓"` pill; message bubble → 7-frame explosive triangle wipe → circular checkmark; tilted 3D cards → dashed scissor-slice fold.
6. **Halo-Free Cutouts & Flicker-Free Rotoscoping**:
   - Never leave white/grey fringes on cutouts or flickering edges on rotoscoped video. Always run defringing (`erode 1–2px + 0.8px feather`) on stills and 3-frame temporal alpha smoothing on video roto.

---

## Production Pipeline (4 Steps)

### Step 1: Concept, Beat Sheet & Palette Lock
1. Define duration, FPS (`60fps` or `30fps`), resolution (`1080×1920` master or `720×1280` preview), and invent a fresh visual territory (or adapt the user's brand palette).
2. **ALWAYS present the Editing Plan to the user in the exact `PLANO DE EDIÇÃO · ANTIGRAVITY` 6-column table format** (short, punchy, scannable cells — 2–5 words per cell, never paragraph walls):

```markdown
### PLANO DE EDIÇÃO · ANTIGRAVITY

| BEAT | TEMPO | DURAÇÃO | NARRAÇÃO | CENÁRIO | MOVIMENTO |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **01** | 0,0–1,0 s | 1,0 s | ***"Frase curta"*** | Cena + elemento principal | Ação de câmera / entrada |
```

Only expand technical specs (HEX, easing curves, SFX timestamps) below the table if explicitly needed or inside project files.

### Step 2: Precision Cutouts & Video Rotoscoping (When Needed)
Run [scripts/cutout_and_roto.py](./scripts/cutout_and_roto.py) (uses local Python `rembg`, `onnxruntime`, `cv2`, `PIL`, `FFmpeg` — **always run `rembg` sequentially on CPU** to avoid provider deadlocks):

- **Static product / photo cutout (with defringe + optional contact shadow + checkerboard QA)**:
  ```powershell
  python C:\Users\alan2\.gemini\config\skills\01-ui-apps-bento-3d\scripts\cutout_and_roto.py cutout --input foto.jpg --output out_cutout.png --model birefnet-general --erode 1 --shadow
  ```
- **Video rotoscoping (person/object with 3-frame temporal alpha smoothing → PNG RGBA + ProRes 4444 `.mov`)**:
  ```powershell
  python C:\Users\alan2\.gemini\config\skills\01-ui-apps-bento-3d\scripts\cutout_and_roto.py roto --input video.mp4 --outdir ./roto_out --model u2net_human_seg --erode 1 --temporal-window 3
  ```
- Visually inspect the generated `*_qa_checkerboard.png` via `read_file` before compositing.

### Step 3: Build in the Chosen Motion Engine

Choose based on the user's preference (or combine both):

- **Engine A — Adobe After Effects (Editable `.aep` via `after-effects` MCP)**:
  1. Verify AE connection with `ae_health`.
  2. Include [scripts/ae_motion_lib.jsx](./scripts/ae_motion_lib.jsx) via `#include` or inline helpers in your build script.
  3. Build modular pre-comps per beat, apply `applySpeedGraph()` to every animated property, enable `enableMotionBlur(comp, 180)`, rig `setup3DCameraDrift()` for zero dead frames, and use native `Trim Paths`, `Camera Lens Blur`, `Echo`, and `Displacement Map` for Liquid Glass.
  4. Render preview via `ae_render_preview` or `ae_capture_frames`.

- **Engine B — HyperFrames / HTML5 + GSAP (Deterministic 60 FPS Pixel-Perfect UI)**:
  1. Load tokens from [references/style_tokens.json](./references/style_tokens.json).
  2. Use `data-motion-blur="on"`, `perspective: 1200px`, CSS `backdrop-filter` + specular SVG borders for Liquid Glass, SVG `stroke-dashoffset` for Trim Paths, `font-variant-numeric: tabular-nums` for odometers, and GSAP timeline curves matching Step 0.
  3. Render master 60 FPS MP4 via HyperFrames / FFmpeg.

### Step 4: Mandatory Frame-by-Frame QA Before Delivery
Never deliver a render without inspecting it! Run [scripts/qa_verify_video.py](./scripts/qa_verify_video.py) on the rendered MP4:
```powershell
python C:\Users\alan2\.gemini\config\skills\01-ui-apps-bento-3d\scripts\qa_verify_video.py --input render_final.mp4 --outdir ./qa_out
```
Inspect the generated `qa_contact_sheet.jpg` with `read_file` and verify:
- Zero harsh/default-easing pops or flat unlit frames
- Clean margins, legible typography hierarchy, and crisp soft shadows
- Zero cutout halos or roto edge flicker
- Smooth velocity flow (`static_pct` low during active narrative beats; clear motion blur on fast transitions).

---

## Bundled Files
- [references/production-playbook.md](./references/production-playbook.md) — Exact 6-phase step-by-step workflow, Anti-Clone Art Direction Law, and Self-Approval QA Gate.
- [references/style-blueprint.md](./references/style-blueprint.md) — Complete frame-by-frame breakdown of the 4 reference styles + effect recipes.
- [references/style_tokens.json](./references/style_tokens.json) — Exact HEX palettes, AE Speed Graph influences, CSS cubic-beziers, and GSAP curves.
- [scripts/cutout_and_roto.py](./scripts/cutout_and_roto.py) — Halo-free product/subject cutout & temporally smoothed video rotoscoping CLI.
- [scripts/ae_motion_lib.jsx](./scripts/ae_motion_lib.jsx) — Reusable After Effects ExtendScript motion, camera, Liquid Glass, Trim Paths & Echo library.
- [scripts/qa_verify_video.py](./scripts/qa_verify_video.py) — Automated 24-frame contact sheet & Optical Flow smoothness auditor.
