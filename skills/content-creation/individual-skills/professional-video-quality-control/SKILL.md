---
name: professional-video-quality-control
description: >-
  Mandatory post-render automated and visual quality-control gate for every
  finished video. Extracts representative frames, start/end strips, and
  transition strips; computes a per-frame motion-delta spike graph to catch
  unplanned flashes/jumps/glitches; checks black/freeze frames, resolution,
  FPS, codec, audio/video sync, EBU R128 integrated loudness (-14 LUFS), true
  peak (<= -1.0 dBTP), clipping, and silences; and writes structured JSON +
  Markdown QC reports for iterative repair. Use independently or via
  professional-creative-video-production for /video-quality-check.
---

# PROFESSIONAL-VIDEO-QUALITY-CONTROL

**A video is NEVER finished immediately after rendering.** Run this gate, **open and visually inspect** the generated contact sheet, start/end strip, transition strips, and frame-delta graph, fix every defect, and re-run until clean.

## Automated Checks Performed by `scripts/video_qc.py`

1. **Container & stream spec check:** Width × height, FPS, pixel format (`yuv420p`), codec (`h264`), audio presence/sample rate (`48 kHz`), A/V duration drift (`≤0.12 s`).
2. **Frame-by-frame motion delta graph (`frame_delta_graph.png`):** Plots mean absolute frame-to-frame pixel delta. Flags sudden spikes outside declared planned glitch/cut timestamps!
3. **One-frame flash & black-frame detector:** Flags isolated single-frame brightness jumps or unintended dark frames.
4. **Contact sheet (`contact_sheet.jpg`):** Evenly sampled grid across full runtime with timestamp labels.
5. **Start/end strip (`start_end_strip.jpg`):** First 4 frames + last 4 frames (catches incomplete titles, leftover alpha, abrupt endings).
6. **Loudness & true peak (FFmpeg `ebur128`):** Checks integrated LUFS (target `-14.0 ± 1.5 LU`) and true peak (`≤ -0.8 dBTP` safe margin).
7. **Reports:** `qc_report.json` + `qc_report.md` with exact timestamps and PASS/WARN/FAIL status.

## Usage

```powershell
python "C:\Users\Harsh Singh\.gemini\config\skills\professional-video-quality-control\scripts\video_qc.py" `
  --video "S:\path\to\final.mp4" `
  --out-dir "S:\path\to\qc" `
  --planned-cuts "1.8,3.6,5.4"
```

## Mandatory Visual Inspection Checklist (Human/Agent Eye)
- [ ] Watch on mute mentally via contact sheet: is the story clear without audio?
- [ ] Start & end frames: clean opening, final word complete & uncropped?
- [ ] Text readability: sharp, zero typos, zero text-over-text, inside safe zone (`X: 72–1008`, `Y: 180–1600`)?
- [ ] Lighting & shadow consistency: same light direction everywhere; zero "yellow foil" light cones?
- [ ] 3D/AI artifacts: no clipped meshes, jittering corners, extra fingers, or unintended talking mouths?
- [ ] Rights & facts: `asset_credits.csv` and `research_sources.md` complete?

## Surgical Repair Protocol
Report and fix issues in this exact form:
`[MM:SS] — Defect observed — Exact fix applied — Re-rendered & verified.`
