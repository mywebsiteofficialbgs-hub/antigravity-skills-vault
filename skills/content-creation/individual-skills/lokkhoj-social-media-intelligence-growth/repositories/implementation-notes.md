# Implementation Notes (RecSys Repositories -> Creator Workflows)

1. **Retrieval vs. Ranking Separation (`TensorFlow Recommenders`, `TorchRec`):**
   - *Creator translation:* Clear **topic entity signals** (title, first 2 lines of description, clean spoken terms, consistent series) help the **Retrieval** stage match your video to the right interest embeddings; **viewer satisfaction** (hook hold, completion, saves/shares) wins **Ranking**.
2. **Multimodal Feature Alignment (`MicroLens`):**
   - *Creator translation:* Title, cover/thumbnail, opening visual frame, and spoken audio should point to the **same coherent topic** so multimodal encoders classify the video accurately from Upload #1.
3. **Evaluation Discipline (`Microsoft Recommenders`, `RecBole`, `KuaiRand`):**
   - *Creator translation:* Just as offline RecSys splits by time and debiases exposure, channel analytics must group by format/topic cluster, account for impressions/news-cycle confounders, and avoid overfitting to small sample sizes.
