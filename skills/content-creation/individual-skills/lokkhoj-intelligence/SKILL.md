---
name: lokkhoj-intelligence
description: >
  LOKKHOJ Script Intelligence, Research & Analytics System for Indian politics,
  elections, governance, political investigations, and constitutional issues.
  Enforces research-first verification with strict claim-to-evidence mapping,
  adaptive Hindi narration with English titles/on-screen text, multi-option hook
  engineering, retention risk mapping, Piper Pratham audio-duration calibration,
  and a statistically cautious YouTube Analytics Learn Loop. Hands off to
  Hand off to `political-explainer-video`, `canva-documentary`, and `youtube-viral-clipper`
  without replacing them.
version: 1.0.0
license: MIT
---

# LOKKHOJ Script Intelligence System

An adaptive, evidence-led intelligence layer for **LOKKHOJ** (Indian politics, elections, governance, political investigations, and constitutional issues).

- **Language:** Natural Hindi narration (Devanagari, conversational yet serious investigative register; measured Hinglish only for unavoidable legal/policy/institutional terms) paired with crisp **English titles and on-screen text**.
- **Style:** Balanced, serious, investigative, cinematic, and evidence-led. Zero misleading claims, zero invented statistics, zero fake controversy, zero unsupported allegations.
- **Core Rule:** **Research comes before scriptwriting.** No hook or script is drafted until the Research Brief and Evidence Ledger are populated.
- **No Fixed Formulas:** Never force a rigid duration, fixed timestamp template (`0:30`, `25%`, `60%`), or generic hook pattern. Analyze the **topic, audience awareness, format (Long-form vs. Short), and available verified evidence** first, then decide the opening, duration, hook placement, narrative arc, and ending.

---

## Operating Modes

| User Request | Mode | Primary Outputs |
|---|---|---|
| New topic, investigation, or episode idea | **1. Research & Analysis** | `research_brief.md` + `evidence_ledger.md` |
| Long-form documentary script (16:9 or 9:16) | **2. Long-Form Script** | `longform_script.md` (time-coded, 2-column narration + visuals/evidence, 3–5 hooks, retention risk map, title/thumbnail alignment) |
| YouTube Short / Reel script | **3. Shorts Script** | `shorts_script.md` (first-frame spec, spoken hook, fast accurate context, escalation/re-hooks, payoff, loop/discussion ending) |
| Finished MP4 or draft script QC | **4. Pre-Publish QC** | `lokkhoj_script_check.py` report (Hindi/Hinglish pacing, Piper WAV duration check, claim-to-evidence audit) + `analyze.py` contact sheets |
| Post-publish YouTube Studio data / CSV / metrics | **5. Analytics Learn Loop** | Funnel & retention diagnosis, `analytics/performance_ledger.md` update (format/topic-grouped, confidence-tagged), versioned `analytics/hook_rubric.md` update |

---

## Mandatory Pre-Script Protocol (All Formats)

Every video—Long-form or Short—must include:
1. **Topic & Audience Analysis:** Who is watching (casual voter, policy follower, UPSC/civic audience, regional vs. national), what they already believe, and what tension or constitutional/governance question is at stake.
2. **Evidence Ledger (`templates/evidence-ledger.md`):** Every important factual claim mapped to a source URL, date, excerpt/timestamp, verification status (`VERIFIED`, `CORROBORATED`, `SINGLE_SOURCE`, `DISPUTED`, `UNVERIFIED`), and epistemic label (`ALLEGATION`, `INVESTIGATION`, `CHARGES_FILED`, `COURT_OBSERVATION`, `FINAL_JUDGMENT`, `OFFICIAL_RECORD`).
3. **3 to 5 Distinct Hook Options:** Drawn from `references/hook-frameworks.md`, each using a different mechanism, rated for drop-off risk and traffic fit (Browse vs. Search vs. Suggested), **never** repeating the title/thumbnail word-for-word.
4. **Strong First 5 Seconds + Clear Viewer Promise:** Establish stakes immediately without greetings ("Namaskar doston") or throat-clearing.
5. **Curiosity Gaps & Strategic Re-Hooks:** Open questions placed at natural narrative seams where a viewer might feel "done."
6. **Story Progression, Context, Counterarguments & Revelations:** Build tension, place background context *only* where needed to understand the next turn, include credible counterarguments/official responses fairly, and sequence revelations toward the climax.
7. **Section-by-Section Retention Planning & Dead-Section Check:** Flag dense legal/data stretches and pair them with visual/evidence resets.
8. **Payoff Ending & Non-Disruptive CTA:** Deliver the main investigative/constitutional payoff, then place a brief, natural CTA that does not interrupt the story.

