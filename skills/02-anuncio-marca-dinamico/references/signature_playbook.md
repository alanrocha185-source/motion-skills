# Signature Motion Playbook — End-to-End Production System (v4 Studio Standard)

This playbook records **every single operational step, engineering discovery, failure fix, and creative law** learned during our forensic deconstruction and 4-iteration production (`v1 → v4`), elevated into **our own original signature motion style** so we can direct, build, render, and self-audit any original brand/product spot from scratch—without ever cloning a previous template.

---

## Part 1 — Our Original Signature Style Identity ("Kinetic Tactile 3D")

Instead of copying any single reference brand's colors or layouts, our signature style **evolves the kinetic DNA** into an unmistakable, adaptable studio language:

1. **Tactile High-Contrast Materiality:** Pair a **deep velvet dark anchor** (Obsidian `#0B0C10`, Carbon Slate `#10131A`, Deep Espresso `#140F0D`) with **1 electric signature accent** tailored to the topic (e.g., Acid Lime `#C8FF00`, Signal Coral `#FF3B30`, Cyber Cyan `#00E5FF`, Molten Gold `#FFB800`) and a **warm editorial cleanser** (`#F4F2EC` Alabaster or `#EFECE6`).
2. **Real Three.js WebGL PBR 3D Hero Objects (Never Flat 2D CSS Fakes):**
   - Extruded beveled geometry (`THREE.ExtrudeGeometry`) with brushed metal/titanium `MeshPhysicalMaterial` + procedural studio softbox environment (`THREE.PMREMGenerator` + `RoomEnvironment`-style light rig).
   - True **lateral 3D camera orbits** (`rotation.y: ±26° → ∓34°`, `rotation.x: ±10°`, dolly macro zooms) so physical edges, metallic rims, buttons, and specular highlights shift convincingly in perspective.
   - **Color Accuracy Rule:** Always set `MeshBasicMaterial({ map: canvasTex, toneMapped: false })` on glowing UI glass screens, cursors, and white card faces so `ACESFilmicToneMapping` makes metal look cinematic without washing out brand HEX colors.
3. **Euclidean Distance-Field Silhouette Contour Echoes (`cv2.distanceTransform` + LUT):**
   - Convert any halo-free product cutout into a padded grayscale distance map (`680×480` PNG, padding `420px`).
   - Drive stepped concentric contour bands directly off the subject's exact silhouette in real time via a 256-entry RGBA lookup table + `blur(4–5px)` edge smoothing (works as acoustic soundwaves, aerodynamic shockwaves, thermal halos, or color-block wipes).
4. **Swiss-Brutalist Kinetic Typography + Spatial Parallax:**
   - Huge tight-tracked display headlines (`1–4` punchy words, `tabular-nums` for counters) layered *behind* and *in front of* cutouts/3D hardware, accented by subtle micro-HUD technical metadata (`24-BIT · 52dB · 48H`) for editorial authority—never PowerPoint bullet boxes or paragraphs.
5. **Deterministic Directional Motion Blur in 3D:**
   - HyperFrames auto-blur disables itself when 3D transforms are active (`fp=threeD`). Always wire SVG directional filters (`#mb-x`, `#mb-y`, `#mb-diag` with `<feGaussianBlur stdDeviation="dx dy">`) driven deterministically by GSAP `onUpdate` at velocity peaks (`AGGRESSIVE_S_CURVE`, `MATCH_VELOCITY_EXIT`).
