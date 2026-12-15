# LOKKHOJ Analytics Diagnosis & Anti-Overfitting Learn Loop

*Adapted from `AgriciDaniel/claude-youtube` (`analyze.md`, `analytics-guide.md`) and `opus-pro/reel-runbook` (`topics` Learn mode & `hooks` Diagnose mode).*

## 1. Funnel Diagnosis
Evaluate each video in sequence—fix upstream leaks before blaming downstream ones:
1. **Impressions → CTR (Long-form) / Viewed vs. Swiped Away (Shorts):**
   - Low CTR / High Swipe-Away = Title, Thumbnail, First Frame, or 0–3s Hook failed to create a clear tension.
2. **30-Second Retention (Long-form) / 3–10s Hold (Shorts):**
   - Sharp early drop ("Cliff") = Hook promised something the opening did not deliver, or warm-up/context dragged too long.
3. **Mid-Video Retention & Avg % Viewed:**
   - "Valley" = Dead section (dense legal/data exposition without visual reset or re-hook).
   - "Suspension Bridge" = Strong open and payoff, weak middle.
   - "Sawtooth" = Re-hooks and visual resets are actively pulling attention back.
   - "Bump" = Rewatch spike (high-value document, chart, or fast revelation).
4. **Traffic Source Health:**
   - Compare **Browse**, **Suggested**, **Search**, and **Shorts Feed** separately. A Search-driven explainer naturally has different CTR/retention norms than a Browse-driven breaking investigation.

## 2. Anti-Overfitting Guardrails (Mandatory)
1. **Compare Like with Like:** Never compare a 14-minute constitutional documentary against a 45-second breaking Short, or a niche election-law explainer against a viral national controversy. Group by **Format** (`Long-form` vs. `Short`) and **Topic Cluster** (`Elections`, `Constitutional/Courts`, `Governance/Policy`, `Political Investigation`).
2. **Sample-Size & Confidence Tags:**
   - `LOW_CONFIDENCE` (`n < 5` videos in cluster, or `< 7 days` post-publish, or `< 1,000` impressions) → **Observe only; do NOT rewrite `hook_rubric.md` rules.**
   - `MEDIUM_CONFIDENCE` (`n = 5–14` videos in cluster with consistent pattern) → **Propose hypothesis; test in next 2–3 scripts.**
   - `HIGH_CONFIDENCE` (`n >= 15` videos or repeated pattern across `>= 3` separate topic clusters) → **Update `hook_rubric.md` and archive previous version in `analytics/rubric_history/`.**
3. **Correlation ≠ Causation:** A video with a "Document Reveal" hook may have outperformed because of breaking news timing or thumbnail contrast—not the hook phrasing alone. Always log **confounders** (news cycle, upload timing, topic heat, thumbnail change) before attributing cause.
4. **Versioned Rubric History:** Never overwrite `analytics/hook_rubric.md` silently. Save a dated snapshot (`analytics/rubric_history/vX.Y_YYYY-MM-DD.md`) with what changed and the evidence sample size.
