# Short-Video Recommendation Research

> **Primary Sources:** MicroLens (`arXiv:2309.15379`), KuaiRand (`arXiv:2208.08696`), KuaiRec (Gao et al., CIKM 2022), KuaiSAR (`kuaisar.github.io`), YouTube Shorts Help (`11914225`, `12942217`), Instagram Creators FAQ.

---

## 1. Key Findings from Short-Video RecSys Literature `[RESEARCH-BACKED FINDING]`
1. **Multimodal Content Signals Matter (`MicroLens`, 2023):** Across 1B interactions and 1M micro-videos, incorporating **raw video frames, audio, cover image, and title/text** outperforms ID-only collaborative filtering, especially for cold-start new uploads.
   - *Creator Implication `[WORKING HYPOTHESIS]`:* Clear opening visuals, legible cover frames, spoken clarity, and descriptive captions give content-understanding models stronger topic alignment on new channels.
2. **Rich Multi-Signal Feedback (`KuaiRand`, 2022):** Short-video platforms observe **12+ distinct signals** (swipe/skip, partial watch, full watch, replay, like, share, follow, negative feedback), and naive models suffer heavy exposure bias.
3. **Search & Recommendation Coupling (`KuaiSAR`):** Users fluidly alternate between passive short-feed scrolling and active search queries—meaning clear topic entities in Shorts/Reels captions help capture both feed discovery and search follow-ups.

## 2. Official Platform Mechanics: Shorts vs. Reels `[OFFICIAL FACT]`
- **YouTube Shorts (`11914225`, `12942217`):** Evaluates `% who chose to view` (Viewed vs. Swiped Away), `avg. view duration`, `avg. % viewed`, likes, and post-watch surveys; audio/topic trends and channel affinity personalize feed placement.
- **Instagram Reels (`creators.instagram.com`, Meta System Cards):** Unconnected distribution requires **<= 3 minutes** duration and strict Recommendations Guidelines compliance; DM **sends/shares**, **saves**, and **watch time** are core positive signals, while `Not Interested` and Political Content Controls gate unconnected reach.
