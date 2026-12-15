---
name: youtube-viral-clipper
description: >
  Autonomous YouTube Shorts clipping and viral editing system powered by local AI and Clipsmith.
  Takes a YouTube video URL, transcribes speech, identifies the most engaging viral moments using a local LLM,
  reframes the video into 9:16 vertical Shorts following the active speaker, generates animated word-by-word
  highlighted captions, and exports upload-ready MP4 clips with titles, hooks, descriptions, and hashtags.
argument-hint: "<YOUTUBE_URL> [--count N] [--style STYLE] [--min-len SEC] [--max-len SEC]"
license: MIT
---

# YouTube Viral Clipper (Clipsmith AI)

An autonomous, 100% free and local short-form video production skill. Transforms long-form YouTube videos into high-retention, upload-ready YouTube Shorts, Instagram Reels, and TikTok clips without any cloud subscriptions or paid API keys.

---

## Capabilities & Automated Pipeline

When the user asks to clip a video (e.g. `Clip this video: <YOUTUBE_URL>`):

1. **URL Validation**: Validates the provided YouTube link (`https://www.youtube.com/watch?v=...` or `https://youtu.be/...`).
2. **Local AI Engine**: Runs local Ollama (`qwen2.5:1.5b` or specified model) and Whisper transcription.
3. **Engagement & Viral Scoring**: Evaluates the full transcript to find complete, standalone moments with strong opening hooks, high retention potential, and payoff endings (scored 0–100).
4. **Speaker Reframing (9:16)**: Dynamically crops the 16:9 source to vertical 1080×1920, centering and smoothly tracking the speaker's face using OpenCV face detection.
5. **Animated Captions**: Burns in word-by-word synchronized subtitles with active word color pop and entrance bounce in the chosen style (e.g., `yellow`, `green`, `beast`, `anton`, `bebas`, `clean`, `reveal`).
6. **Hook Banners**: Renders a bold on-screen headline banner for the opening 3 seconds of each clip to maximize scroll-stop rate.
7. **Complete Metadata Package**: Compiles viral titles, catchy hooks, SEO descriptions, and hashtag clusters for YouTube Shorts.
8. **Structured Output Organization**: Exports files into the standardized folder structure:

```
YouTube-Clips/
  <Video-Name>/
    clip-01.mp4
    clip-02.mp4
    clip-03.mp4
    captions/
      clip-01.ass
      clip-01.srt
    thumbnails/
      clip-01.jpg
    metadata/
      titles.txt
      descriptions.txt
      hashtags.txt
    original-transcript.txt
    clip-analysis.json
```

---

## Trigger Commands & Natural Language

Trigger this skill whenever the user says:
- `Clip this video: [URL]`
- `Make shorts from: [URL]`
- `Create viral clips from this YouTube video: [URL]`
- `Run clipsmith on: [URL]`
- `Publish clips to YouTube` or `Schedule ready clips`
- `Check YouTube publishing status`

---

## Execution Instructions for the Agent

### Workflow A: Clip + Autonomous Publish
To extract viral clips and immediately schedule them for publishing:

```powershell
& "S:\clipping\clipsmith\.venv\Scripts\python.exe" "S:\clipping\clipper.py" "<YOUTUBE_URL>" --count 3 --style yellow --aspect 9:16 --publish
```

### Workflow B: Autonomous Publisher on Existing Clips
To process, validate, generate AI metadata, and schedule all eligible completed clips from `S:\clipping\YouTube-Clips`:

```powershell
# Dry run verification
& "S:\clipping\clipsmith\.venv\Scripts\python.exe" "S:\clipping\publisher.py" --all --dry-run

# Live upload & scheduling via YouTube Data API v3
& "S:\clipping\clipsmith\.venv\Scripts\python.exe" "S:\clipping\publisher.py" --all --live
```

### Workflow C: Publishing Queue & Status
To inspect currently scheduled slots, queue, and publishing ledger:

```powershell
& "S:\clipping\clipsmith\.venv\Scripts\python.exe" "S:\clipping\publisher.py" --status
```

Supported CLI options for `clipper.py`:
- `--count N`: Number of clips to extract (default: 3).
- `--min-len SEC`: Minimum duration in seconds (default: 30).
- `--max-len SEC`: Maximum duration in seconds (default: 60).
- `--style STYLE`: Caption style (`yellow` [default], `green`, `beast` [Comic], `anton` [Impact], `bebas` [Tall], `clean`, `reveal` [Build-up]).
- `--layout LAYOUT`: Framing layout (`auto` [default], `fill`, `fit`, `split`).
- `--aspect ASPECT`: Output aspect ratio (`9:16` [default], `1:1`, `16:9`).
- `--out DIR`: Custom output directory (default: `S:\clipping\YouTube-Clips`).
- `--publish`: Automatically hand off completed clips to the publishing agent.
- `--live-publish`: Upload and schedule live on YouTube Data API v3.

Supported CLI options for `publisher.py`:
- `--all`: Batch process all unposted eligible completed clips.
- `--clip <path>`: Process a specific video clip.
- `--live`: Upload and schedule live using YouTube Data API v3.
- `--dry-run`: Test mode without calling YouTube upload API.
- `--status`: Display publishing ledger summary, queue, and scheduled slots.
- `--auth`: Authenticate YouTube account via Google OAuth.
- `--client-secrets <path>`: Configure credentials from Google Cloud client secret JSON.

### Publishing Schedule Settings
- **Daily Target**: 3–4 videos daily distributed across prime slots:
  - 11:00 AM IST (05:30 UTC)
  - 02:30 PM IST (09:00 UTC)
  - 06:30 PM IST (13:00 UTC)
  - 09:30 PM IST (16:00 UTC)
- **Timezone**: Asia/Kolkata (IST = UTC+05:30)
- **Duplicate Prevention**: Persistent ledger in `S:\clipping\publishing_history.json` tracking SHA-256 hashes.
- **Roll-over**: If today's slots are full (max 4/day), automatically schedules across subsequent days.

3. Verify output files in `S:\clipping\YouTube-Clips\<Video-Name>\` and ledger in `S:\clipping\publishing_history.json`.
4. Provide a clickable summary to the user with links to:
   - The generated MP4 clips (`clip-01.mp4`, etc.)
   - The thumbnail previews
   - The SRT and ASS captions
   - The metadata package (`titles.txt`, `descriptions.txt`, `hashtags.txt`)
   - The full JSON analysis report (`clip-analysis.json`)
   - The publishing status and scheduled release time in IST
