# Implementation Recipes — After Effects (MCP) & HyperFrames/GSAP

Copy-paste engineering blueprints for building the highest-impact Commercial Brand Motion devices.

---

## 1. Rotoscoped Subject + Diagonal Color-Wipe + Behind-Subject Box-Wipe Text
**Layer Stack (Top → Bottom):**
1. `Hero_Roto_FG` — Temporally-smoothed RGBA sequence / ProRes 4444 from `cutout_and_roto.py roto --temporal-window 3`.
2. `BoxWipe_Headline` — Text layer matted by an animated accent solid (`Scale X: 0→100%` over `0.22s`, anchor flip, `100%→0%` over `0.22s`, `EXPO_OUT_SNAP`).
3. `Diag_Color_Wipe` — Two angled brand solids (`rotation: -24°`) sweeping across via `AGGRESSIVE_S_CURVE` (`0.42s`, `Shutter 240°`).
4. `Original_Live_BG` — Raw footage underneath (fully replaced once `Diag_Color_Wipe` completes).

---

## 2. Silhouette Contour Echo Wave (Product Cutout → Psychedelic Brand Wipe)
- **After Effects:** Duplicate `Hero_Cutout` 4× underneath the original. On each copy `i = 1..4`: apply `Fill` (brand colors: magenta, mint, red, cobalt) + `Simple Choker` (negative matte expansion `-12 * i` or `Scale: 100 + 28 * i %`) + stagger start by `2 frames` using `EXPO_OUT_SNAP`. Rotate the top hero `0° → 90°` (`AGGRESSIVE_S_CURVE`) and shoot upward offscreen on `MATCH_VELOCITY_EXIT`.
- **HyperFrames/GSAP:** Pre-generate SVG silhouette or CSS `drop-shadow` / scaled colored mask layers (`mask-image: url(cutout.png)`), animate `scale: 1 → 4.5` staggered by `0.06s` with `expo.out`.

---

## 3. Macro 3D iPhone UI Track + Sequential Cursor Clicks
- Build the mobile app UI inside a `2×` precomp (`1080×2200`) so macro close-ups remain razor-sharp.
- Make `Phone_3D_Comp` a 3D layer (`rotY: -18°`, `rotX: +6°`, subtle metallic bevel + soft floor shadow).
- Parent a `3D Camera` to `Cam_Track_Null`. Keyframe `Cam_Track_Null` Position X across each service card (`0.75s` glide per station using `SILKY_CAMERA_TRACK`, `AE 72/78` or `power3.inOut`).
- Sync `Brand_Cursor` position to land on each card center (`EXPO_OUT_SNAP`), scale cursor `1.0 → 0.82 → 1.0` (`0.14s`) on click, and pop card fill to brand accent + `ELASTIC_PRODUCT_POP` (`scale 1.0 → 1.08 → 1.0`).

---

## 4. 3D Phone 360° Spin + Concentric Echo Ripples
- Animate `Phone_3D_Null` `rotationY: 0° → 360°` over `0.55s` with `AGGRESSIVE_S_CURVE` (`AE 82/86`, `gsap: expo.inOut`, `Motion Blur 240°`).
- Swap front/back faces cleanly at `rotationY = 90°` and `270°` (`backface-visibility: hidden` in CSS/HyperFrames, or expression `toCompVec([0,0,1])[2] > 0 ? 100 : 0` in AE).
- Behind the phone, stagger 4 rounded-rect strokes/fills (`scale: 0.4 → 2.6`, `0.07s` stagger, `expo.out`) transitioning background from Brand Color A → Brand Color B.

---

## 5. Pill / CTA Button-to-Fullscreen Background Morph
- Place the interactive button (`#cta-pill`) centered at the bottom third of the beat.
- On cursor click (`t = T`):
  1. Press bounce (`scale: 1 → 0.92`, `0.08s`).
  2. Fade button text out (`0.08s`) while scaling pill explosively (`scale: 0.92 → 18`, `border-radius: 40px → 0px`, `0.28s`, `MATCH_VELOCITY_EXIT` / `power4.in`).
  3. At `t = T + 0.28s`, cut seamlessly to the next beat whose background matches the exact HEX color of the expanded pill, and snap the new headline in with `EXPO_OUT_SNAP`.

---

## 6. Product Silhouette Clipping-Mask Video Portal
- **After Effects:** Put `Hero_Cutout_Alpha` directly above `Macro_Footage_Layer` and set `Macro_Footage_Layer` Track Matte to **Alpha Matte (`Hero_Cutout_Alpha`)**. Add a clean `Stroke` (`4px`, white/gold) around `Hero_Cutout_Alpha` so the product outline stays crisp over the solid brand backdrop.
- **HyperFrames/GSAP:** Apply `mask-image: url(hero_cutout.png); mask-size: contain; mask-repeat: no-repeat;` onto the `<video>` or frame-sequence container, and animate `scale: 0.85 → 1.04` (`EXPO_OUT_SNAP`) while scrolling kinetic typography behind it.

