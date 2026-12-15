# Open Textbooks Synthesis (Network Science, Social Media Mining, IR & Statistical Learning)

## 1. *Social Media Mining* (`B1`, Zafarani, Abbasi & Liu 2014 — 382 pp. verified)
- **Network Measures (Ch. 3):** Distinguishes *Degree*, *Eigenvector*, *Katz*, *PageRank*, *Betweenness* (gatekeepers bridging communities), and *Closeness* centrality. For LOKKHOJ, **betweenness bridges** (accounts/viewers who share explainers into adjacent communities) drive cross-group discovery more than isolated follower counts.
- **Information Diffusion (Ch. 7):** Separates *Herd Behavior* (global observation) from *Information Cascades* (local neighbor dependence via Independent Cascade Model & Linear Threshold Model). Cascades stall without high-utility sharable units and clear early triggers.
- **Influence vs. Homophily vs. Confounding (Ch. 8):** Connected viewers look similar either because *"friends become similar"* (influence), *"similar people become friends"* (homophily), or shared external events (confounding—e.g., an election or Parliament bill). Use **Shuffle / Edge-Reversal / Time-Control logic** mentally before attributing viral growth purely to creator tactics rather than news-cycle confounding!
- **Recommendation in Social Media (Ch. 9):**
  - *Cold-Start & Data Sparsity:* New channels/videos lack interaction histories, making **Content-Based cosine similarity** (title, description, spoken terms, cover features) essential at launch alongside Collaborative Filtering.
  - *Push/Nuke Attacks:* Explains why platforms penalize coordinated fake engagement/astroturfing.

## 2. *Mathematics for Machine Learning* (`B4`, Deisenroth et al. 2020 — 417 pp. verified)
- **Matrix Decompositions & SVD (Ch. 4.5–4.6):** Low-rank Singular Value Decomposition approximates sparse user-item matrices in compact latent embedding spaces—the mathematical foundation behind collaborative filtering and Two-Tower inner-product retrieval $\langle u, v \rangle$.

## 3. *An Introduction to Statistical Learning* (`B5`, James et al. — 441 pp. verified)
- **Resampling, Cross-Validation & Variance (Ch. 5):** Small-sample evaluations suffer high variance and fail to generalize out-of-sample—directly grounding our `LOW_CONFIDENCE` (`n < 5`) anti-overfitting rule in `playbooks/analytics-strategy.md`.

## 4. *Network Science* (`B2`) & Cataloged References (`B3, B6–B8`)
- **Hubs & Spreading (`B2`):** Scale-free hubs accelerate reach, while weak ties carry ideas across community boundaries.
- **Information Retrieval (`B3`):** Inverted indexing and BM25/TF-IDF reward accurate entity placement in titles/descriptions without keyword stuffing.
