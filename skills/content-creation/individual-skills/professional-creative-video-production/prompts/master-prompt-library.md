# Master Reusable Video Studio Prompt Library

Generalized, original prompts derived from the five Etheron Studio PDF guides and adapted to our permanent studio rules. Replace `[bracketed]` variables per project.

---

## 1. Physical Visual Metaphor Finder
```text
I am making a short vertical video about [TOPIC].
Core point: [ONE-SENTENCE ARGUMENT].
Suggest 10 real physical objects that visually embody this exact point.
Rules for every object:
- Immediately recognizable as a small silhouette on a phone screen.
- Visually compelling when rotating or disassembling in 3D.
- Avoid the first obvious cliché everyone uses.
For each object, give one sentence explaining why it fits.
End by naming your strongest choice and one object you would reject (and why).
```

## 2. "Not This. That." Micro-Documentary Script (30–40 Words)
```text
Write a 30–40 word voiceover for [TOPIC].
Obvious assumption to reject: [MYTH / COMMON ASSUMPTION].
True mechanism: [REAL ANSWER].
Physical anchor object: [OBJECT].
Structure (3 sentences):
1. "... didn't need ..." (take away the obvious answer)
2. Very short punchy statement ending on the physical object.
3. Show how the object works and expand outward: "not only [SMALL], but the entire [LARGE]".
Rules: Zero invented facts. Plain spoken words. Natural Hindi/Hinglish if requested.
Return 3 options and mark the 2 hero words that deserve large editorial typography.
```

## 3. Four-Line Micro-Hook Script (10 Seconds)
```text
Write a 10-second vertical script in 4 short lines for [TOPIC]:
Line 1 (Hook, <= 3 words, < 1 s): stops the scroll immediately.
Line 2 (Claim): one crisp statement of stakes or capability.
Line 3 (Proof): 3 concrete elements + short closer.
Line 4 (Ask/Close): unresolved question (documentary) or natural CTA (creator reel).
Every line MUST begin with a different word. No greetings, no clickbait, no filler.
```

## 4. Animated Poster Script (4 Sentences, 9 Visual Beats)
```text
Write a 35–45 word poster-video voiceover about [TOPIC] (no on-camera host).
Sentence 1: Dismantle the common belief.
Sentence 2: State what actually matters.
Sentence 3: Contrast two vivid places/contexts ("whether ... or ...").
Sentence 4: Hand the insight to the viewer.
Split the script into 9 short phrases where EACH phrase maps to a single concrete image.
```

## 5. Character-Locked Photoreal Still Prompt
```text
Photorealistic vertical 9:16 frame in [LOCATION/LIGHTING].
Subject (repeat verbatim across every shot — NEVER write "same person"):
[AGE, BUILD, HAIR CUT & COLOR, EXACT WARDROBE FABRIC & COLOR, DISTINCTIVE DETAILS].
Pose: [EXACT POSE]. Camera locked straight on / three-quarter, mouth closed, calm gaze.
No text, no logos, no watermarks.
```

## 6. Flat `#00FF00` Green-Screen Prop / Cutout Prompt
```text
[STYLE: e.g. High-detail B&W editorial collage OR photoreal studio shot].
Subject: [SUBJECT OR SURREAL CONCEPTUAL OBJECT-HEAD].
Vertical 9:16. Background is a perfectly flat, evenly lit pure green (#00FF00) with zero shadow, zero spill, and zero floor line.
Nothing else in frame, no text, no logos.
```

## 7. Device Green-Screen Still Prompt (Laptop / Phone Insert)
```text
Photorealistic vertical 9:16 shot of [PERSON DESCRIPTION VERBATIM] holding/using a [LAPTOP/PHONE].
The device screen is completely flat, unlit pure chroma green (#00FF00) with crisp straight edges and no glare or reflections.
Hands/fingers rest naturally slightly outside or overlapping the bezel cleanly. No text on screen.
```

## 8. Controlled AI Video Motion Prompt (Image-to-Video / Veo / Kling)
```text
Use the provided image as the exact start frame. Vertical 9:16, 8 seconds.
Camera: static locked tripod (zero handheld shake).
Subject motion: keep pose anchored; subtle natural breathing and slow small open-palm gesture only; NO finger counting.
If non-speaking narration: mouth stays completely closed throughout.
Audio: quiet room tone only, zero background music.
Action timing: [SPECIFY ACTION PEAK CLEARLY so it can be speed-ramped onto the beat].
```

## 9. Blender 5.3 Procedural 3D Object + Exploded View Prompt
```text
Build [OBJECT] procedurally in Blender 5.3 Python (`bpy`), headless mode, `BLENDER_EEVEE` engine.
Separate every physical sub-part: [PART LIST]. Keep realistic bevels and PBR materials.
Lighting: soft studio key from [DIRECTION matching photo], gentle fill, rim highlight.
Transparent background (`film_transparent = True`), 1080x1920 vertical framing.
First render 4 verification stills: front, 3/4 turned, side, exploded.
Verify ZERO mesh clipping/interpenetration during motion.
Export per-frame 2D projected pixel coordinates (`world_to_camera_view`) for each part to `labels_2d.json`.
```

## 10. Timestamped Surgical Revision Prompt
```text
[MM:SS] — What is wrong: [CONCISE DEFECT, e.g., "light beam looks like opaque yellow foil"].
What it should be: [EXACT VISUAL/AUDIO FIX, e.g., "brighten underlying image so waves stay visible, feather edges with distance"].
Change nothing else. Render the same frame before and after side-by-side to verify.
```
