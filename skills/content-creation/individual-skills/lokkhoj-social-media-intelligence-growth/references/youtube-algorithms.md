# YouTube Algorithms & Discovery Systems

> **Primary Sources:** YouTube Help (`answer/141805`, `11914225`, `16533387`, `12340300`, `12948449`, `6390658`, `12942217`); Google Research (Covington et al., 2016; Zhao et al., 2019).

---

## 1. Core Two-Goal Architecture `[OFFICIAL FACT]`
YouTube's recommendation system optimizes for two goals:
1. Help each viewer find videos they want to watch right now.
2. Maximize **long-term viewer satisfaction** (via watch behavior + post-watch surveys + "Not interested" signals).

YouTube has **no format bias** (`11914225`) and does **not** use ad-monetization status (`Limited ads` / `No ads`) to rank videos (`141805`)—underlying content appropriateness (e.g., graphic violence) independently affects both eligibility and monetization.

## 2. Four Distinct Discovery Surfaces `[OFFICIAL FACT]`
- **Home:** Personalized per viewer using **Performance** (click, watch duration, satisfaction among similar viewers) and **Watch & Search History** (channel/topic affinity, impressions already shown).
- **Suggested ("Up Next"):** Ranked for what the viewer is most likely to watch *immediately after* the current video (topically related or cross-watched by similar viewers).
- **Shorts Feed:** Ranked on `% of viewers who chose to view` (Viewed vs. Swiped Away), `avg. view duration`, `avg. % viewed`, likes, post-watch surveys, and audio/topic history.
- **YouTube Search:** Matches title, description, and video content against search intent, weighted by engagement/satisfaction for that query—**not** a raw list of most-viewed videos (`141805`).

## 3. Debunking Persistent Creator Myths `[OFFICIAL FACT]`
- **Tags:** **"Not important"** — primarily used to help with common spelling variations (`141805`).
- **Publish Time:** **"Not known to impact a video's long-term performance"** (except Premieres/Live streams). Taking creator breaks is not penalized (`16533387`).
- **Channel Country Setting:** Does **not** alter recommendation targeting (`141805`).
- **Title/Thumbnail Edits:** Do not trigger a mystical "re-rank boost"; they work solely by changing how viewers react to subsequent impressions (`141805`).
- **External Factors:** Topic Interest, Competition from other channels, and Seasonality explain major traffic swings outside channel control (`11914225`).
