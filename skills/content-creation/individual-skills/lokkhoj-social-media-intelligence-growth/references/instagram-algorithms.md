# Instagram Algorithms & Ranking Systems

> **Primary Sources:** Meta Engineering (*Scaling Instagram Explore*, 2023), Meta AI System Cards (8 Instagram cards, 2023), Instagram for Creators FAQ & Best Practices (2024), Meta India Recommendations Update (Nov 2026).

---

## 1. Multiple Surface-Specific Systems `[OFFICIAL FACT]`
Instagram does **not** use a single monolithic algorithm. Separate ranking systems govern each surface (`Feed`, `Feed Recommendations`, `Stories`, `Explore`, `Reels Chaining`, `Search`, `Suggested Accounts`, `Notifications`). Engagement on one surface (e.g., Explore vs. Reels tab) informs ranking most strongly on that surface.

## 2. Connected vs. Unconnected Recommendations `[OFFICIAL FACT]`
- **Connected (Feed / Stories):** Prioritizes accounts a user follows, predicting likelihood of liking, saving, commenting, tapping profile, or watching video, then normalizing scores across post types (photos, carousels, Reels) so no single format dominates arbitrarily.
- **Unconnected (Reels / Explore / Suggested):**
  - Only **Reels 3 minutes or less** are eligible for unconnected recommendations (`creators.instagram.com/faq`).
  - **Multi-stage funnel** (`engineering.fb.com`, Explore):
    1. *Retrieval:* Multiple candidate sources (ML Two-Tower NN + heuristic/trending + real-time + pre-generated offline sources) narrow billions of items to hundreds.
    2. *First-stage ranking* -> *Second-stage ranking* (heavier multi-task action predictions).
    3. *Final reranking* (content diversity, integrity, Recommendations Guidelines filtering).
  - **Creator Best Practices (5 Pillars):** Creation, Engagement, Reach, Monetization, Guidelines (personalized inside each account's Professional Dashboard; never assume identical recommendations across accounts).

## 3. India Political & Sensitive Content Guardrails (Nov 2026) `[OFFICIAL FACT]`
- Meta's **Nov 2026 India Update** (`about.fb.com/news/2026/11/...`) expanded proactive AI detection against Recommendations Guidelines (keeping out sexually suggestive, violent, or low-quality content).
- **Political Content Control:** Users in India can opt to see less political content from **unconnected** accounts across Reels, Explore, Search, and Feed recommendations.
- **LOKKHOJ Implication `[WORKING HYPOTHESIS]`:** Because unconnected political reach faces opt-out controls and strict eligibility filters, LOKKHOJ Reels must: (1) stay 100% compliant with Recommendations Guidelines (no graphic/violent/sensational visuals), (2) earn **Saves, Shares/Sends (DM sends), Profile Visits, and Follows** so viewers become *connected* followers, and (3) lead with civic utility rather than partisan outrage.
