# AI Prompt Architecture, Stabilization & Beat-Locked Retiming

## 1. Character & Scene Continuity Formula

Always lock **5 exact anchors** across every shot prompt:
1. **Identity:** Exact age, build, skin tone, hair cut/length/color.
2. **Wardrobe:** Exact garment type, color, texture, collar/sleeves, footwear.
3. **Environment & Light:** Room surface, ONE consistent key-light direction (`from upper left` / `directly behind`), background mood.
4. **Camera & Framing:** Aspect ratio (`9:16`), focal distance, static tripod vs single smooth move, exact head position in frame.
5. **Negative hygiene:** `No text, no logos, no badges, no watermarks, no finger counting.`

## 2. Non-Linear Speed-Ramp Curve (Locking Action Peak to Beat)

Instead of uniform speed:
- Define monotonic control points `(out_time_s, src_time_s)`:
  - `0.0 → 0.0` (quiet setup)
  - `1.0 → 0.4` (build tension slightly slowed)
  - `1.2 → 2.6` (fast ramp so strike/explosion hits right on beat slam)
  - `3.2 → 5.6` (slow-motion dramatic tail carrying into next cut)
- Use `scripts/retime_clip.py` to sample smoothly with linear frame blending (`cv2.addWeighted`) so ramps look silky rather than stuttery.

## 3. Hybrid Compositing Checklist (AI Plate + Manual Graphics)
- Match film grain/halftone & vignette across AI plate and Python/Blender overlays.
- Match key-light direction so drop shadows from 2D cards / 3D objects agree with the AI plate's shadows.
- Wrap AI plate + foreground overlays in ONE unified camera transform (never drift plate independently from graphics).
- Add subtle color-grading match via FFmpeg (`eq`, `colorbalance`) or OKLab hue switch.