---

## Adaptive Pacing & Piper Pratham Audio Calibration

- **Never rely on a static WPM constant.** `135–145 WPM` is only an initial planning reference for serious Hindi documentary narration.
- **Actual Duration Check:** Once narration WAV files are generated via Piper TTS (`hi_IN-pratham-medium.onnx` in `political-explainer-video` / `LOKKHOJ_AUDIO_ENGINE`), run:
  ```powershell
  & "C:\Users\Harsh Singh\.gemini\config\skills\lokkhoj-intelligence\.venv\Scripts\python.exe" `
    "C:\Users\Harsh Singh\.gemini\config\skills\lokkhoj-intelligence\scripts\lokkhoj_script_check.py" `
    path\to\script.md --ledger path\to\evidence_ledger.md --audio-dir path\to\wav_dir
  ```
- This compares estimated spoken duration against **actual generated audio duration** (accounting for Piper cadence, punctuation pauses, emphasis, and Devanagari/English pronunciation) and flags timing drift.

---

## Handoff to Existing Production Workflows (Non-Destructive)

`lokkhoj-intelligence` **does not replace or modify** your existing production skills or `LOKKHOJ*` project folders:
- **9:16 Hindi Documentary Production:** Hand off verified `script.md`, `evidence_ledger.md`, and visual cues to [`political-explainer-video`](file:///C:/Users/Harsh%20Singh/.gemini/config/skills/political-explainer-video/SKILL.md).
- **Canva Graphics & Thumbnails:** Hand off English title cards, fact cards, maps, lower thirds, and thumbnail specs to [`canva-documentary`](file:///C:/Users/Harsh%20Singh/.gemini/config/skills/canva-documentary/SKILL.md).
- **Long-to-Short Clipping & Publishing:** Hand off finished long-form episodes or Shorts to [`youtube-viral-clipper`](file:///C:/Users/Harsh%20Singh/.gemini/config/skills/youtube-viral-clipper/SKILL.md).

---

## References & Templates

- `references/evidence-and-editorial-standards.md` — Claim-to-evidence rules & legal/epistemic distinctions.
- `references/media-article-presentation-rule.md` — **MANDATORY** permanent layout, background, visual design, animation, and integrity rules whenever a media article, news report, or newspaper clipping appears in a LOKKHOJ video.
- `references/hook-frameworks.md` — Adaptive hook families, mute/warm-up tests, and LOKKHOJ examples.
- `references/retention-architecture.md` — Long-form & Shorts retention mechanics, re-hooks, and dead-section mitigation.
- `references/analytics-diagnosis.md` — Funnel diagnosis, retention curve classification, and anti-overfitting Learn Loop rules.
- `templates/research-brief.md`, `templates/evidence-ledger.md`, `templates/longform-documentary-script.md`, `templates/shorts-script.md`.

---

## Reliable Invocation in Future Antigravity Conversations (v1.0)

1. **Trigger in chat:** Mention `lokkhoj-intelligence` (or ask to research/script/QC a LOKKHOJ political documentary or Short, or analyze YouTube Studio performance).
2. **Research-first:** Always generate `research_brief.md` and `evidence_ledger.md` before drafting any script.
3. **Validate scripts & Piper audio (isolated `.venv`):**
   ```powershell
   & "C:\Users\Harsh Singh\.gemini\config\skills\lokkhoj-intelligence\.venv\Scripts\python.exe" `
     "C:\Users\Harsh Singh\.gemini\config\skills\lokkhoj-intelligence\scripts\lokkhoj_script_check.py" `
     path\to\script.md --ledger path\to\evidence_ledger.md --audio path\to\piper_wav_or_dir
   ```
4. **Visual/audio QC on rendered MP4 (ignore English-only transcript flags; use `lokkhoj_script_check.py` for Hindi text):**
   ```powershell
   & "C:\Users\Harsh Singh\.gemini\config\skills\lokkhoj-intelligence\.venv\Scripts\python.exe" `
     "C:\Users\Harsh Singh\.gemini\config\skills\lokkhoj-intelligence\scripts\analyze.py" `
     path\to\rendered.mp4 --out path\to\qc_out
   ```