6. **Anti-Clone & Anti-Template-Repetition Law (6 Structural Archetypes):**
   Changing only the palette and product while reusing the same scene sequence (`Cutout Contour Echo → 3D Phone Macro Click → 180° Card Flip → 3D CTA Card Click`) and the same layout (`top-left HUD + top-left 2-line title + centered object`) makes different clients look like clones of each other.
   **MANDATORY RULE:** Before writing any new beat sheet, pick a **FRESH Structural Archetype** (NEVER repeat the same archetype two projects in a row) AND mix at least **4 distinct layout grids** across the spot:
   - **Archetype A — Hardware & App 3D Orbit:** 3D phone macro + 180° metallic card flip (use ONLY for apps/fintech/tech).
   - **Archetype B — Kinetic Bento Grid & Split-Screen:** Animated 2×2 / 3-panel Bento pullbacks, 50/50 horizontal/vertical split wipes, products smashing across grid dividers (ZERO phone/card clichés).
   - **Archetype C — Continuous Physical Object / Gravity Chain:** One hero product physically drops, bounces, packs into a box/bag, rides a vehicle, and lands in-hand across scenes (inspired by physical chain choreography).
   - **Archetype D — Giant Kinetic Typography + Behind-Subject Cutout/Roto:** Full-bleed giant words filling 70%–90% of the canvas with product cutouts or rotoscoped video popping *in front of* the typography (ZERO tiny top-left HUD bars).
   - **Archetype E — Pure 3D Product Studio & Macro Lighting:** Sculpted 3D product turnarounds, orbiting benefit callouts, dramatic light sweeps, zero generic UI cards.
   - **Archetype F — Editorial Lifestyle + Tactile Stamp Commercial:** Full-bleed real photography/video scenes with bold diagonal slashes, tactile offer stamps, and fast rhythmic match-cuts.
   - **Layout Rotation Rule:** Never reuse `top HUD + top-left title + center object + bottom caption` on consecutive scenes. Alternate between: full-bleed centered type, 50/50 split-screen, diagonal slash divide, behind-subject giant type, 2×2 Bento grid, and full-bleed photo macro.

---

## Part 2 — Step-by-Step Production Workflow (Replicable for Any Idea)

### Step 1 — Concept, Palette Lock & Beat Sheet (`0.8s–2.2s` Beats)
- Define the brand/product promise in **1 sentence**.
- Lock the **4-color palette** (Dark Anchor, Electric Accent, Warm Cleanser, Metallic Hardware).
- Write a **7–10 scene / 14–20 beat** timeline (`16s–26s` total at `30fps`):
  - Every beat has **1 visual idea + 1–4 words max**.
  - Every cut has an explicit **physical continuity device** (silhouette contour flood, 3D orbital whip, 180° metallic card flip, macro camera zoom into UI, pill-to-fullscreen expansion, SVG Trim-Paths orbital burst).

### Step 2 — Real Photography & Halo-Free Cutout + Distance Map
- Source crisp high-resolution product/environment photography (via local assets, stock, Blender PBR render, or Gemini Image Generation).
- Run sequential CPU matting (`isnet-general-use` or `birefnet-general` with `--erode 1`, **never run concurrent `rembg` processes**):
  ```powershell
  python C:\Users\alan2\.gemini\config\skills\01-ui-apps-bento-3d\scripts\cutout_and_roto.py cutout --input hero.jpg --output assets/hero_cutout.png --model isnet-general-use --erode 1
  ```
- **Windows Unicode Path Rule:** Never pass paths containing accents (e.g., `Área de Trabalho`) to `cv2.imread()`/`cv2.imwrite()`. Always load/save images via `PIL.Image` + `numpy`, then run `cv2.distanceTransform` in memory.
- Generate the padded Euclidean distance map (`assets/hero_distmap.png`, `680×480` or proportional, `420px` padding, normalized `0..255`).
- **QA Gate 1:** Visually inspect `*_qa_checkerboard.jpg` with `read_file`. Reject immediately if any white/grey fringe, opaque box, or accidental crop bite exists.

