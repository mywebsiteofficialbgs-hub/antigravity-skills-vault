---
name: kinetic-typography-and-posters
description: >-
  Designs and renders animated editorial posters, original newspaper front
  pages (masthead, multi-column body, halftone photo, perspective bow, rack
  focus, highlighter marker swipe), orbital arc typography, pixel-block
  sharpen-in titles, 3-tier hierarchy, 4-color + black breathing poster
  systems, and bookended minimalist finales. Use independently or via
  professional-creative-video-production for /animated-poster and
  /cinematic-hook.
---

# KINETIC-TYPOGRAPHY-AND-POSTERS

Typography is a **physical actor**, not subtitles pasted on top of video.

## Core Design Rules

1. **Four-Color Poster Discipline:** `paper` (light ground) + `ink` (deep dark) + `accent` (ONE loud color) + `deep` (darker shade). Alternate bright/accent posters with **black breathing posters** (~4 of 9) to rest the eye. Keep B&W photography neutral — let the loud accent live only in flat geometric shapes (sun circle, dot, box, thin ring).
2. **Staggered `0.5 s` Entrance Choreography:** Nothing pops on screen!
   - Figure rises from below (`ease_out_expo`)
   - Accent "sun" circle scales up
   - Hairline vector rules & callout brackets draw themselves
   - Micro corner labels slide in from edges
   - Words sharpen out of soft blur (`0.05 s` BEFORE spoken word)
   - After settling, keep subtle slow drift alive so frame breathes.
3. **Zero Hard Cuts Between Posters:** Rotate at least 3 handovers:
   - *Next word arrives first* (incoming hero word sweeps over outgoing poster)
   - *Page lifts* (outgoing poster slides up exposing dark poster beneath)
   - *Sun stays* (accent circle locks in place while foreground imagery changes)
4. **Layout Variety & Timing:** Shortest poster `0.8 s`, longest `2.5 s`. Adjacent posters **never** share a layout. Words stay readable `≥0.3 s`. **Never stack text over text.**
5. **Original Editorial Front Pages:** Use an original masthead name (never copy real newspapers). Apply subtle bow/perspective tilt, soft lamp shading, rack focus (blur → sharp), and highlighter marker swipe synced to spoken keyword.
6. **Three-Tier Hook Hierarchy:** Small quiet thin line → boxed mid-line → oversized hero word (`~3:1` scale contrast) swinging/sharpening in.
7. **Devanagari Integrity:** For Hindi script text, render via FFmpeg HarfBuzz/libass or verified shaping font (`NirmalaB.ttf` / `mangalb.ttf` checked visually) — never ship broken conjuncts or matras.

## Reusable Library

- [`scripts/poster_engine.py`](./scripts/poster_engine.py) — Functions for staggered editorial posters, orbital arc glyph placement, original newspaper front-page builder + highlighter swipe + rack focus, corner brackets + glint sweep finale.
- [`references/editorial-typography-rules.md`](./references/editorial-typography-rules.md) — Verified Windows font pairings, 9:16 safe zones, contrast targets.
