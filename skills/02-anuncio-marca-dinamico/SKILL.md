---
name: 02-anuncio-marca-dinamico
description: >-
  Replicates the viral 9:16 Commercial Brand Motion Graphics style decoded frame-by-frame
  from 5 benchmark brand spots (LATAM, iFood, Mercado Pago, Havaianas, McDonald's / Leandro
  Silva style): silky 30fps/24fps Speed-Graph curves with real motion blur, physical
  object continuity chains, 3D iPhone/card UI showcases, halo-free product cutouts,
  flicker-free video rotoscoping (behind-subject text & BG color-wipes), silhouette echo
  waves, kinetic marquee/ring typography, and 18 high-velocity morph transitions in After
  Effects (MCP) or HyperFrames/GSAP. Use whenever the user asks to create, replicate, or
  animate a commercial brand motion video, product promo, app showcase, or high-energy
  9:16 ad with smooth curves, cutouts, rotoscoping, and seamless transitions.
---

# Commercial Brand Motion Studio (5-Brand Forensic System)

Replicates the exact craft, cadence, Speed-Graph engineering, color-block rhythm, halo-free cutouts, flicker-free video rotoscoping, and physical continuity chains extracted via inner-canvas Optical Flow & frame-by-frame analysis (`4,374 frames`) across 5 benchmark brand commercials (*LATAM*, *iFood*, *Mercado Pago*, *Havaianas*, *McDonald's*).

Before building any edit, consult:
- [references/signature_playbook.md](./references/signature_playbook.md) — **Our original "Kinetic Tactile 3D" signature style, anti-clone 5-axis matrix, complete v4 Three.js + Distance-Field Echo + `--workers 1` production playbook, and 6-point self-audit approval gate.**
- [references/style_tokens.json](./references/style_tokens.json) — Measured Speed-Graph curves (AE Influence %, GSAP, CSS), 5 reference brand HEX palettes, cadence specs, and cutout/roto CLI commands.
- [references/transitions_and_devices.md](./references/transitions_and_devices.md) — Complete catalog of all 18 decoded transitions/visual devices and 5 kinetic typography systems.
- [references/ae_and_gsap_recipes.md](./references/ae_and_gsap_recipes.md) — Copy-paste engineering blueprints for After Effects (`after-effects` MCP) and HyperFrames/GSAP.

---

## Core Craft Laws (Non-Negotiable)

1. **Silky Real-Time Motion — Zero Accidental Posterize:**
   - Animate at **`30 fps`** (tech, fintech, summer, food crave — `70%–90%` active motion) or **`24 fps`** (filmic commercial punch).
   - Enable real **Motion Blur** everywhere: `Shutter Angle 180°` for smooth moves, **`240°–270°`** on whip-spins, silhouette scale-wipes, and portal zooms.
2. **High-Retention Commercial Pacing (`0.80s–1.16s` Median Beat):**
   - Target **`16–26` visual beats per `25–30s` spot** (`0.80s–1.16s` median beat).
   - **1 visual idea + 1–4 punchy words per beat.** Never dump slide paragraphs or hold dead static frames (`static < 25%`).
3. **Physical Continuity Over Lazy Fades (Zero Default Opacity Fades):**
   - Never fade out a scene and fade in the next. Every beat must **physically transform** into the next: CTA pill expands into the next background; product drops from phone → bag → delivery box → scooter; hero icon/silhouette scales `0 → 14×` to flood the frame; card slides out of a 3D iPhone and flips `180°` into a boarding pass.
4. **Measured Speed-Graph Curves Only (Zero Default 33% Easy-Ease):**
   - `EXPO_OUT_SNAP` (`AE 10/88`, `expo.out`) — Product/card entrances, box-wipe headlines, post-cut landings.
   - `AGGRESSIVE_S_CURVE` (`AE 82/86`, `expo.inOut`, `240°` blur) — 3D iPhone 360° spins, 180° card flips, 2×2 Bento pullbacks, logo morphs.
   - `SILKY_CAMERA_TRACK` (`AE 72/78`, `power3.inOut`) — Macro 3D screen glides, interactive cursor clicks, parallax streets.
   - `MATCH_VELOCITY_EXIT` (`AE 86/0.1`, `power4.in`, `270°` blur) — 5–7 frame exit acceleration directly into cut/portal.
   - `ELASTIC_PRODUCT_POP` (`AE 15/75`, `back.out(1.6)`) — Squash-and-stretch bounces on cutouts, coins, piggy banks, starbursts.
   - `CONTINUOUS_MARQUEE` (`linear`) — Infinite slanted/horizontal/ring background typography behind hero cutouts.
5. **Bold Brand Color-Block Rhythm + Clean Canvas Cleansers:**
   - Lock **2–3 saturated brand colors** and alternate them with crisp light palette cleansers (`#F5F6F6`, `#ECE6DF`, `#EFEFEF`, `#F8F8FD`) so every beat resets visual attention.
6. **Zero-Halo Cutouts & Flicker-Free Rotoscoping:**
   - Every still cutout must be defringed (`erode 1–2px + 0.8px feather`) and verified on a checkerboard sheet before compositing.
   - Every rotoscoped video clip must use **3-frame temporal alpha smoothing** before placing typography or color wipes behind the moving subject.
7. **True 3D Lateral Orbits & Extruded Device Depth (Zero Flat 2D Cards/Phones):**
   - Never hold a 3D phone, credit card, or browser window flat (`rotateY ~ 0°–5°`)! Build every 3D device with **real extruded thickness** (front + back + metallic left/right side rails with physical buttons + Z-separated cast shadow + floating cursor at `translateZ(+55..+75px)`).
   - Drive bold **lateral 3D camera orbits** (`rotateY: +24° → -32°`, `rotateX: +8°..+14°`) across macro UI beats, card extractions (`translateZ: +120px` in front of tilted phone), and 3D map/flight-arc stages so perspective and metallic side walls shift visibly throughout the beat.

---

## End-to-End 6-Phase Production Procedure

### Phase 0 — (Optional) Decode New Commercial Reference Videos
To extract inner-canvas palettes, active effective FPS, Speed-Graph curves, and transition strips from any new reference MP4 (including Reels inside a laptop/device frame), run:
```powershell
python C:\Users\alan2\.gemini\config\skills\02-anuncio-marca-dinamico\scripts\analyze_brand_reference.py --input ref.mp4 --outdir ./ref_analysis --roi 0.28,0.16,0.72,0.72
```
*(Omit `--roi` for full-bleed 9:16 videos.)* Inspect `sheet_*.jpg` and `transition_strips.jpg` via `read_file`.

### Phase 1 — Brand Territory & Beat Sheet (`PLANO DE EDIÇÃO · ANTIGRAVITY`)
1. Lock the target brand's **2–3 bold signature HEX colors + 1 clean off-white canvas + 1 dark contrast anchor** (anti-clone law: replicate the *motion engineering*, adapt palette & visual metaphors to the client's brand).
2. Present the Editing Plan in a scannable 6-column table (`BEAT | TEMPO | DURAÇÃO | COPY / LOCUÇÃO | CENÁRIO & PALETA | MOVIMENTO & TRANSIÇÃO`) with **`0.8s–1.4s` beats**, explicit physical continuity chains, and zero static holds.

