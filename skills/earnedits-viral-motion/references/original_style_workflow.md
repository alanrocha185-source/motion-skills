# Original Style Production Workflow (Anti-Clone Playbook + Self-Approval Gate)

This document records the **exact step-by-step engineering workflow** proven during production so we can replicate the **motion quality, smoothness, pacing, and optical depth** on *any* new script while inventing a **fresh, original visual identity** every time (never copying the same visual skin).

---

## Step 1 — Invent a Fresh Visual Territory (Anti-Clone Rule)
Before writing a single line of code or opening After Effects, lock a **Brand-New Visual Identity** derived from the topic (never reuse the previous project's colors, apps, or props):
1. **Color Architecture (3-Tier Luminance Alternation):**
   - Pick **1 Deep Dark Base** (`L = 12–35`, e.g., Obsidian Charcoal, Deep Cobalt, Forest Espresso, Plum Noir).
   - Pick **1 Tactile Light Base** (`L = 200–248`, e.g., Architectural Ivory Paper, Warm Stone, Brushed Silver, Crisp Off-White).
   - Pick **1–2 Signature Accents** (e.g., Vermilion + Brass Gold, Electric Indigo + Amber, Terracotta + Sage).
   - **Rule:** Adjacent beats MUST alternate luminance/surface so no 3 consecutive beats feel visually flat.
2. **Typography Pairing (2 Contrasting Voices + 1 Data Voice):**
   - Editorial/Human Voice (e.g., *Instrument Serif Italic* / *Playfair Display Italic*).
   - Architectural/Impact Voice (e.g., *Syne* / *Anton* / *Inter Black* / *Space Grotesk*).
   - Telemetry/Precision Voice (e.g., *JetBrains Mono* / *Orbitron* with `font-variant-numeric: tabular-nums`).
3. **Topic-Born Physical Metaphors:**
   - Replace generic UI slides with physical/optical devices suited to the story (e.g., mechanical stopwatch, frosted glass prisms, ink threads, architectural rails, volumetric gallery spotlights, wax/ink stamps, rotoscoped subjects).

---

## Step 2 — Script, Beat Sheet & Broadcast Audio Sync (`-14 LUFS`)
1. Write a tight **20–36s** narration script broken into **7–14 visual beats** (`1.5s–3.2s` each; 1–4 punchy screen words per beat).
2. Generate or record voiceover FIRST (`edge-tts` or real voice) and measure exact sentence timestamps using `ffprobe` / waveform peaks so every motion impact lands **on the exact syllable**.
3. Layer tactile **Foley & Motion SFX** aligned to Speed-Graph peaks:
   - Whip whooshes on `AGGRESSIVE_S_WHIP` peaks
   - Crisp mechanical clicks / ink scratches on `Trim Paths` & ticks
   - Low sub-bass thud (`60–90 Hz`) on `EXPO_OUT_SNAP` & stamp impacts
   - Subtle ambient music bed ducked under narration.

---

## Step 3 — Generate & Visually Inspect Tactile Assets (Asset Gate)
Never use flat unlit CSS solids as backgrounds. Generate high-resolution tactile textures and clean cutouts in `assets/`:
- **Procedural/Photographic Surfaces (`PIL + NumPy + OpenCV`):** Wood grain stretched along natural fiber axis (`sigmaX=1.2, sigmaY=6.0`), architectural paper fiber, soft window-blind gobo shadows, dark studio vignette with bokeh orbs, fine 35mm dust overlay (`mix-blend-mode: screen`).
- **Cutouts & Video Rotoscoping (`cutout_and_roto.py`):** Run `birefnet-general` (stills) or `u2net_human_seg` (`--temporal-window 3`, video) sequentially on CPU.
- **MANDATORY CHECK:** Inspect every generated background texture and `*_qa_checkerboard.jpg` with `read_file` BEFORE coding scenes. Regenerate any texture that looks artificial or noisy.

---

## Step 4 — Author HyperFrames + GSAP (or After Effects MCP) with Hard-Won Guardrails
Follow these **6 non-negotiable technical rules** learned in production:
1. **Isolated Scene Containers:** Put every beat in its own `.scene` (`visibility: hidden; opacity: 0; perspective: 1150px`) toggled cleanly via `tl.set(id, { autoAlpha: 1 }, tStart)` and `tl.set(id, { autoAlpha: 0 }, tEnd)` so camera rigs NEVER have overlapping tweens.
2. **GSAP Owns All Animated Transforms (Zero CSS Transform Conflict):** Never put `transform: rotate(...) translateZ(...)` in CSS on any element that GSAP animates with `x/y/scale/rotation`. Set initial `z`, `rotationX/Y/Z`, `x`, `y` via `gsap.set(...)` so `hyperframes lint` passes with **`0 errors`**.
3. **100% Seek-Safe Declarative Timelines (Multi-Worker Rule):** Never use irreversible `tl.add(() => el.classList.add(...))` callbacks! HyperFrames `--workers 4` seeks arbitrarily across frames. Always animate colors, backgrounds, shadows, text typing (`onUpdate` slicing from `0..Math.round(drv.n)`), SVG `strokeDashoffset`, and `<canvas>` shaders strictly from GSAP tween values (zero `Math.random()`, zero `requestAnimationFrame`).
4. **Exact Speed-Graph Curves Only:**
   - Entrances & landings: `expo.out` (`AE 10/88`)
   - Pullbacks, whips & portals: `expo.inOut` (`AE 82/88`) + coupled `filter: blur()` peak
   - Camera glides & cursor tracking: `power3.inOut` (`AE 72/78`)
   - Exits into cuts: `power4.in` (`AE 85/0.1`) + `filter: blur(0 → 12px)` over `0.18–0.25s`
   - Reading holds: `none` (`scale 1.00 → 1.04` continuous `NEVER_DEAD_DRIFT`).
5. **Motion Blur & True Depth:** Set `data-motion-blur="on"` on `#root`, keep at least 3 depth layers (`Z0` surface, `Z1` type/support, `Z2` hero, optional `Z3` blurred foreground occluder).
6. **Lint First:** Run `npx -y hyperframes lint <project_dir>` and fix until **`0 errors`**.

---

## Step 5 — Pre-Render 24-Frame Visual Audit & Polish Loop
Before spending time on full MP4 render:
1. Capture 18–24 strategic timestamps covering every beat's entrance, peak action, and transition:
   ```powershell
   npx -y hyperframes snapshot <project_dir> --at t1,t2,... --no-end --output <project_dir>/audit/snaps
   ```
2. Visually inspect ALL generated `contact-sheet-*.jpg` grids via `read_file`.
3. Check ruthlessly for: clipped text margins, premature background leaks during zoom-ins, flat/washed-out shaders, misaligned overlays, or dead/boring framing. Fix every defect before rendering.

---

## Step 6 — High-Quality 30fps Render & Self-Approval Gate (Final Verdict)
1. Render master MP4:
   ```powershell
   npx -y hyperframes render <project_dir> --output <project_dir>/out_master_30fps.mp4 --quality high --workers 4
   ```
2. Run automated Optical Flow + 24-frame MP4 verification:
   ```powershell
   python C:\Users\alan2\.gemini\config\skills\clean-3d-ui-motion\scripts\qa_verify_video.py --input <project_dir>/out_master_30fps.mp4 --outdir <project_dir>/audit/final_qa
   ```
3. Visually inspect `audit/final_qa/qa_contact_sheet.jpg` via `read_file` and score against the **Self-Approval Rubric (Pass requires >= 8.5/10 on every axis & 0 critical flaws)**:
   - **Originalidade Visual (Anti-Clone):** Fresh palette, typography, and metaphors distinct from prior references?
   - **Fluidez & Speed-Graph (`mean_motion_diff`, `p95_motion_diff`, blur):** Crisp velocity peaks (`p95 >= 10`), zero robotic linear pops, zero dead static holds?
   - **Ritmo de Contraste de Luminância:** Clear dark ↔ light ↔ tactile surface alternation across beats?
   - **Enquadramento, Margens & Legibilidade:** Zero clipped letters, clean safe margins, instant 1-second readability?
   - **Acabamento Óptico & Áudio:** Tactile textures, depth layers, shadow realism, audio-synced impacts, `warnings: []`?
4. **Decision:** Emit **`APROVADO`** only if all 5 axes pass; otherwise emit **`REPROVADO`**, list exact defects, fix them, re-render, and re-audit.
