# GitHub Repositories Register

| Repository | Owner / URL | License | Maintenance & Purpose | Key Architectural Lessons |
|---|---|---|---|---|
| **TorchRec** | Meta / PyTorch (`github.com/meta-pytorch/torchrec`) | BSD-3-Clause | Active; powers Meta production RecSys | Large-scale embedding table sharding, DLRM, multi-tower modeling. |
| **RecBole** | RUCAIBox (`github.com/RUCAIBox/RecBole`) | MIT | Active (v1.2.1); 94 algorithms, 44 datasets | Unified benchmarking across general, sequential, context-aware, and debiased models. |
| **Microsoft Recommenders** | Microsoft (`github.com/recommenders-team/recommenders`) | MIT | Active; production RecSys best practices | Temporal train/test splitting, `NDCG@K`/`Recall@K` evaluation, hybrid pipelines. |
| **NVIDIA Merlin** | NVIDIA (`github.com/NVIDIA-Merlin`) | Apache-2.0 | GPU-accelerated RecSys (`NVTabular`, `Transformers4Rec`, `HugeCTR`) | Feature engineering pipelines, session-based Transformer ranking, low-latency inference. |
| **TensorFlow Recommenders** | Google (`github.com/tensorflow/recommenders`) | Apache-2.0 | TF RecSys library | Clean Two-Tower retrieval + multi-task ranking abstractions (`Retrieval` + `Ranking` tasks). |
| **MicroLens** | Westlake REPL (`github.com/westlake-repl/MicroLens`) | MIT / Academic | Active short-video benchmark | Raw multimodal (video/audio/cover/title) encoders vs. ID-only baselines. |
| **KuaiRec** | Chongming Gao (`github.com/chongminggao/KuaiRec`) | MIT / Academic | Research benchmark | Fully-observed interaction matrix for unbiased offline evaluation. |
| **KuaiRand** | Chongming Gao (`github.com/chongminggao/KuaiRand`) | MIT / Academic | Research benchmark | Random-exposure subset to measure & remove exposure bias across 12 feedback signals. |
| **KuaiSAR** | `kuaisar.github.io` | Academic | Search + Rec benchmark | Joint modeling of search queries and short-video feed behavior. |
| **RecSysDatasets** | RUCAIBox (`github.com/RUCAIBox/RecSysDatasets`) | MIT | Curated benchmark directory | Standardized dataset schemas across video, news, and social domains. |
