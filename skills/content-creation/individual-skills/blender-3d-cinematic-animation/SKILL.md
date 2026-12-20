---
name: blender-3d-cinematic-animation
description: >-
  Builds realistic procedural 3D object animations, exploded-view disassemblies,
  rotational reveals, color-matched 3D presentation rooms, and modular prop swaps
  in headless Blender 5.3.0 (`BLENDER_EEVEE`). Exports per-frame 2D projected
  label anchors (`world_to_camera_view`) to JSON so razor-sharp leader lines
  and labels stick to moving 3D parts in the 2D compositor. Use independently
  or via professional-creative-video-production for /3d-animation.
---

# BLENDER-3D-CINEMATIC-ANIMATION

Use Blender **only** when depth, turning, disassembly, spatial lighting, or tactile realism explains the idea better than 2D.

## Verified Local Environment

- **Executable:** `C:\Program Files\Blender Foundation\Blender 5.3\blender.exe`
- **Engine:** **`BLENDER_EEVEE`** (NOT `BLENDER_EEVEE_NEXT` — Blender 5.3 unified identifier).
- **Hardware tuning (Intel HD 620 / 3.87 GB RAM):** Use `BLENDER_EEVEE`, `taa_render_samples = 16`–`32`, moderate geometry, clean bevels, render PNG RGBA sequences directly to `S:\` drive!

## Studio 3D Workflows

1. **Exploded-View Disassembly:**
   - Build every mechanical/architectural component as its own named mesh object with clean bevels and PBR materials (frosted acrylic, brushed brass, matte polymer, anodized aluminum, optical glass).
   - Animate functional action first (e.g., click, latch, rotate) — **always verify zero mesh clipping** with 4 diagnostic stills (front, 3/4, side, exploded) before committing to the full frame range!
   - If a collision is found, fix the travel offset and re-render only the affected frames.
2. **2D-Projected Sticky Leader Labels (`labels_2d.json`):**
   - Never rely on blurry 3D text inside renders. Project each part's anchor vertex through the active camera using `bpy_extras.object_utils.world_to_camera_view` for every frame and save `(x_px, y_px)` JSON.
   - Draw crisp anti-aliased leader lines + typography in Python/FFmpeg compositing over the transparent RGBA frames.
3. **Color-Matched 3D Showcase Room & Prop Swap:**
   - Build a minimal dark studio room (desk, ribbed curtain/wall, emission screen plane playing the finished vertical MP4, rim lights) derived from the reel's exact `look.json` palette.
   - To swap a desk prop after delivery: replace only that object inside `room.py`, re-render only the room pass, composite the untouched reel back onto the screen, and diff frames to verify **only** the prop changed.

## Reusable Script & Notes

- [`scripts/blender_exploded_helper.py`](./scripts/blender_exploded_helper.py) — Drop-in Blender 5.3 helper (clear scene, configure EEVEE transparent RGBA, 3-point soft studio lights, PBR material factory, 3D→2D camera projection JSON exporter).
- [`references/blender-5-api-notes.md`](./references/blender-5-api-notes.md) — Verified Blender 5.3 API conventions & Intel HD 620 performance tips.
