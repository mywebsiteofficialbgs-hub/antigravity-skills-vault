# Attribution & Component Selection Log

`lokkhoj-intelligence` selectively integrates MIT-licensed components from three upstream repositories, adapted for LOKKHOJ's Hindi/English investigative political documentary workflow.

## 1. `opus-pro/reel-runbook` (MIT — Copyright (c) 2026 reel-runbook contributors)
- **Reused directly:** `skills/hooks/scripts/analyze.py` → `scripts/analyze.py` (frame-by-frame FFmpeg visual/audio QC, contact sheets, first-frame safe-zone/squint views, dead air, cut detection).
- **Adapted:**
  - `skills/hooks/references/hooks-and-rehooks.md` → `references/hook-frameworks.md` (14 hook families, mute test, warm-up cut test, seam re-hooks, loop endings; stripped rigid 33–34s Short formula and entertainment-only framing).
  - `skills/topics/` Learn mode → `analytics/performance_ledger.md` & `references/analytics-diagnosis.md` (extended with format/topic grouping, sample-size/confidence gates, and correlation-vs-causation rules).
- **Skipped:** `readability.py` (English-only syllable/filler heuristics), entertainment-only `entertainment-rubric.md` scoring.

## 2. `AgriciDaniel/claude-youtube` (MIT — Copyright (c) 2025 Daniel Agrici)
- **Adapted:**
  - `sub-skills/analyze.md` & `references/analytics-guide.md` → `references/analytics-diagnosis.md` (Impressions → CTR → Views → Watch Time funnel diagnosis, retention curve patterns: Cliff, Valley, Bump, Suspension Bridge, Sawtooth, Steady Decline).
  - `sub-skills/script.md` & `references/retention-scripting-guide.md` → `references/retention-architecture.md` & `templates/longform-documentary-script.md` (retention risk annotations, forward hooks, non-disruptive CTA, title–thumbnail promise alignment; stripped fixed `0:30` / `25%` / `60%` timestamp formulas).
  - `sub-skills/hook.md` → `references/hook-frameworks.md` (multi-variant hook generation with drop-off risk and Browse/Search/Suggested traffic fit).
- **Skipped:** Paid DataForSEO MCP & NanoBanana MCP integrations, monetization/vlog/product-review templates, 14 separate sub-skill files.

## 3. `Mohcen56/ytb-research-skills` (MIT — Copyright (c) 2026 Mo)
- **Adapted:**
  - `tools/yt.py` → `scripts/yt_research.py` (clean `yt-dlp` transcript & channel outlier helper without API-key hard requirements).
  - `.claude/skills/hook-machine/SKILL.md` → `analytics/hook_rubric.md` & `analytics/rubric_history/` (data-backed hook rubric built from real channel/competitor winners, upgraded with version history).
- **Skipped:** 11 separate `.claude/skills/` files, Canva doc coupling (`brand/ideas_doc.md`), English-only `script_check.py`, casual/joke-per-section vlog rules.