---

## 7. Camera Pullback into 2×2 Bento Split-Screen Grid
- Construct a `2×2` master grid container (`1440×2560` or `200% × 200%`) holding 4 distinct color-blocked product/UI tiles.
- Start camera zoomed `200%` centered strictly on Tile 1 (`top-left`).
- Over `0.55s` (`AGGRESSIVE_S_CURVE`), zoom camera out to `100%` (`scale: 2.0 → 1.0`) and center `(0, 0)` so all 4 tiles lock into the viewport simultaneously, then pop a centered pill badge (`ELASTIC_PRODUCT_POP`) over the grid intersection.

---

## 8. Concentric Bullseye 3-Ring Iris Wipe (5-Frame Mood Pivot)
- Stack 3 centered `<circle>` / Shape Layer ellipses (`Ring_1` Accent, `Ring_2` White/Gold, `Ring_3` Next Scene BG Color).
- Animate each `scale: 0 → 1600px` over `0.24s` (`MATCH_VELOCITY_EXIT`) staggered by **`0.04s–0.05s`** (`1–2 frames` at 30fps).
- As soon as `Ring_3` fills all 4 corners, reveal the incoming scene's hero cutouts with `ELASTIC_PRODUCT_POP`.

---

## 9. Hard-Won HyperFrames Directional Motion Blur Fix (Mandatory when using 3D)
- **Gotcha:** HyperFrames' automatic `data-motion-blur="on"` falls back to `movers=0` whenever `transform-style: preserve-3d` is present (`fp=threeD`), leaving fast whips, 3D flips, and odometers razor-sharp without streak blur!
- **Definitive Solution:** Always declare seek-safe directional SVG `<filter>` nodes (`#mb-x` with `stdDeviation="dx 0"`, `#mb-y` with `stdDeviation="0 dy"`, `#mb-diag` with `stdDeviation="d d*0.85"`) and drive them deterministically from GSAP (`onUpdate` on a velocity proxy `0 → peak → 0`) synchronized to every whip, 3D flip, odometer roll, and giant silhouette wipe.
- **Scale & Presence Rule:** Hero headlines (`64–74px`), brand logos (`75–82%` of stage width), luminous titanium iPhone frames (`66%` width, zooming to `2.55×` full-bleed for macro app tracks), and giant anchor numbers (`190–220px`) must own the 9:16 canvas with zero timid empty margins.

---

## 10. Distance-Field Silhouette Contour Echo Waves (`cv2.distanceTransform`)
- Whenever a reference radiates organic stepped color layers directly OUTWARD from a cutout subject's exact contour (e.g., LATAM Take 1 Crimson → Indigo → White blooming from the Boeing 777; Havaianas rainbow waves), **never fake it with straight diagonal wipes**:
  1. Pad the cutout alpha mask generously (`420px` margin) and compute `cv2.distanceTransform((alpha < 128).astype(np.uint8), cv2.DIST_L2, 5)`, normalized to 8-bit grayscale (`distmap.png`).
  2. Map `dist` (`0..255`) via a deterministic 256-entry `Uint32Array` Color LUT (`680×480` canvas + CSS `filter: blur(5px)`), painting 4 stepped translucent echo bands right behind the expanding threshold radius (`rCrim`, `rInd`, `rWht`), locked to the exact same transform as the hero cutout.

---

## 11. Real Three.js WebGL PBR 3D Device & Card Rig (HyperFrames Seek-Safe)
- When a commercial showcases a **real 3D iPhone or beveled metallic credit card** with lateral 3D camera orbits, prefer **Three.js WebGL** (`preserveDrawingBuffer: true`, `PMREMGenerator` studio softbox reflections, `ExtrudeGeometry` curved bevels, physical side buttons, rear camera plateau, and `CanvasTexture` UI screens) driven deterministically inside GSAP `onUpdate` (zero `requestAnimationFrame`).
- **Color Fidelity Rule:** Keep `MeshPhysicalMaterial` (`metalness: 0.90, roughness: 0.20, clearcoat: 0.85`) on the **metallic titanium chassis & buttons**, but use `MeshBasicMaterial({ map: screenTex, toneMapped: false })` on the **glass UI screen, cursor, and white card faces** so ACES Filmic tone mapping never washes out exact brand HEX colors!
- **Windows GPU Stability Rule:** Always pass `--workers 1` to `hyperframes render` whenever a composition uses WebGL / Three.js so parallel headless Chrome processes never contend for the GPU and trigger `CONTEXT_LOST_WEBGL`.
