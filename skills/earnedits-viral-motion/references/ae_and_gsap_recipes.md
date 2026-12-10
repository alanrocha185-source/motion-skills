# After Effects (MCP) & HyperFrames/GSAP Implementation Recipes

Copy-paste engineering blueprints for the highest-impact EarnEdits motion devices.

---

## 1. Behind-Subject Rotoscoped Text Sandwich (Pillar 1)
**Layer Stack (Top → Bottom):**
1. `Hero_Roto_Color` (`ProRes 4444` or PNG RGBA sequence from `cutout_and_roto.py roto --temporal-window 3`, `Z = -80` in 3D)
2. `Kinetic_Title_Layer` (Bold Grotesk or Italic Serif, `Z = 0`, animated with `EXPO_OUT_SNAP` + subtle drop shadow on backdrop)
3. `BG_Footage_Noir` (`Tint` / `Hue-Sat -85`, `Camera Lens Blur = 4–8px`, `Z = +120` for real parallax)

**Camera Rig:** Push `Cam_Rig_Null` smoothly from `Z = 0 → -95` (`NEVER_DEAD_DRIFT`), so the hero grows faster than the text and the text separates optically from the B&W background.

---

## 2. Selective Color Pop Flicker (Pillar 1 — Cash / Hero Object)
1. Duplicate the clip or place a cutout mask over the target object (e.g., cash stacks).
2. Base layer: desaturated (`Saturation -75` or `Tint 85%`).
3. Masked top layer: apply `Hue/Saturation` (Colorize or high saturation `#A8C91F`) + `Exposure +0.3`.
4. Animate **Hold Keyframes** on top layer Opacity synchronized to the narrator's key word: `0% → 100% (beat) → 0% (2 frames) → 100%` + brief 6-frame `Camera Lens Blur` rack-focus pulse (`0 → 10 → 0`).

---

## 3. Portal Zoom-Through + B&W-to-Color Bloom (Pillar 1)
- Parent `Inner_Scene_Precomp` (masked to the frame inner opening) and `Gold_Frame_Cutout` to `Portal_Null`.
- Scale `Portal_Null` from `100% → 340%` over `1.8s` using `AGGRESSIVE_S_WHIP` (`AE 82/88` or GSAP `expo.inOut`).
- On `Inner_Scene_Precomp`, animate `Tint Amount to Tint` from `100% → 0%` right as `Portal_Null` crosses `180%–260%` scale (the exact moment the frame edges exit screen!).

---

## 4. Continuous Horizontal Whip-Pan Diorama (Pillar 1)
- Create a wide precomp (`2880×1280` or `3240×1280` for 3–4 stations) with one continuous B&W wall texture and 3 staged stations spaced `900px` apart.
- Animate `Cam_Rig_Null` Position X between stations over `0.45s` with `AGGRESSIVE_S_WHIP` (`AE 82/88`, `Shutter Angle = 240°`) + directional blur peak (`0 → 28px → 0`).
- Hold each station for `1.2s–1.8s` with `NEVER_DEAD_DRIFT` (`±12px` slow slide).

---

## 5. Match-Scale Pullback: Fullscreen Graphic → Instagram Post (Pillar 2)
- Place the full-screen animated graphic (`Neon_Panel_Comp`) *inside* `IG_Post_Comp` at its exact square feed slot.
- Start the 3D camera zoomed tightly into `IG_Post_Comp` so `Neon_Panel_Comp` fills 100% of the `720×1280` viewport.
- At the cut beat, pull camera Z back (`0.55s`, `AGGRESSIVE_S_WHIP`) to reveal the white Instagram UI chrome, then glide down (`0.65s`, `SILKY_CAMERA_GLIDE`) to the caption typing word-by-word.

---

## 6. Camera-Follow-Typing & Vertical Stepper Glide (Pillar 2)
- Build the UI card (`Apple Notes` or `3-Node Stepper`) at `2x` resolution (`1440×2560`) inside a 3D layer so zooming in stays razor-sharp.
- Animate text reveal via character index (AE Text Animator `Range Selector` or JS substring) paired with a blinking caret (`steps(1)`).
- Keyframe `Cam_Rig_Null` Position X/Y to smoothly track the active caret or active glowing node (`SILKY_CAMERA_GLIDE`, `AE 72/78`), never holding the full screen static while text types.

---

## 7. Damped Pendulum Framed Painting Drop (Pillar 3)
- Move the painting layer's **Anchor Point** to the top-center nail coordinate (`[width/2, 18]`).
- Keyframe Z Rotation over `1.3s`: `t=0: -28°` → `t=0.38s: +14°` → `t=0.72s: -6°` → `t=1.02s: +2°` → `t=1.30s: 0°` with `65%/65%` smooth bell ease on every bounce (or GSAP `elastic.out(1, 0.45)`).
- Cast a dynamic `Drop Shadow` whose direction shifts slightly opposite the swing angle.

---

## 8. Center-Locked Match-Cut Background & Lighting Swap (Pillar 3)
- Keep `Hero_Painting` strictly locked at `[360, 640]` (identical scale & position across 3 consecutive beats).
- Hard-cut or fast-wipe (`0.15s`) the background stack underneath:
  1. `BG_Cutting_Mat` (`#326849`, cutout hand exits frame)
  2. `BG_Slate_Wall` (`#1D2D37` + diagonal shadow gobo)
  3. `BG_Spotlight_Cone` (additive triangular volumetric beam `#A6C3CB` + blurred floating dust motes).
