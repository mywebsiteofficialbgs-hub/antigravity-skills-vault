# Changelog — `lokkhoj-intelligence`

## v1.0.0 (2026-11-29) — Frozen Release
- Unified upstream MIT components from `Mohcen56/ytb-research-skills`, `AgriciDaniel/claude-youtube`, and `opus-pro/reel-runbook` into a single non-destructive intelligence skill.
- Added strict `[C#]` claim-to-evidence mapping and epistemic status enforcement (`ALLEGATION`, `INVESTIGATION`, `CHARGES_FILED`, `COURT_OBSERVATION`, `FINAL_JUDGMENT`, `OFFICIAL_RECORD`).
- Built `scripts/lokkhoj_script_check.py` with Devanagari/Hinglish parsing, English `[ON-SCREEN:]` density checks, `[SILENT_VISUAL:]` / `[MUSIC_ONLY:]` / `[PAUSE:]` timing breakdown, and Piper Pratham WAV duration calibration.
- Added anti-overfitting Analytics Learn Loop (`analytics/performance_ledger.md`, versioned `analytics/hook_rubric.md`, `analytics/rubric_history/`).
- Verified in isolated `.venv` (`pytest`: 7/7 passed; real Piper Pratham WAV + FFmpeg 9:16 MP4 + `analyze.py` + `yt_research.py` end-to-end validated).
