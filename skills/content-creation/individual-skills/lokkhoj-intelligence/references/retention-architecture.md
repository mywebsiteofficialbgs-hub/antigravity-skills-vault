# LOKKHOJ Retention Architecture (Long-Form & Shorts)

*Adapted from `AgriciDaniel/claude-youtube` (`retention-scripting-guide.md`, `script.md`) and `opus-pro/reel-runbook` (`hooks-and-rehooks.md`), stripped of rigid timestamp formulas.*

## 1. Adaptive Structure Principle
Do **not** force every documentary into `0:30 hook / 25% CTA / 60% re-hook` or every Short into `33 seconds`.
Instead, determine structure from four inputs:
1. **Topic Complexity:** How much constitutional/historical context is required before the core revelation makes sense?
2. **Audience Awareness:** Is the viewer coming from breaking news (knows the actors) or cold Browse (needs 1-sentence orientation)?
3. **Evidence Density:** Where are the strongest primary documents, court quotes, or data visuals?
4. **Format:** Long-form documentary (deep arc, counterarguments, layered revelations) vs. Short (single spine, rapid escalation, crisp payoff).

## 2. Long-Form Documentary Mechanics
- **Opening (0:00 – ~0:25, flexible):** First 5-second visual/spoken grab → Clear viewer promise ("इस रिपोर्ट में हम तीन दस्तावेज़ों से समझेंगे…") → Why it matters now.
- **Context Placement Rule:** Never dump 3 minutes of history upfront. Place context *just-in-time* right before it is needed to understand a turning point.
- **Curiosity Gaps & Seam Re-Hooks:** At every natural section boundary (where a viewer might feel the question is answered), close the micro-question and open the next:
  - *"यहाँ मामला खत्म हो सकता था—लेकिन 2019 की एक फाइल ने पूरा रुख बदल दिया।"*
- **Counterarguments & Fairness:** Dedicated beat after the core evidence—present the official/opposing rationale accurately, then test it against the record.
- **Retention Risk Map & Dead-Section Check:** Flag any stretch >45–60s that relies on abstract explanation without a new visual, document highlight, map, or data comparison. Pair every dense beat with a `[VISUAL / EVIDENCE]` reset.
- **Ending & Non-Disruptive CTA:** Deliver the main investigative payoff cleanly. Place a 1-sentence CTA *after* or *woven into* the closing reflection—never interrupt the climax.

## 3. Shorts Mechanics
- **First-Frame Spec:** Visual subject + readable English on-screen hook (safe-zone aware, away from Shorts UI bottom/right).
- **Spoken Hook (0:00–0:03):** Immediately pairs with the first frame; zero warm-up.
- **Fast Accurate Context:** 1–2 crisp sentences maximum; preserve epistemic accuracy (`ALLEGATION` vs `FINAL_JUDGMENT`).
- **Information Escalation & Re-Hooks:** Every 5–8s (or at each beat seam), escalate stakes or introduce the next verified turn.
- **One Clear Payoff + Loop / Discussion Ending:** End on the sharpest verified fact or an open civic question that naturally invites thoughtful comments or loops back to Frame 1.
