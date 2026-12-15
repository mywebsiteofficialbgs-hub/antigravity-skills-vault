---
name: political-explainer-video
description: Autonomous local Indian political explainer video creation studio. Generates broadcast-quality 9:16 vertical political documentaries in Hindi with authentic politician photographs, Wikimedia licensing metadata, Piper TTS narration, and FFmpeg animations.
---

# Political Explainer Video Studio (Antigravity Agent Skill)

An autonomous, locally powered, open-source AI video creation studio for Indian political explainer documentaries. Designed to operate completely offline without paid third-party APIs, generating finished 1080x1920 vertical documentary videos from natural language prompts, scripts, or data.

---

## 1. Operating Instructions & Invocation

Whenever the user asks to create an Indian political explainer video, documentary, or analysis (e.g., using `/political-explainer-video`), activate this skill.

### CLI & Python Pipeline Entry Point
```bash
# Navigate to the studio directory
cd "C:\Users\Harsh Singh\.gemini\antigravity\scratch\Political-Explainer-Studio"

# Activate local virtual environment
.\venv\Scripts\activate

# Execute production pipeline
python scripts\pipeline.py
```

### Python Invocation API
```python
from scripts.pipeline import PoliticalVideoPipeline

pipeline = PoliticalVideoPipeline()
result = pipeline.run(
    topic="Bihar Textile Industry Policy",
    video_type="DOCUMENTARY",  # DOCUMENTARY, NEWS EXPLAINER, HISTORICAL, ELECTION ANALYSIS
    provided_script=None,      # Optional user-supplied script
    provided_data=None,        # Optional statistics or facts
    language="HINDI",          # HINDI, ENGLISH, HINGLISH
    target_duration_sec=60,    # Target duration in seconds
    resolution=(1080, 1920),   # 9:16 vertical video
    fps=30
)
print("Finished video:", result["final_mp4"])
```

---

## 2. Hardware-Aware Model Selection

The studio automatically inspects local system resources and selects resource-safe models:

| Resource Profile | Local LLM Brain | Hindi Speech Synthesis | Video Engine | Diffusion B-Roll |
|---|---|---|---|---|
| **Low RAM (4 GB - 8 GB)** *(Current System)* | `qwen2.5:1.5b` (Q4_K_M, ~980 MB) | Piper TTS (`hi_IN-pratham-medium.onnx` via CPU) | Procedural MoviePy + FFmpeg + Pillow | **Skipped** (Zero VRAM / Intel HD 620) |
| **Mid RAM (16 GB - 24 GB)** | `qwen2.5:7b` / `qwen3.5:9b` | Piper TTS / IndicF5 | Procedural MoviePy + FFmpeg | Optional lightweight ComfyUI |
| **High End (32 GB+ & RTX GPU)** | `qwen2.5:14b` / `qwen2.5:32b` | AI4Bharat IndicF5 / Piper | Procedural + 3D motion | ComfyUI Wan 2.2 TI2V-5B |

---

## 3. Strict Political Research & Verification Rules

1. **Zero Invented Information**: Never fabricate statistics, statements, dates, election results, or policy announcements.
2. **Prioritize Authoritative Sources**:
   - Election Commission of India (`eci.gov.in`)
   - Parliament of India / Lok Sabha / Rajya Sabha (`sansad.in`, `loksabha.nic.in`)
   - Constitution of India (Statutory Articles e.g., Art. 324, Art. 79)
   - Press Information Bureau (`pib.gov.in`)
   - Association for Democratic Reforms (ADR) / MyNeta (`myneta.info`)
3. **Disagreement Handling**: If two credible sources disagree, explicitly state the disagreement in the narration.
4. **Research Ledger**: Always generate `research_sources.md` with claims, URLs, dates, and verification status.

---

## 4. Authentic Politician Photograph Collection

Implemented in `scripts/image_collector.py`:

- **Primary Source**: Wikimedia Commons MediaWiki API (`commons.wikimedia.org/w/api.php`) and Wikipedia PageImages.
- **Strict Ethical Rules**:
  - NEVER use AI-generated politician faces.
  - NEVER invent or synthesize a politician's portrait.
  - NEVER use misleading or out-of-context imagery.
  - Automatically fetch high-resolution raster previews for SVGs.
  - If no authentic photograph exists, generate an archival documentary placeholder card.
- **Licensing & Attribution**:
  - Automatically log every image to `asset_credits.csv` with politician name, category, image URL, source page, photographer, license name, license URL, retrieval date, and required attribution.

---

## 5. Hindi Speech Synthesis (Piper TTS)

Implemented in `scripts/narrator.py`:

- **Voice Model**: `hi_IN-pratham-medium.onnx` (MIT / Open Data Commons licensed).
- **Execution**: Fast ONNX CPU runtime (<100ms per sentence).
- **Pacing**: Length scale set to 1.05 for natural documentary cadence.
- **Offline**: Zero network calls required during speech synthesis.
- **Scene-Wise Splitting**: Generates individual WAV files per scene to ensure microsecond audio-visual synchronization.

---

## 6. Documentary Visual Language (9:16 Vertical Layout)

Implemented in `scripts/scene_engine.py`:

- **Canvas**: 1080 x 1920 @ 30 FPS.
- **Color Palette**:
  - Background: Midnight Navy Blue gradient (`#0A1128` to `#121E44`) with subtle starfield and fine archive gridlines.
  - Hero Card: Cream / off-white paper (`#F4EBD9`) with gold borders (`#D4AF37`) and deep shadow.
  - Highlights: Crimson red (`#D90429`) and Warm Gold (`#FFB703`).
- **Devanagari Typography**:
  - Rendered through FFmpeg's integrated **HarfBuzz** and **FriBidi** text shaping engine.
  - 100% accurate Hindi conjuncts, half-consonants, and matras without glyph breakage.
- **Camera Drift**:
  - Subtle Ken Burns smooth zoom-in (`zoom+0.00035`) across each scene.
- **Audio Mix**:
  - Master voice narration dynamically mixed with royalty-free ambient documentary synthesizer bed (`assets/audio/documentary_ambience.wav`).
- **Media Article / Newspaper Clipping Presentation (MANDATORY)**:
  - Whenever a media article, news report, or newspaper clipping is presented in a LOKKHOJ video, follow the exact layout, subject-matched background, warm cream panel, progressive animation, integrity, and English on-screen text / Piper Pratham narration rules in [`media-article-presentation-rule.md`](file:///C:/Users/Harsh%20Singh/.gemini/config/skills/lokkhoj-intelligence/references/media-article-presentation-rule.md).

---

## 7. Standard Output Structure

Every generated video produces a self-contained project directory:
```
outputs/<project_slug>/
├── final.mp4             # Master 1080x1920 30FPS H.264 video with AAC audio
├── thumbnail.png         # High-impact documentary thumbnail
├── narration.wav         # Full voice narration audio
├── subtitles.srt         # Synchronized Devanagari subtitles
├── script.md             # Complete scene-by-scene script
├── scene_plan.json       # Structured machine-readable scene plan
├── research_sources.md   # Fact-checking verification ledger
├── asset_credits.csv     # Full image licenses and photographer attributions
└── project_report.md     # Technical quality control report
```
