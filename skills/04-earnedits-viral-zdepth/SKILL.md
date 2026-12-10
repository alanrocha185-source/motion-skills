---
name: 04-earnedits-viral-zdepth
description: >-
  Replicates the viral EarnEdits & 2.5D Documentary Collage 9:16 motion editing styles
  decoded frame-by-frame across 6 benchmark videos: Editorial Rotoscoping (15fps Hybrid),
  Clean 3D UI Dark/Light Contrast (30fps Silky), Museum Collage 3D Lighting (30fps),
  Renaissance Paper Puppet Theater (12fps Post-Blur — Mona Lisa style), 2.5D Dark-Grid
  Documentary & Behind-Subject Rotoscoping (30fps Silky — Sequoia style), and Hybrid
  Selective-Cadence Cinema Diorama (12fps dioramas + 30fps FX/UI — The Odyssey style).
  Use whenever analyzing reference videos frame-by-frame or producing high-retention 9:16
  edits with smooth Speed-Graph curves, zero-halo cutouts, flicker-free rotoscoping
  (behind-subject text, logos behind hands, 3D ribbon wraps), 4-plane Z-depth, and
  tactile transitions in After Effects (MCP) or HyperFrames/GSAP.
---

# EarnEdits Viral Motion Studio (Hybrid 6-Pillar Workflow)