### Phase 2 — Halo-Free Cutouts & Flicker-Free Video Rotoscoping
Run [cutout_and_roto.py](../01-ui-apps-bento-3d/scripts/cutout_and_roto.py) **sequentially on CPU** (`providers=["CPUExecutionProvider"]`, never run concurrent `rembg` processes):
- **Hero Product / Multi-Layer Ingredient Cutout:**
  ```powershell
  python C:\Users\alan2\.gemini\config\skills\01-ui-apps-bento-3d\scripts\cutout_and_roto.py cutout --input product.jpg --output product_cut.png --model birefnet-general --erode 1 --shadow
  ```
- **Video Rotoscoping (Behind-Subject Text & BG Color-Wipes):**
  ```powershell
  python C:\Users\alan2\.gemini\config\skills\01-ui-apps-bento-3d\scripts\cutout_and_roto.py roto --input clip.mp4 --outdir ./roto_out --model u2net_human_seg --erode 1 --temporal-window 3
  ```
- **QA Gate 1:** Inspect every `*_qa_checkerboard.jpg` with `read_file` before compositing (zero opaque boxes, zero white fringes).

### Phase 3 — Build in After Effects (MCP) or HyperFrames + GSAP
- **Engine A — Adobe After Effects (Editable `.aep` via `after-effects` MCP):**
  1. Check `ae_health`.
  2. Include [ae_motion_lib.jsx](../01-ui-apps-bento-3d/scripts/ae_motion_lib.jsx) for `applySpeedGraph()`, `enableMotionBlur(comp, 180)`, and `setup3DCameraDrift()`.
  3. Build modular pre-comps per beat using [references/ae_and_gsap_recipes.md](./references/ae_and_gsap_recipes.md) (Rotoscoped BG Wipe, 3D iPhone Macro Track, Silhouette Contour Echo, Product Track-Matte Portal, 2×2 Bento Pullback, Pill-to-Fullscreen Morph, Trim Paths Logo Assembly).
- **Engine B — HyperFrames / HTML5 + GSAP (Deterministic 30/60fps MP4):**
  1. Configure `data-motion-blur="on"`, `data-fps="30"` (or `"60"`), `data-width="720"`, `data-height="1280"`, `perspective: 1200px`.
  2. Load exact curves and HEX values from [references/style_tokens.json](./references/style_tokens.json).
  3. Enforce non-overlapping camera tweens (`t0 + dur === next_t0`) and paired cut velocity (`MATCH_VELOCITY_EXIT` → `EXPO_OUT_SNAP`).

### Phase 4 — Micro-SFX Punctuation (`33–44` Transients / 30s)
Layer crisp, tactile SFX synced to every kinetic peak (avg 1 transient every `0.6s–0.8s`):
- Smooth whoosh on `AGGRESSIVE_S_CURVE` & `MATCH_VELOCITY_EXIT` peaks;
- Elastic pop/bloop on `ELASTIC_PRODUCT_POP` & starburst splashes;
- Soft UI tap/click on interactive cursor hits & dropdown typing;
- Metallic shimmer/coin clink on odometers & 3D card flips;
- Deep sub-thud on hero product landings & final logo lockup.

### Phase 5 — Mandatory Frame-by-Frame Post-Render QA (Never Skip)
Run [qa_verify_video.py](../01-ui-apps-bento-3d/scripts/qa_verify_video.py) on the exported MP4:
```powershell
python C:\Users\alan2\.gemini\config\skills\01-ui-apps-bento-3d\scripts\qa_verify_video.py --input render_final.mp4 --outdir ./qa_out
```
Inspect `qa_contact_sheet.jpg` via `read_file` and confirm:
- Zero cutout halos or rotoscoping edge flicker;
- Clear brand color-block contrast + crisp light palette cleansers;
- Real motion blur visible on spin/whip/scale-wipe peaks;
- Clean typography hierarchy & safe 9:16 social margins (top 14%, bottom 20% clear of UI chrome).
