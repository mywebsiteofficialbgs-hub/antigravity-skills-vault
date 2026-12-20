---
name: ai-cinematic-video
description: >-
  Guides AI image-to-video and video-to-video workflows (Veo, Google Flow,
  Nano Banana, Kling, Runway, Luma), character-locked prompting, prompted
  flat #00FF00 green-screen device/cutout workflows, micro-drift stabilization,
  beat-locked non-linear clip speed-ramping, and hybrid AI + manual 2D/3D
  compositing with strict artifact QA. Use independently or via
  professional-creative-video-production for /ai-cinematic-scene.
---

# AI-CINEMATIC-VIDEO

Treat AI-generated footage as **raw cinema plates**, never finished videos. Always direct framing, lighting, stability, continuity, compositing, and sound manually.

## Non-Negotiable Rules

1. **Never generate real politicians or living public figures** via AI imagery for documentaries/news — use verified Wikimedia/archival photos only.
2. **Repeat exact character descriptions verbatim** in every prompt (age, build, hair cut/color, fabric, wardrobe). Never write "the same woman/man".
3. **One start frame per project/shot** so the generator never mixes assets.
4. **Closed mouth when VO-only:** If narration is recorded separately, explicitly prompt `mouth stays completely closed`.
5. **No music in AI video audio:** Prompt `quiet room tone, no music` so you own sound design and mixing cleanly.
6. **Prompt flat `#00FF00` screens & cutouts:** Generate device screens and surreal collage cutouts against pure flat `#00FF00` for clean keying underneath real hands/hair.
7. **Always inspect hands, fingers, eyes, teeth, and warping** frame-by-frame before approving a clip.

## Workflow Steps

1. Write locked character & lighting bible (see [`references/prompt-architecture-and-retiming.md`](./references/prompt-architecture-and-retiming.md)).
2. Generate high-res 9:16 start stills matching project `look.json` light direction.
3. Generate short controlled clips (tripod-locked or single purposeful camera move).
4. Stabilize micro-drift on static takes (`vidstab` / OpenCV affine lock) BEFORE placing behind/inside graphics.
5. Speed-ramp non-linearly onto beat drops using [`scripts/retime_clip.py`](./scripts/retime_clip.py).
6. Composite custom 2D typography, `#00FF00` screen UI, or 3D Blender passes using one unified camera curve.
7. Run `professional-video-quality-control/scripts/video_qc.py` + manual inspection of hands, lips, and edges.
