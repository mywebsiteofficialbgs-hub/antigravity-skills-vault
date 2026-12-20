# Voice, LOKKHOJ & Hinglish Pronunciation Rules

Permanent constraints governing narration, language, ethics, and audio identity across all productions.

---

## 1. Hard Prohibitions

1. **NO Piper TTS.** Never invoke `hi_IN-pratham-medium.onnx` or `pratham_runner.py` for projects created under `professional-creative-video-production`.
2. **NO personal voice on LOKKHOJ projects.** Do not use `harsh_author` / personal voice cloning references on LOKKHOJ political/documentary videos.
3. **Zero AI-generated real politician faces.** Always source authentic, properly licensed Wikimedia/archival photographs and record credits in `asset_credits.csv`.
4. **Zero fabricated facts/quotes.** Every claim, date, statute, and statistic must appear in `research_sources.md` with its source URL/record.

---

## 2. Established LOKKHOJ VoxCPM2 Workflow (PRESERVED PRESET)

Use the existing, verified VoxCPM2 profile directly — do NOT modify or overwrite it:

- **Profile file:** `C:\Users\Harsh Singh\.gemini\antigravity\scratch\LOKKHOJ-CREATIVE-STUDIO\profiles\voice_03_voxcpm2_deep_baritone.json`
- **Voice ID:** `voice_03_voxcpm2_deep_baritone` (Cloud HF Space `openbmb/VoxCPM-Demo`)
- **Worker script:** `C:\Users\Harsh Singh\.gemini\antigravity\scratch\Political-Explainer-Studio\scripts\voxcpm2_worker.py`
- **Python venv:** `S:\LOKKHOJ_AUDIO_STORE\venvs\env_voxcpm\Scripts\python.exe`
- **Existing control instruction (baritone documentary preset):**
  > `"A mature, deep, serious 40-year-old North Indian male documentary narrator with a natural baritone voice, clear Hindi and Hinglish diction, measured investigative cadence, no theatrical movie-trailer exaggeration."`
- **Mastering target:** `48 kHz`, `24-bit` WAV stem (`-15.5 LUFS` narration stem → `-14.0 LUFS` final mix, true peak `≤ -1.0 dBTP` to `-1.5 dBTP`, `0.0` pitch shift semitones).

### Safe Invocation Pattern
1. Normalize Hinglish terms first using `LOKKHOJ_AUDIO_ENGINE\pronunciation_dictionary\lokkhoj_dict.json`.
2. Generate sentence/scene takes with a word-proportional length budget so no runaway loop occurs.
3. Verify each take by ear / STT against the script — reject any take where a word is swallowed, slurred, or misheard (e.g., `"Comet"` vs `"Comment"`).
4. Record exact word start/end timestamps into `words.json` **before** animating visuals.
5. Never cut inside a sentence; trim only pauses longer than `0.4 s` at commas/full stops; never speed-shift voice unnaturally.
6. Keep bracketed cues (`[PAUSE: 0.7 SEC]`, `[CONTROLLED TENSION]`) for timing only — strip before TTS synthesis.

---

## 3. Hinglish Pronunciation Checklist

- Spell English institutional nouns cleanly as spoken (e.g., `Supreme Court`, `Constitution`, `Article 371C`, `Zero FIR`, `Delimitation`).
- Keep Devanagari/Romanized Hinglish consistent with the `lokkhoj_dict.json` mapping.
- Add natural phonetic spacing for acronyms (`E-C-I`, `A-D-R`, `P-I-B`) when TTS tries to pronounce them as words.
- For Indian personal names and constituencies, verify exact syllable stress in a short test clip before rendering full scenes.
- Keep on-screen text crisp and properly shaped (English headlines or FFmpeg HarfBuzz-shaped Devanagari — never broken matras!).