- Because the eye stays locked on the identical center hero, the lighting/world shift feels hypnotic and cinematic.

---

## 9. Mode A (`15 fps` Hybrid) Adjustment Layer Recipe
- **After Effects:** Add an Adjustment Layer on top of the final 30fps master comp (with `Motion Blur` enabled on all underlying layers) and apply `Effect → Time → Posterize Time` set to **`15`**.
- **HyperFrames / FFmpeg:** Render smooth `30fps` master with `data-motion-blur="on"`, then posterize cleanly while keeping 30fps container compatibility:
  ```powershell
  ffmpeg -y -i out_smooth30.mp4 -vf "fps=15,fps=30" -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a copy out_hybrid15.mp4
  ```

---

## 10. Mode C (`12 fps` Post-Blur Puppet Theater) & Mode D (Selective Per-Layer Cadence)
- **Mode C (12fps Post-Blur Master — *Mona Lisa* look):**
  - Animate ALL transforms, puppet limbs, camera whips, and motion blur smoothly at `30fps` (`Shutter 240°`), then apply `Posterize Time = 12` on the top Adjustment Layer (or FFmpeg `-vf "fps=12,fps=30"`). Produces the signature alternating `2-frame / 3-frame` tactile stop-motion rhythm *without* losing silky motion blur on whips.
- **Mode D (Selective Cadence Mixing — *The Odyssey* look):**
  - Put narrative diorama precomps (cutout subjects, Z3 walkers, speech bubbles) inside a `Precomp_Diorama` with `Posterize Time = 12`.
  - Keep **optical FX** (4-point paparazzi sparkles, `Trim Paths` neon ribbon wraps, rack-focus blur blooms) and **clean UI/flat-lay outros** OUTSIDE that precomp at native `30fps`.

---

## 11. 3D Figure-8 Ribbon Wrap Around Rotoscoped Subject (In-Front + Behind)
1. Prepare the rotoscoped subject (`Subject_Roto_RGBA`, `Z = 0`).
2. Create TWO identical copies of the animated neon `Trim Paths` path (`#988E16`, 3–5px stroke + subtle outer glow):
   - `Ribbon_Front` placed **above** `Subject_Roto_RGBA`, masked with feathered polygons only over the crossing segments that pass in front of the torso.
   - `Ribbon_Back` placed **below** `Subject_Roto_RGBA` (unmasked, so the subject naturally occludes the back passes).
3. Drive both `strokeDashoffset` / `Trim Paths End` from the exact same `0 → 100%` GSAP (`power3.inOut`) or AE driver so the ribbon continuously orbits in 3D around the body.

---

## 12. Rotoscoped B&W Hand/Device with Giant Colored Logos Passing Behind (Pillar 5)
1. Run `cutout_and_roto.py roto --input hand_phone.mp4 --outdir ./roto_hand --model u2net_human_seg --erode 1 --temporal-window 3`.
2. Layer Stack (Top → Bottom):
   - `Z2`: `Hand_Phone_Roto` (desaturated B&W `Saturation -100`, slight contrast boost, soft drop shadow).
   - `Z1`: Giant full-color app logos (`scale 160–220%`, `Gaussian Blur 6–10px`) sliding horizontally `x: +900 → -900` (`SILKY_CAMERA_GLIDE`, `0.75s` each).
   - `Z0`: Pure Obsidian Square Grid (`#050805` + `1px` `rgba(255,255,255,0.06)` 48px CSS/shape grid).

---

## 13. Single-Stage Emotional Color-Grade Flip (Warm Gold ↔ Cold Steel)
- Keep identical camera framing & background architecture.
- Prepare two pre-graded layer groups (`Stage_Warm_Gold` with happy/holding cutout + clapping Z3 hands; `Stage_Cold_Steel` with facepalm cutout + pointing Z3 hands).
- Across a `0.20s` (6-frame) transition window, slam a directional/radial blur peak (`0 → 26px → 0`, `expo.inOut`), micro-zoom punch (`scale 1.0 → 1.06 → 1.0`), and hard-swap visibility right at the peak blur frame (`t + 0.10s`) while `30fps` 4-point flash sparkles keep popping seamlessly across the cut.

---

## 14. Physical Unrolling Scroll UI & Double-Door Push-Through (Pillar 4)
- **Unrolling Scroll:** Place the live UI precomp inside a centered `overflow: hidden` / `Track Matte` container whose `width` expands `0 → 640px` (`expo.out`, `0.85s`) in exact lockstep with `Left_Roller_Hand` (`x: 0 → -320px`) and `Right_Roller_Hand` (`x: 0 → +320px`).
- **Double-Door Push-Through:** Set `Left_Door` anchor at its left hinge (`transform-origin: left center`), `Right_Door` anchor at its right hinge (`right center`), split the parchment title note into left/right halves parented to each door, and animate `rotationY: 0 → ±105°` (`expo.inOut`) as the 3D camera pushes Z forward (`scale 1.0 → 2.6x` + DoF blur peak `0 → 16px → 0`) into the scene behind the doors.
