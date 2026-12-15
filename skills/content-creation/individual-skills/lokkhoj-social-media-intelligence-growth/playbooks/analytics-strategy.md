# Playbook — Analytics Diagnosis & Experimentation Strategy

1. **Never Mix Formats or Measurement Definitions (`[OFFICIAL FACT]`):**
   - Track **Instagram Reels**, **YouTube Shorts**, and **YouTube Long-Form** in separate CSV ledgers (`templates/instagram-performance.csv`, `youtube-shorts-performance.csv`, `youtube-longform-performance.csv`).
   - Compare each video only against its **same Format + Topic Cluster baseline**.
2. **Funnel Diagnosis Sequence:**
   - *YouTube Long-Form:* `Impressions -> CTR (Home/Suggested vs Search) -> 30s Retention -> Mid-video Curve (Cliff / Valley / Sawtooth / Bump) -> Returning Viewers & Subscribers`.
   - *YouTube Shorts:* `Shown in Feed -> Viewed vs. Swiped Away % -> Avg. View Duration & Avg. % Viewed -> Likes/Shares -> Subs`.
   - *Instagram Reels:* `Non-Follower Reach -> Avg. Watch Time -> Sends/Shares & Saves -> Profile Visits -> Follows`.
3. **Statistical & Anti-Overfitting Guardrails (`[RESEARCH-BACKED FINDING]` — *ISLR* / `lokkhoj-intelligence`):**
   - Tag sample confidence: `LOW` (`n < 5` or `< 7 days` or `< 1,000` impressions), `MEDIUM` (`n = 5–14`), `HIGH` (`n >= 15`).
   - **Correlation != Causation:** Always log **Confounders** (breaking news heat, thumbnail swap, repost timing) in `content-experiments.csv`. Never rewrite channel strategy from a single video!
   - **One Variable Per Experiment:** Test *either* Opening Hook *or* Thumbnail *or* Title—never 4 changes simultaneously.
