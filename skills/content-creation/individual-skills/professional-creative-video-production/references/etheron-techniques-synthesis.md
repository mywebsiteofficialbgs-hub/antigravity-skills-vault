# Synthesis of Five Etheron Studio Reference Guides

Distilled production craft extracted from visual and textual analysis of all pages in the five reference PDFs. All techniques are generalized into original, reusable studio knowledge.

---

## Guide 1: Beat-Locked Modular Cycles (`six-animations-one-line-each.pdf`, 12 pp.)

1. **Grid Architecture:** Lock every scene change to a musical bar grid (e.g., 120 BPM = `2.0 s/bar`; 1 visual idea = 2 bars = `4.0 s`). Insert a 1-beat drum drop-out gap before the slam, then hit low-end + scale zoom on beat 1 of bar 2.
2. **Code-Drawn Simulated UI:** Render chat/editor/device interfaces directly in code rather than screen-recording so timing, crispness, and cursor states stay deterministic and frame-locked.
3. **Beat-Retimed AI Video:** Generate one clean start still + short AI clip, then apply a smooth non-linear retiming curve so the dramatic inflection hits the beat drop and slows into a cinematic tail.
4. **Land the Answer Early:** Never let a punchline or data readout finish `0.2 s` before cutting. Complete computed answers **~1.15 s** into the beat so viewers get **≥0.6 s** clean reading hold.
5. **Real-Data Visualizations Only:** Compute distances (haversine on lat/lon), totals, averages, and percent changes directly from source arrays inside the rendering script so sums always reconcile.
6. **Procedural Blender Exploded Views + 2D Sticky Labels:**
   - Build multi-part geometry via script; animate functional motion first, then explode part-by-part.
   - Verify mechanical clearance/depth (lesson: a `3.6`-unit key press clipped through the housing; halving travel fixed it and required re-rendering only the 13 affected frames).
   - Project each part's 3D world coordinate into camera pixel space per frame (`world_to_camera_view`), save JSON, and draw razor-sharp leader lines and text in the 2D compositor.
7. **Summary Grid & Persistent CTA:** Close compilations with a live animated 3×2 board; keep subtle CTA pill visible from frame 1 with periodic specular glint sweeps.
8. **Three-Group Audio Stem Mixing:** Mix **Hits**, **UI/Interface**, and **Animation Foley** on separate buses (lesson: mixed raw, detail foley sat 21 dB under the beat; lifting +9 dB restored tactile impact). Never restart the music between scenes.

---

## Guide 2: Multi-Look Pipeline & Green-Screen Compositing (`one-hook-five-headlines.pdf`, 16 pp.)

1. **Four-Line Micro-Script (10 s):** Hook (≤3 words, `<1 s`) → Claim → Proof (3 words + closer) → Ask/CTA. No two lines start the same way. Visuals lead narration (`0.05 s`–`0.14 s` early).
2. **Verbatim Character Lock:** Repeat the exact physical descriptor (age, hair cut, clothing fabric, lighting) in every image prompt — never write "the same person".
3. **Prompted Flat `#00FF00` Device Screens:** Ask image generators for pure flat `#00FF00` screens so custom code-drawn UI composites cleanly **underneath** real foreground fingers/hair.
4. **Occlusion-Proof 4-Edge Tracking:** Corner-blob trackers jump wildly (23 px error) when a shoulder or hand hides a corner. Fit straight lines to the 4 visible screen edges, intersect to reconstruct corners, and smooth trajectories over time with parametric curves.
5. **Duotone Silhouette + Orbital Arc Type:** Remap still luminance to a 2-stop ramp (deep dark → luminous rim) around a static silhouette. Rotate individual glyphs onto a circle arc; enter pixelated (30 px blocks → sharp in `0.16 s`) with micro RGB split. Adjust arc split left/right if subject's head is large in frame so text never touches the face.
6. **1–2 Frame Texture Punctuation:** Brief single-frame halftone or inverted negative flash immediately before a light-ray burst / glitch cut intensifies perceived energy.
7. **Code-Printed Editorial Front Page:** Original masthead (never copy real papers), 1-column fitted headline, 3-column body texture, halftone inset photo, perspective bow/ripple/lamp shading, rack-focus reveal (blur → sharp), and animated highlighter marker swipe synced to spoken words.
8. **STT-Verified Voice Takes & Token Caps:** Generate multiple takes per line, score against script via STT (catches mishearings like `"Comet"` vs `"Comment"`), cap generator token budget by line length, export word-level timestamp JSON.
9. **Dynamic BPM Fitting:** Choose BPM (e.g., `137.8 BPM`) so key cuts naturally land on eighth-note subdivisions without distorting voice pacing.
10. **Settings-Driven Look Files:** Abstract palette, font pairing, masthead, labels, voice, key, and BPM into a single JSON file so one codebase outputs radically distinct visual identities.
11. **Frame-Delta QA Plot:** Compute mean absolute pixel delta between consecutive frames across the whole render. Any spike outside planned flickers/glitches/pushes flags an unintentional jump or render glitch.

