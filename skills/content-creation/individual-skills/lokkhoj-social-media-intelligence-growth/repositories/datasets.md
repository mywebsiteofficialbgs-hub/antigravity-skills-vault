# Datasets Assessment & Storage Guardrails

> **Disk & Hardware Rule:** Never bulk-download multi-gigabyte video datasets blindly. Always check disk space, RAM, license, and whether a small sample subset suffices.

| Dataset | Source | Scale & Modalities | Research Purpose | Local Download Recommendation |
|---|---|---|---|---|
| **MicroLens** | `github.com/westlake-repl/MicroLens` | 1B interactions, 34M users, 1M micro-videos (frames, audio, cover, title) | Multimodal short-video understanding | **Do NOT full-download** (tens of GB+); inspect small sample/benchmark tables only if testing multimodal encoders. |
| **KuaiRand** | `kuairand.com` | Millions of interactions + 12 feedback signals + random-exposure subset | Exposure bias & multi-signal sequential behavior | Use `KuaiRand-Pure` / `KuaiRand-1K` tiny subset if running offline debiasing scripts. |
| **KuaiRec** | `github.com/chongminggao/KuaiRec` | ~1.4k users × ~3.3k items dense matrix | Unbiased offline evaluation | Small matrix; feasible for lightweight Python experiments if needed. |
| **KuaiSAR** | `kuaisar.github.io` | Unified search + short-video interactions | Search-to-feed coupling | Inspect paper/schema; sample subset only if modeling search-feed transitions. |
| **MovieLens** | `grouplens.org/datasets/movielens/` | 100K / 1M / 25M ratings | Baseline collaborative filtering (`SVD`, Two-Tower) | `ml-100k` (<5 MB) ideal for quick verification scripts. |
| **Microsoft MIND** | `msnews.github.io` | News clicks & article titles/categories | Civic/news CTR & topic diversity modeling | `MIND-small` (~50 MB) suitable for civic headline-CTR research without massive storage. |
