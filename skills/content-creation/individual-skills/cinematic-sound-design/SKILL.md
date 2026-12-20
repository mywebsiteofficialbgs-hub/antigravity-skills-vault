---
name: cinematic-sound-design
description: >-
  Designs and mixes broadcast-grade audio for videos using 3-bus stem
  separation (Hits, UI/Interface, Foley), continuous unbroken music beds/beats,
  dynamic BPM grid fitting, drum drop-outs before slams, sparse voice-safe SFX
  placement (>=10-13 dB voice clearance), speech-triggered ducking, Hinglish
  normalization via existing VoxCPM2 presets (NO Piper TTS, NO personal voice
  on LOKKHOJ), and two-pass FFmpeg loudnorm mastering to -14 LUFS / -1.0 dBTP.
  Use independently or via professional-creative-video-production.
---

# CINEMATIC-SOUND-DESIGN

Sound is half the perceived video quality. Every meaningful visible action earns a **fitting, quiet, accurately timed** sound — never random loud booms covering narration.

## Core Rules

1. **Three Separate SFX Buses:** Mix **Hits**, **UI/Interface**, and **Animation Foley** separately before summing with Voice and Music. (Unbalanced raw SFX sit ~20 dB too quiet or drown narration.)
2. **One Continuous Song / Bed:** Never restart background music between scenes. Filter the intro, drop drums for 1 beat before major slams, build a riser into the finale, and finish on a clean stop chord or gentle fade.
3. **Voice Always Wins (`≥10–13 dB` Clearance):**
   - Put big hits inside **voice pauses**, never directly under key spoken nouns.
   - Under speech, duck music `-6` to `-10.5 dB` (preserving gentle low-end warmth) and duck SFX `-10 dB`.
   - Measure voice-to-bed SNR during speech before finalizing.
4. **Material-Matched Foley & Anti-Repetition:**
   - Match SFX texture to the visual material (stone thud, wood piece down, clock tick, metal sweep, paper flutter, mechanical key click, soft pop, sparkle chime).
   - Never play the exact same SFX twice in a row.
   - Zero SFX without a visible cause (never spam a whoosh on every word!).
   - **One loud hit per short reel** — every other sound stays clearly subordinate.
5. **Loudness Standard:** Master to **`-14.0 LUFS` integrated**, **`≤ -1.0 dBTP` true peak**, `48 kHz` stereo via FFmpeg two-pass `loudnorm`.
6. **Voice Rule:** **NO Piper TTS.** On LOKKHOJ projects, use the preserved **VoxCPM2** preset (`voice_03_voxcpm2_deep_baritone`) — never the user's personal voice (see [`references/audio-mixing-and-voxcpm2.md`](./references/audio-mixing-and-voxcpm2.md)).

## Reusable Pure-NumPy + FFmpeg Sound Engine

- [`scripts/sound_engine.py`](./scripts/sound_engine.py):
  - Synthesizes original, 100% royalty-free studio sounds at `48 kHz`: `sub_808`, `kick`, `snare`, `hat`, `riser`, `stop_chord`, `wood_tap`, `stone_thud`, `paper_flutter`, `tick`, `tock`, `key_click`, `pop`, `whoosh`, `metal_sweep`, `shimmer`, `glitch_stutter`, `ambient_drone`.
  - Builds continuous BPM-locked beat tracks (with configurable drum dropout gaps!) OR atmospheric documentary drones.
  - Mixes 5 stems (`voice`, `music`, `hits`, `ui`, `foley`), applies speech-envelope ducking, reports estimated voice clearance, and runs FFmpeg two-pass `loudnorm` to `-14.0 LUFS` / `-1.0 dBTP`.
- Reference: [`references/audio-mixing-and-voxcpm2.md`](./references/audio-mixing-and-voxcpm2.md).