---

## Guide 3: Unified Camera, OKLab Recoloring & Voice Safety (`make-your-journey-impossible-to-forget.pdf`, 15 pp.)

1. **One Host, Locked Tripod Take:** Static camera, relaxed pose, subtle open-palm gestures only, no finger counting, closed mouth at rest, quiet room tone, no music.
2. **Stabilize First, One Camera Always:** Remove micro-drift from tripod takes before compositing. Bind host, floor, background panel, and foreground props under **one unified camera transform** so nothing slides independently.
3. **Parametric Curves, Not Raw Tables:** Fit smooth analytical easing/spline curves to zoom and X/Y drift. Raw per-frame coordinate tables read as micro-jitter.
4. **Layered Stage Depth:** Place graphic color panels behind the subject cut-out and typography/icons in front to establish immediate spatial depth.
5. **Mosaic Wash + Pixel-Trail Swooshes:** Open with tinted wash draining via pixel mosaic; build hero words from blocky pixels into soft glow; guide viewer attention to cards via luminous swooshes leaving short fading pixel trails.
6. **Three-Tier Typography Entrance:** Small lead-in rises letter-by-letter; mid-line types into a pill/box; hero word swings up on an arc with warm glow.
7. **12-Frame Glitch Cut (`0.2 s`):** Color flips, negative frame, desaturated grey frame paired with music mute/stutter bridges cleanly into a second visual world.
8. **Slot-Sized Code Cards:** Render graphic inserts (boarding pass, vlog card using host cut-out, multi-photo feed) at their exact destination pixel dimensions to avoid resampling or extra keyframes.
9. **Bookended Minimal Finale:** Cut cleanly to black on a bar line; small muted lead word + blur-to-sharp letter-by-letter hero word + specular glint/sparks + same corner brackets used in the opening scene.
10. **OKLab Perceptual Hue Switch:** Recolor an entire animation by remapping chromatic hues (e.g., blues/cyans/violets → ember/amber/cream) while **preserving OKLab lightness (`L`)** — glows, shadows, and contrast ratios remain mathematically intact while neutrals/skin tones stay untouched.
11. **Bounded Per-Word Retiming (`0.8×–1.25×`):** When fitting new narration into a lip-synced slot, stretch whole words uniformly inside `0.8×–1.25×` — never warp frame-by-frame.
12. **Voice-Priority SFX Architecture:** Place big impacts in **voice pauses**. Under speech, duck SFX `-10 dB` and music `-6 dB` (keeping gentle lows). Verify voice clears combined music+SFX by **≥10.6 dB** on every word.

---

## Guide 4: Visual Metaphors, Photo Split & Real Light (`open-a-photo-and-show-the-idea-inside-with-claude.pdf`, 19 pp.)

