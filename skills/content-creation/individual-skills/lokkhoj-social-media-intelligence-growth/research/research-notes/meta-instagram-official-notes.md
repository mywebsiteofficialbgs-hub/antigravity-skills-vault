# Official Meta & Instagram Documentation Notes

- **Verified URLs:** `creators.instagram.com`, `about.fb.com/news/2024/10/best-practices-education-hub-creators-instagram/`, `about.fb.com/news/2026/11/an-update-on-the-content-we-recommend-on-instagram-in-india/`, `engineering.fb.com/2023/08/09/ml-applications/scaling-instagram-explore-recommendations-system/`, `ai.meta.com/tools/system-cards/`, `instagram-feed-ranking/`.
- **Key Takeaways:**
  1. **Surface Separation:** Feed, Stories, Explore, Reels Chaining, and Search each run separate models.
  2. **Explore Multi-Stage Architecture:** Retrieval (`Two-Tower NN` + multi-source candidate mixing) -> 1st-Stage -> 2nd-Stage -> Final Reranking (diversity & integrity).
  3. **Reels Limit:** Only Reels **`<= 3 minutes`** are eligible for unconnected recommendations (`creators.instagram.com/faq`).
  4. **India Political Content Control (Nov 2026):** Users can filter political content from unconnected accounts; therefore LOKKHOJ must stay strictly compliant with Recommendations Guidelines and optimize for **DM shares, Saves, and Follow conversion**.