### Step 3 — Build Modular Engine Files (HyperFrames + GSAP + Three.js)
1. **Local Three.js Bundle:** Copy `three.min.js` (r149 UMD) into `assets/three.min.js` (no external CDN flakiness during headless render).
2. **Contour Echo Engine (`assets/echo_engine.js`):** Preload `hero_distmap.png` into an offscreen canvas (`Uint8ClampedArray`), expose `window.renderContourEcho(progress, config)` writing directly to a visible `<canvas>` using a 256-entry color LUT. Zero `requestAnimationFrame` — purely driven by GSAP timeline `t`!
3. **Three.js PBR 3D Studio Engine (`assets/three_stage.js`):**
   - `new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true, preserveDrawingBuffer: true })`
   - Studio `PMREMGenerator` softboxes + directional key/rim lights.
   - Dynamic high-DPI `CanvasTexture` generators for every 3D device screen and card face (`toneMapped: false` on UI materials).
   - Expose deterministic `window.updateThreeStage(state)` called directly inside GSAP `onUpdate` (zero `requestAnimationFrame` loops!).
4. **Master Composition (`index.html`):**
   - `data-composition-id`, `data-width="720"`, `data-height="1280"`, `data-fps="30"`, `data-duration="..."`, `data-motion-blur="on"`.
   - Embed SVG `<defs>` directional motion-blur filters (`#mb-x`, `#mb-y`, `#mb-diag`) and clean inline SVG vector icons/Trim-Paths arcs.
   - Register `window.__hf.registerTimeline(tl)`.

### Step 4 — Synthesize Synced Commercial Audio Bed + Micro-SFX (`48kHz Stereo WAV`)
- Build a Python synthesis script (`synth_audio.py`) generating:
  - Modern percussive/melodic commercial bed aligned to the exact BPM (`120–128 BPM`).
  - Frame-accurate micro-SFX transients (`1` every `0.6s–0.8s`): filtered noise whooshes at velocity peaks, sub-bass impacts on hero landings/flips, crisp tactile UI clicks on cursor hits, harmonic shimmer on data counters, and clean fade-out at `duration`.

### Step 5 — Lint, Pre-Render Audit & Single-Worker Deterministic Render
1. Run `npx -y hyperframes lint` → require **0 errors, 0 warnings**.
2. **QA Gate 2 (Pre-Render Snapshots):** Capture 6–8 key timestamps with `npx -y hyperframes snapshot` and inspect via `read_file` BEFORE full render to catch framing, contrast, or clipping issues early.
3. **Critical Windows WebGL Render Rule:** ALWAYS render Three.js HyperFrames projects with **`--workers 1`**:
   ```powershell
   npx -y hyperframes render --workers 1 --output render_v1.mp4
   ```
   *(Running `--workers 4` on Windows causes headless Chrome GPU contention and `CONTEXT_LOST_WEBGL` white blank frames! `--workers 1` renders cleanly in ~35–55s with zero dropped frames.)*
4. Mux audio cleanly with FFmpeg (`-c:v copy -c:a aac -b:a 192k -shortest`).

### Step 6 — Ruthless Self-Audit Gate (Approve or Reject & Iterate)
Extract a **12-tile full-timeline contact sheet** (`qa_sheet_vN.jpg`) AND a **5-frame contour-echo strip** directly from the **final rendered MP4** and inspect both via `read_file`. Score honestly against 6 pass/fail criteria:
1. **Zero WebGL drops / white frames / mirrored back-faces**
2. **True 3D depth & lateral perspective shift visible across 3D scenes**
3. **Clean silhouette contour echoes hugging the hero cutout smoothly**
4. **Crisp typography hierarchy, zero text overlap, safe 9:16 social margins (top 14%, bottom 20% clear)**
5. **High-contrast original palette (distinct from reference clones) & vivid un-washed UI colors**
6. **Zero static dead holds / clear visual storytelling at every beat**

- **VERDICT RULE:** If **ANY** criterion fails or looks "just okay / amateur", **REJECT** the render explicitly, list every concrete flaw, fix them in code/assets, re-render (`v2`), and re-audit until **ALL 6 criteria PASS** before approving!