1. **One Thought, Three Acts (*Open it → Look closer → Step back*):** ~35 spoken words, only **~9 words on screen**. The pictures carry the argument so the video works fully on mute.
2. **Concrete Object Metaphor Selection:** Pick a real physical object that (a) reads cleanly as a small phone silhouette, (b) looks intriguing turning in 3D, and (c) isn't the obvious cliché (e.g., lighthouse → Fresnel glass lens; running → metronome; cooking → hourglass; studying → pillow).
3. **"Not this. That." Script Spine:** (1) Reject the obvious answer, (2) Name the real thing (ends on the object), (3) Explain the mechanism, (4) Scale it outward ("not only X, but the entire Y").
4. **Visual Leads Voice + Calm Tail:** Lock narration timestamps first. Introduce each visual `0.5–0.8 s` **before** its spoken anchor word. Stop narration ~`2–3 s` early so the final image breathes and settles.
5. **The Photo Split Technique:** Center subject with clean side margins, crop corners (octagon or circle), print onto paper grain with vignette. Sequence:
   - Thin outline traces border
   - Center crack flashes briefly
   - Both halves split apart fast-out, slow-settle
   - Pre-rendered transparent 3D object turns edge-to-front with matching directional drop shadow
   - Six hairline radial threads connect object back to photo corners (integrating object and paper)
6. **Printed Paper Typography:** Quiet thin lead line + bold hero word (~`3×` scale) anchored to the paper plane so it moves with the camera; fade each word in over `0.2 s` as spoken; zero collisions.
7. **Three Invisible Transitions:**
   - *Cut inside the blur* (push + defocus → next scene sharpens from identical blur)
   - *Go through a circle* (circular lens/aperture opens into next scene → closes onto target)
   - *Just step back* (zero cut; camera rises continuously until starting object sits inside vast world)
8. **Real Illumination Mask (Critical Fix):** Never paint an opaque yellow triangle ("yellow foil"). Brighten underlying image pixels additively/multiplicatively so texture (waves, paper grain, street) stays visible, feather beam edges with distance, and clip hero typography cleanly inside the light cone.
9. **Single Loud Hit & 13 dB Clearance (Critical Fix):** Raw impact SFX at only 5 dB below voice swallowed words. Pull booms/whooshes back so voice sits **≥13 dB** above effects on spoken peaks. Limit yourself to **one** loud hit per piece; never put a sound on every word.
10. **Exact Timestamped Revision Protocol:** Log fixes as `[MM:SS] — What looks/sounds wrong — What it should be — Before/after frame comparison`.

---

## Guide 5: Four-Color Poster System & Color-Matched 3D Room (`one-color-from-the-poster-to-the-room.pdf`, 15 pp.)

1. **Four-Color Discipline:** Paper (light ground), Ink (dark type/black), One Loud Hero Color, One Deep Shade. Alternate light/accent posters with **black breathing posters** (~4 of 9) to give eyes rhythmic rest. Keep photographic cutouts B&W — accent color lives **only** in flat graphic shapes (sun circle, box, dot, hairline ring).
2. **Surreal `#00FF00` Collage Cutouts:** Replace a subject's head with a literal visual metaphor (e.g., chess knight carving on a suit) on flat pure `#00FF00` with zero shadow or floor for effortless chroma extraction.
3. **Staggered `0.5 s` Entrance Choreography:** Nothing pops in! Subject rises from below, sun circle scales up, hairline vectors draw themselves, labels slide from edges, words sharpen out of blur (`0.05 s` before spoken). Once settled, keep subtle continuous drift alive.
4. **Three Zero-Hard-Cut Poster Handovers:**
   - *Next word arrives first* (Poster 2's hero word sweeps across Poster 1 before its image enters)
   - *The page lifts* (whole poster slides vertically up, exposing dark page beneath)
   - *The sun stays* (geometric accent circle stays locked in frame while imagery swaps underneath)
5. **Layout Rhythm Rules:** Shortest poster `0.8 s`, longest `2.5 s`. Neighboring posters MUST use different layouts. Words stay readable `≥0.3 s`; never stack text over text.
6. **Pure Diegetic Foley (Music-Free Option):** 20–30 material-matched foley events (wood piece down, stone thud, clock tick-tock, tiny servo motor). Never repeat the same SFX clip twice consecutively; zero sounds without visible cause.
7. **Color-Matched 3D Presentation Room & Modular Prop-Swap:** Place finished 2D reel inside a monitor in a minimalist Blender 3D room matching the poster's exact palette (curtains, desk, rim light, 1 thematic prop). To swap a prop, modify only that object, re-render only the room pass, composite the untouched reel back in, and diff old vs new frames to confirm only the prop changed.