Replicates the exact craft, pacing, color-luminance rhythm, camera physics, rotoscoping, and smooth Speed-Graph engineering extracted via frame-by-frame Optical Flow analysis (`6,571 frames @ 30fps`) across 6 benchmark edits (*Netflix*, *They Copied Your Product*, *Edvard Munch — The Scream*, *Mona Lisa Puppet Theater*, *Sequoia Capital 2.5D Dark-Grid*, *Christopher Nolan's The Odyssey*).

Before authoring beats, consult:
- [references/replication_process_runbook.md](./references/replication_process_runbook.md) — Complete end-to-end learned process: forensic 6fps decoding, automatic cadence classification (Modes A/B/C/D), 4 rotoscoping architectures, dual-engine build, and 3-Gate QA.
- [references/original_style_workflow.md](./references/original_style_workflow.md) — Complete 6-step Anti-Clone production workflow, HyperFrames/GSAP seek-safety guardrails, and Self-Approval Rubric (READ THIS whenever creating an original edit on a new topic).
- [references/style_tokens.json](./references/style_tokens.json) — Measured Speed-Graph curves (AE/CSS/GSAP), exact HEX palettes across all 6 pillars, cadence specs, typography pairings.
- [references/visual_playbook.md](./references/visual_playbook.md) — Complete catalog of all 6 Visual Pillars, luminance contrast rhythm, and 49 signature scene/transition devices.
- [references/ae_and_gsap_recipes.md](./references/ae_and_gsap_recipes.md) — Copy-paste implementation recipes for After Effects (`after-effects` MCP) and HyperFrames/GSAP (including 12fps Post-Blur, Selective Cadence Mixing, 3D Ribbon Wrap Roto, Behind-Subject Color Pass-Through, Double-Door Push-Through, and Unrolling Scroll UI).

---

## Core Craft Laws (Non-Negotiable)

1. **Choose the Exact Cadence Mode (Never Accidental Stutter):**
   - **Mode A — Hybrid Editorial 15fps (*Netflix* look):** Animate 100% smoothly at `30fps` with real motion blur (`Shutter 180°–240°`), then apply **`Posterize Time = 15 fps`** as the final adjustment layer (every step holds 2 frames while carrying real 30fps motion blur).
   - **Mode B — Silky Real-Time 30fps (*Copied Product* / *The Scream* / *Sequoia* look):** Full `30fps` smooth playback (`>= 80%` frames in motion, `96%+` 1-frame updates) with zero global posterize.
   - **Mode C — Renaissance Puppet Theater 12fps (*Mona Lisa* look):** Animate smoothly at `30fps` with heavy directional motion blur (`Shutter 240°`), then apply **`Posterize Time = 12 fps`** (alternating 2-frame/3-frame holds for tactile stop-motion craft).
   - **Mode D — Selective Mixed Cadence (*The Odyssey* look):** Narrative editorial dioramas at **`12 fps` post-blur**, while sparkles, `Trim Paths` neon ribbons, rack-focus blooms, and clean product/UI flat-lay outros run at **`24–30 fps` silky smooth**.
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
When the user supplies new reference videos to absorb, run the `v2.0` forensic analyzer (6fps sheets + automatic cadence classification + step-hold histogram + per-5s effective FPS + Optical Flow vectors + 1Hz HEX palettes):
```powershell
python C:\Users\alan2\.gemini\config\skills\04-earnedits-viral-zdepth\scripts\analyze_reference_video.py --inputs video1.mp4 video2.mp4 --outdir ./ref_analysis --sheet-fps 6
```
Inspect **all** generated `sheet_XX.jpg` contact sheets via `read_file` and read `curves_and_palettes.json` to lock cadence mode (`A/B/C/D`), Speed-Graph velocity peaks, cut timings, luminance rhythm, and HEX palettes.

### Phase 1 — Beat Sheet & Visual Pillar Selection (`1.35s–2.60s` median beat)
1. Pick the dominant pillar (or hybrid mix) based on the topic:
   - **Pillar 1 (Editorial & Rotoscopia — Mode A 15fps):** Business stories, biographies, brand turnarounds (*Netflix* style).
   - **Pillar 2 (Clean 3D UI & Contrast — Mode B 30fps):** SaaS, creator mindset, apps, offers (*Copied Product* style).
   - **Pillar 3 (Museum Collage & 3D Lighting — Mode B 30fps):** Art, history, psychology, storytelling (*The Scream* style).
   - **Pillar 4 (Renaissance Paper Puppet Theater — Mode C 12fps Post-Blur):** Historical/art explainers with articulated cutout puppets, double-door portals, and unrolling scroll UI (*Mona Lisa* style).
   - **Pillar 5 (2.5D Dark-Grid Doc & Roto — Mode B 30fps Silky):** Finance, tech, VC, business breakdowns with obsidian square grid, 3D perspective floors, sky-cutout reveals, and giant logos gliding behind rotoscoped hands (*Sequoia* style).
   - **Pillar 6 (Hybrid Selective-Cadence Cinema Diorama — Mode D 12fps+30fps):** Film/culture/editorial deep dives mixing 12fps dioramas & `Z3` blurred foreground walkers with 30fps sparkles, 3D front/back neon ribbon wraps, emotional warm↔cold flips, and silky flat-lay UI outros (*The Odyssey* style).
2. Present the Editing Plan in a scannable 6-column table (`BEAT | TEMPO | DURAÇÃO | NARRAÇÃO | CENÁRIO & PALETA | MOVIMENTO & TRANSIÇÃO`) ensuring luminance contrast between adjacent beats and 1–4 punchy words per visual beat.

### Phase 2 — Precision Cutouts, Video Rotoscoping & Asset Prep
Use [cutout_and_roto.py](../../01-ui-apps-bento-3d/scripts/cutout_and_roto.py) sequentially on CPU (`providers=["CPUExecutionProvider"]`, never run concurrent `rembg` processes):
- **Still Cutouts (portraits, hands with brush/pen, props, phones, planes):**
  ```powershell
  python C:\Users\alan2\.gemini\config\skills\01-ui-apps-bento-3d\scripts\cutout_and_roto.py cutout --input asset.jpg --output asset_cut.png --model birefnet-general --erode 1 --shadow
  ```
- **Video Rotoscoping (for Behind-Subject Text & Selective Color Pop):**
  ```powershell
  python C:\Users\alan2\.gemini\config\skills\01-ui-apps-bento-3d\scripts\cutout_and_roto.py roto --input clip.mp4 --outdir ./roto_out --model u2net_human_seg --erode 1 --temporal-window 3
  ```
- **Validation Gate 1:** Visually inspect every `*_qa_checkerboard.jpg` with `read_file` before compositing.

### Phase 3 — Build in After Effects (MCP) or HyperFrames + GSAP
- **Engine A — Adobe After Effects (Editable `.aep`):**
  1. Check `ae_health` via `after-effects` MCP.
  2. Include [ae_motion_lib.jsx](../../01-ui-apps-bento-3d/scripts/ae_motion_lib.jsx) for Speed-Graph easing (`applyCurve`), 3D Camera Drift + DoF (`setup3DCameraDrift`), and `enableMotionBlur(comp, 180)`.
  3. Build modular pre-comps per beat using recipes in [references/ae_and_gsap_recipes.md](./references/ae_and_gsap_recipes.md) (Portal Zoom-Through, Double-Door Push-Through, Behind-Subject Roto Sandwich, Sky-Cutout Behind-Building, B&W Roto Hand + Giant Passing Logos, 3D Figure-8 Ribbon Wrap, Single-Stage Warm↔Cold Color Flip, Selective Color Pop Flicker, Whip-Pan Diorama, Match-Scale UI Pullback, Unrolling Scroll UI).
  4. Apply `Posterize Time` strictly by target mode: **Mode A** (`15 fps` master), **Mode B** (none — `30 fps` silky), **Mode C** (`12 fps` master over 30fps blur), **Mode D** (`12 fps` inside diorama precomps + native `30 fps` for sparkles, ribbons & UI outro).
- **Engine B — HyperFrames + GSAP (Deterministic MP4):**
  1. Set `data-motion-blur="on"`, `data-fps="30"`, `data-width="720"`, `data-height="1280"`.
  2. Load exact curves and HEX values from [references/style_tokens.json](./references/style_tokens.json).
  3. Never overlap GSAP camera tweens; enforce paired velocity across every non-flash cut (`MATCH_VELOCITY_EXIT` → `EXPO_OUT_SNAP`).

### Phase 4 — Audio-Sync Micro-SFX & Final Render
Pair every physical beat with tactile audio punctuation: paper/tape rip, shutter click, subtle mechanical typing, whoosh aligned to `AGGRESSIVE_S_WHIP` velocity peaks, soft bass thud on `EXPO_OUT_SNAP` landings, and subtle film grain/dust overlay (`opacity 6–12%`).

### Phase 5 — Mandatory Frame-by-Frame QA Gate (Never Skip)
Before delivering any render, run [qa_verify_video.py](../../01-ui-apps-bento-3d/scripts/qa_verify_video.py) on the exported MP4:
```powershell
python C:\Users\alan2\.gemini\config\skills\01-ui-apps-bento-3d\scripts\qa_verify_video.py --input render_final.mp4 --outdir ./qa_out
```
Inspect `qa_contact_sheet.jpg` via `read_file` and confirm:
- Zero cutout halos or rotoscoping flicker;
- Clear luminance contrast rhythm across beats;
- Crisp typography margins and legible behind-subject hierarchy;
- Real motion blur visible on whip peaks and zero dead static holds.
