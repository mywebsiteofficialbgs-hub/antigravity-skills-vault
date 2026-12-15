# Recommendation Systems — Engineering & Mathematical Foundations

> **Primary Sources:** Covington et al. (2016), Zhao et al. (2019), Yi et al. (2019), Meta Engineering (2023), TorchRec, RecBole, Microsoft Recommenders, Zafarani et al. (2014), Barabási, Leskovec et al. (MMDS), Deisenroth et al. (MML).  
> **Scope Rule `[RESEARCH-BACKED FINDING]`:** Academic papers and open libraries explain standard industrial principles (retrieval, multi-task ranking, debiasing); exact live weights inside YouTube/Instagram remain proprietary.

---

## 1. Classic Two-Stage & Multi-Stage Pipeline
1. **Candidate Generation (Retrieval):** Narrow millions/billions of items to hundreds in milliseconds.
   - **Two-Tower Neural Networks (`Yi et al., 2019`; Meta Explore 2023):** Separate User Tower $u(x)$ and Item Tower $v(y)$ map features into a shared embedding space; similarity $\langle u(x), v(y) \rangle$ enables fast approximate nearest-neighbor (ANN) retrieval. Item embeddings can be precomputed offline.
   - **Collaborative Filtering & Matrix Factorization (`MML`, `MMDS`):** Low-rank approximations $R \approx U V^T$ capture latent user-topic affinities without explicit metadata.
2. **Fine Ranking (Multi-Task Learning):** Score hundreds of candidates using rich cross-features.
   - **MMoE (`Zhao et al., 2019`):** Predicts multiple competing objectives simultaneously—clicks, expected watch time, likes, shares, dismissals—via shared expert subnetworks and task-specific gates.
3. **Re-Ranking & Business Rules:** Enforce topical diversity, freshness, creator/format balance, and policy/safety filters (`Final reranking` in Meta Explore).

## 2. Biases & Evaluation Reality
- **Exposure & Selection Bias (`KuaiRand`, `Zhao et al., 2019`):** Logged user clicks only reflect items the old system *chose* to show, plus **position bias** (top slots get clicked more). Zhao et al. use a shallow bias tower during training; `KuaiRand` uses random exposure subsets to evaluate true user preference.
- **Feedback Loops & Popularity Bias (`RecBole`, `MMDS`):** Naive engagement optimization over-amplifies sensational/popular items; diversity and satisfaction surveys counteract runaway loops.
- **Offline vs. Online Evaluation (`Microsoft Recommenders`):** Offline ranking metrics (`NDCG@K`, `Recall@K`, `AUC`) measure historical fit, whereas live satisfaction requires controlled online testing.
