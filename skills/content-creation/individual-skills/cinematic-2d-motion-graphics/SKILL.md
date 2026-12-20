---
name: cinematic-2d-motion-graphics
description: >-
  Creates high-precision procedural 2D motion graphics, animated diagrams,
  data visualizations (verified-sum bar charts, counters, icon grids,
  Fibonacci dot globes with great-circle arcs), physics explainers,
  code-drawn UI simulations, occlusion-proof 4-edge green-screen tracking,
  and seamless motivated transitions (blur-cut, circle aperture, step-back,
  page lift, persistent anchor shape). Use independently or via
  professional-creative-video-production for /motion-graphics tasks.
---

# CINEMATIC-2D-MOTION-GRAPHICS

Build razor-sharp, deterministic, frame-accurate 2D motion graphics in Python (`Pillow` + `numpy` + `cv2` + `shapely`) or HTML/CSS/SVG via Playwright/Remotion (`--concurrency=2` on 4 GB RAM).

## Core Craft Principles

1. **Unified smooth camera curves:** Move background, mid-ground, subject, and overlaid typography together using smooth analytic easing (`ease_out_cubic`, `ease_out_expo`, `smoothstep`) — never raw per-frame coordinate tables that read as jitter.
2. **Land the answer early:** Complete computed readouts/charts ~`1.15 s` into the scene so viewers get `≥0.6 s` clean hold before the next transition.
3. **Real numbers only:** Compute totals, averages, percentage deltas, and haversine distances directly from source arrays inside the script so every number reconciles.
4. **Code-drawn UI over screen recordings:** Render simulated phones, chats, timelines, or editorial apps frame-by-frame so every click, typing keystroke, and panel reveal runs on the exact master clock.
5. **Occlusion-proof green-screen screen replacement:** When a hand or shoulder crosses a corner of a `#00FF00` screen, raw corner detectors jump. Extract the green matte, fit straight lines to the 4 outer edges (`fit_quad_from_edges`), intersect for corners, temporally smooth, and perspective-warp UI **underneath** real foreground fingers/hair.
6. **Real light, never flat foil:** Light beams and spotlights must brighten the underlying texture (preserving grain, waves, details) and feather softly with distance — never slap opaque yellow triangles on top.
7. **Continuous micro-drift:** Once elements settle, keep subtle camera breathing (`~1–3%` slow zoom or gentle drift) so the frame feels alive, never frozen.

## Reusable Library

- [`scripts/motion_primitives.py`](./scripts/motion_primitives.py):
  - `make_paper_texture(w, h, base_rgb, grain, vignette)` — tactile editorial paper canvas
  - `apply_halftone(img_rgb, cell)` — crisp monochrome/duotone print halftone
  - `apply_rgb_split(img_rgb, offset_px)` — subtle chromatic split on impact frames
  - `apply_pixel_mosaic(img_rgb, block_px)` — mosaic wash drain / sharpen-in effect
  - `apply_real_light_beam(base_rgb, origin, target, half_angle_rad, intensity, feather)` — additive texture-preserving light cone + polygon mask for clipping words inside the beam
  - `draw_verified_bar_chart(...)` — auto-computes sum, mean, best bar, and % delta from real data
  - `draw_dot_globe(...)` — Fibonacci sphere with simplified continent point mask & great-circle flight arc
  - `detect_green_screen_quad(frame_bgr)` — occlusion-resistant 4-edge planar quad detector
  - `warp_ui_onto_green_screen(frame_bgr, ui_rgb, quad)` — perspective composite keeping foreground occluders intact
- Reference: [`references/transitions-and-easing.md`](./references/transitions-and-easing.md)

## Verification

- Inspect key beats: entrance frame, answer-hold frame (`≥0.6 s` readable), mid-transition frame.
- Run `professional-video-quality-control/scripts/video_qc.py` after rendering.
