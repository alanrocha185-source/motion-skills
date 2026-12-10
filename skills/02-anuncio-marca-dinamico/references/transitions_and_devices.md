# 18 Signature Transitions & 5 Kinetic Typography Systems

Decoded frame-by-frame from the 5 commercial brand benchmarks (LATAM, iFood, Mercado Pago, Havaianas, McDonald's). Pick 4–6 complementary devices per 25–30s spot to create seamless physical flow without visual clutter.

---

## Group A — Cutouts, Rotoscoping & Live-Action Integration

| # | Device | Reference | Core Mechanic |
| :-: | :--- | :--- | :--- |
| **01** | **Rotoscoped BG Color-Wipe** | V1 LATAM (`0.00–1.75s`) | Isolate moving subject via `roto` (`temporal-window 3`); sweep a diagonal 2-tone brand color wipe behind the subject while box-wipe text sits between subject and background. |
| **02** | **Behind-Subject Moving Text** | V4 Havaianas (`11.75–13.75s`) | Place bold kinetic typography on `Z = 0` sandwiched between the temporally-smoothed rotoscoped subject (`Z = -60`) and the live-action plate (`Z = +80`). |
| **03** | **Exploded Multi-Layer Cutout Stack** | V5 McDonald's (`0.25–0.75s`) | Separate product into 5–7 individual PNG cutouts; drop each layer with `0.04s` stagger and `ELASTIC_PRODUCT_POP` squash-and-stretch on impact. |
| **04** | **Silhouette Contour Echo Wave** | V4 Havaianas (`1.10–1.50s`) | Duplicate product alpha matte 4–5 times with progressive stroke/expand + vibrant brand fills, staggered by `2 frames` outward while hero rotates `90°` and exits. |
| **05** | **Silhouette Clipping-Mask Portal** | V5 McDonald's (`11.25–12.25s`) | Use hero product silhouette as an Alpha Track Matte (`clip-path` / SVG mask) revealing live-action macro texture footage (sizzling bacon, pouring coffee, sparks) inside the product shape. |

---

## Group B — 3D UI, Devices & Physical Continuity Chains

| # | Device | Reference | Core Mechanic |
| :-: | :--- | :--- | :--- |
| **06** | **Macro 3D Screen Glide + Cursor** | V1 LATAM (`4.50–7.25s`) | Angle 3D phone (`rotY -18°`, `rotX +8°`); zoom camera tight onto app cards and pan smoothly (`SILKY_CAMERA_TRACK`) as a branded cursor clicks each card, triggering active color + scale bounce. |
| **07** | **3D Phone 360° Spin + Echo Ripples** | V2 iFood (`5.25s`) / V3 MP (`5.00s`) | Spin 3D phone `0° → 360°` on Y-axis (`AGGRESSIVE_S_CURVE`, `240°` blur) while 3–4 concentric rounded rectangles expand behind it in alternating brand tones. |
| **08** | **Card Extraction + 180° 3D Flip** | V1 LATAM (`8.50–11.00s`) | Slide a card horizontally out of the 3D phone (`EXPO_OUT_SNAP`), run a fast blurred odometer, then execute a `180°` Y-axis 3D flip swapping front face to a crisp confirmation/boarding pass. |
| **09** | **Physical Object Continuity Chain** | V2 iFood (`7.25–11.50s`) | Chain 3–4 literal cause-and-effect beats: product jumps out of phone → drops into branded bag → bag drops into delivery box → lid snaps shut → streak morphs into parallax street scene. |
| **10** | **Camera Pullback → 2×2 Bento Grid** | V5 McDonald's (`18.23–19.00s`) | Start fullscreen on 1 hero tile, pull camera Z back (`AGGRESSIVE_S_CURVE`) to reveal a 2×2 color-blocked grid of 4 synchronized hero variations + center CTA pill. |

---

## Group C — High-Velocity Transitions & Logo Assemblies

| # | Device | Reference | Core Mechanic |
| :-: | :--- | :--- | :--- |
| **11** | **Diagonal Ribbon Slash Wipe** | V1 LATAM (`3.44–3.57s`) | A `1px` diagonal accent hairline expands rapidly into a thick color band (`0.16s`) paired with an incoming 3D object shooting upward with directional blur. |
| **12** | **Hero Icon Scale-Through Wipe** | V1 Plane (`25.3s`) / V2 Map Pin (`17.1s`) | Scale a solid-color brand icon/silhouette from `0% → 1400%` (`MATCH_VELOCITY_EXIT`, `270°` blur) until its fill covers 100% of the viewport to launch the next scene. |
| **13** | **Pill / CTA Button-to-BG Morph** | V1 (`20.6s`), V2 (`23.9s`), V3 (`34.2s`) | Cursor clicks a rounded pill button; the pill accelerates outward (`border-radius` softens to `0`) until it becomes the full-bleed background of the next beat. |
| **14** | **Oval / Circle / Arch Portal Zoom** | V1 Window (`14.0s`), V2 Door (`14.6s`), V4 Loupe (`6.75s`) | Expand a circular macro magnifier, airplane window oval, or architectural doorway (`AGGRESSIVE_S_CURVE`) straight into full-frame live-action footage. |
| **15** | **Concentric Bullseye Iris Wipe** | V5 McDonald's (`7.77s`, `12.47s`) | Fire 3 staggered expanding circles (`2 frames` apart) in brand accent → cleanser white → target scene color to pivot mood dramatically in `5–6 frames`. |
| **16** | **Radial Product Flower → Iris** | V4 Havaianas (`9.50–11.25s`) | 12 dots arrange in a ring, bloom radially into 12 colored product cutouts like petals; center circle expands as a live-action iris while all 12 products fly offscreen. |
| **17** | **Venetian-Blind Marquee Wipe** | V5 McDonald's (`2.25s`, `17.25s`) | 6–8 horizontal alternating color ribbons slide in opposing X directions (`L↔R`, `AGGRESSIVE_S_CURVE`) to wipe the screen clean. |
| **18** | **Object-to-Logo Morph + Trim Paths** | All 5 benchmarks | Flatten hero product into a stroke that morphs into the wordmark (V4), collide orbital Trim-Path arcs into emblem (V3), blink typographic letters + Trim-Path smile/arches (V2/V5). |

---

## 5 Kinetic Typography Systems

1. **Box-Wipe Reveal:** Accent rectangle scales `X: 0 → 100%` from left anchor, flips anchor to right, and collapses `100% → 0%` revealing crisp headline (`EXPO_OUT_SNAP`).
2. **Slanted Filled/Outline Marquee Wall:** 5–7 tilted rows (`-8°` to `-12°`), odd rows solid fill, even rows `2px` hollow stroke, scrolling continuously in opposing directions behind the hero cutout.
3. **Concentric Rotating Ring Typography:** 2–3 circular text rings around a central circular video portal, alternating CW (`+25°/s`) and CCW (`-20°/s`) rotation.
4. **Motion-Blurred Rolling Odometer:** Rapid numeric count (`tabular-nums`) with vertical directional blur (`0 → 18px → 0`) peaking during maximum digit speed and snapping crisp on landing.
5. **Interactive Type-On Search / CTA Pill:** Character-by-character type reveal with blinking caret (`steps(1)`) + staggered dropdown pills or cursor click triggering Pill-to-BG Morph.
