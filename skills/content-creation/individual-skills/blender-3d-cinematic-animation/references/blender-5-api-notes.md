# Blender 5.3.0 Headless API Notes (Verified Locally)

- Binary: `C:\Program Files\Blender Foundation\Blender 5.3\blender.exe`
- Headless command pattern:
  `blender.exe --background --python my_scene.py -- --out-dir S:\VIDEO_STUDIO_PROJECTS\my_proj\renders\3d`
- Render engine identifier in Blender 5.3: **`'BLENDER_EEVEE'`** (do NOT use deprecated `'BLENDER_EEVEE_NEXT'`).
- Transparent RGBA output:
  - `scene.render.film_transparent = True`
  - `scene.render.image_settings.file_format = 'PNG'`
  - `scene.render.image_settings.color_mode = 'RGBA'`
- Color management:
  - `scene.view_settings.view_transform = 'AgX'` (fallback `'Standard'` if unavailable)
  - `scene.view_settings.look = 'AgX - Medium High Contrast'` (check `try/except`)
- Principled BSDF safe socket helper:
  - Use `bsdf.inputs.get("Specular IOR Level")` (Blender 4+/5+) rather than legacy `"Specular"`.
  - Use `bsdf.inputs.get("Transmission Weight")` rather than legacy `"Transmission"`.
  - Use `bsdf.inputs.get("Coat Weight")` rather than legacy `"Clearcoat"`.
- Mesh smoothing: Avoid deprecated `mesh.use_auto_smooth` (removed in Blender 4.1+); use `bpy.ops.object.shade_smooth()` + bevel modifier with `segments=3`.
- Performance on `i3-7020U` + `Intel HD 620` + `3.87 GB RAM`:
  - Render at `540×960` for draft still checks, `720×1280` or `1080×1920` for final pass.
  - Keep `scene.eevee.taa_render_samples = 16` for crisp fast motion passes (`32` for hero stills).
  - Always direct output frames to `S:\`, never `C:\`.
