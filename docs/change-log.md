# Change Log (`change-log.md`)

All notable updates to `antigravity-skills-vault` are recorded here.

---

## [1.4.1] — Fresh-Session Integration Test Bug Fixes (2026-12-21)

### Fixed
- **`kinetic-typography-and-posters/scripts/poster_engine.py`:** `build_newspaper_front_page()` now auto-fits the masthead font size to `width - pad * 2` so long newspaper titles (e.g., `THE CONSTITUTION LEDGER`) never clip on either margin.
- **`cinematic-2d-motion-graphics/scripts/motion_primitives.py`:** Added `show_avg: bool = True` and optional `bg_rgb` backing to `draw_verified_bar_chart()` so mixed subtotal/total comparison charts never render a misleading average line or overlap adjacent bar labels.

---

## [1.4.0] — Professional Creative Video Production Skill Suite (2026-12-20)

### Added
- **Master Skill (`professional-creative-video-production`):** Synthesizes production craft from all five Etheron Studio PDF guides into a permanent 13-stage creative video pipeline with 16 non-negotiable creative/voice rules (NO Piper TTS, VoxCPM2 `voice_03_voxcpm2_deep_baritone` lock on LOKKHOJ, zero bluish template defaults), 10 production commands, DaVinci Resolve MCP research & EDL/FCPXML alternative handoff, OKLab perceptual hue-switch utilities, project scaffolder, reusable prompt library, and templates.
- **Seven Specialized Independent Subskills:**
  - `cinematic-2d-motion-graphics` (`scripts/motion_primitives.py`, transitions & easing guide)
  - `blender-3d-cinematic-animation` (`scripts/blender_exploded_helper.py`, Blender 5.3.0 `BLENDER_EEVEE` notes)
  - `ai-cinematic-video` (`scripts/retime_clip.py`, character-lock & retiming guide)
  - `kinetic-typography-and-posters` (`scripts/poster_engine.py`, editorial typography & safe zones)
  - `visual-storytelling-and-metaphors` (metaphor matrix, "Not this. That." & Photo Split frameworks)
  - `cinematic-sound-design` (`scripts/sound_engine.py`, 3-bus SFX mixer, continuous beat & `-14 LUFS` two-pass `loudnorm`)
  - `professional-video-quality-control` (`scripts/video_qc.py`, frame-delta spike graph, flash detection, `ebur128` loudness, contact sheets & JSON/MD reports)
- **Updated `skills/content-creation/SKILL.md`, `manifests/`, `README.md`, & `VERSION` (`1.4.0`):** Registered all 8 skills (144 content-creation skills; 263 standalone backed-up skills). Verified with 5 real rendered test videos (Tests A–E) on `S:\VIDEO_STUDIO_TESTS\`.

---

## [1.3.0] — Open-Access Book Research Integration (`lokkhoj-social-media-intelligence-growth`) (2026-12-16)

### Updated
- Downloaded and verified full legal open-access textbooks locally outside Git (`S:\social_media_research_books\`): *Social Media Mining* (382 pp.), *Mathematics for Machine Learning* (417 pp.), and *An Introduction to Statistical Learning* (441 pp.).
- Enriched `lokkhoj-social-media-intelligence-growth` (`research/books-register.md`, `research/research-notes/open-books-synthesis.md`, `CHANGELOG.md` v1.3.0) with chapter-level technical notes (Centrality/PageRank, Information Cascades, Influence vs. Homophily vs. Confounding, Cold-Start Content Similarity, SVD, and Resampling/CV).

---

## [1.2.0] — LOKKHOJ Social Media Intelligence & Growth Engine (2026-12-16)

### Added
- **New Portable Skill (`skills/content-creation/individual-skills/lokkhoj-social-media-intelligence-growth/`):** Standalone, research-driven social media intelligence system for Instagram Reels, YouTube Shorts, and YouTube long-form documentaries.
  - **9 Reference Modules (`references/`):** Instagram algorithms (incl. Nov 2026 India Recommendations Update), YouTube algorithms, RecSys engineering, Google/Web vs. Social SEO, Instagram SEO, YouTube SEO, Short-Video Research, LOKKHOJ Strategy, and Platform Updates log.
  - **Research & Code Libraries (`research/`, `repositories/`):** Registers & synthesis notes for 10 RecSys papers (`RP1–RP10`), 11 verified legal books (`B1–B11`), 10 GitHub RecSys frameworks/datasets, and 6 benchmark datasets.
  - **8 Playbooks & 13 Templates (`playbooks/`, `templates/`):** End-to-end 9-step workflow, platform publishing packages, pre-publish video audit, and separated CSV performance/experiment ledgers.
  - **5 Evaluations (`evaluations/`) & Integration Guides (`integrations/`):** Audited against real LOKKHOJ content (`LOKKHOJ_FIRST_10_REELS`, `LOKKHOJ_DELIMITATION_SHORT_2026`, `LOKKHOJ_EP01_SAMRAT_CHAUDHARY`) plus Research Accuracy and Standalone Portability checks.
- **Updated `skills/content-creation/SKILL.md` & `manifests/`:** Registered `lokkhoj-social-media-intelligence-growth` (136 content-creation skills; 255 standalone backed-up skills).

---

## [1.1.0] — Human Psychology Skill Upgrade for LOKKHOJ (2026-12-16)

### Changed & Added
- **Upgraded `skills/human-psychology/SKILL.md`:** Streamlined into a concise router to 12 dedicated reference modules, the **Sentence-Level Engagement Engine**, and the **5-Stage Script Improvement Workflow**.
- **Expanded `skills/human-psychology/references/` (5 -> 12 modules):**
  - `attention-and-curiosity.md`, `science-of-storytelling.md`, `narrative-structure-and-documentary-writing.md`, `emotion-and-empathy.md`, `memory-and-learning.md`, `social-and-behavioral-psychology.md`, `persuasive-communication-and-trust.md`, `sentence-level-writing.md` (14 sentence purposes, 12 review criteria, 5-stage workflow, Hindi SOV syntax adaptation), `visual-storytelling-and-editing-rhythm.md`, `audience-engagement-and-retention.md`, `misinformation-resistance-and-ethics.md`, and `lokkhoj-scriptwriting.md` (5 specialized Indian political documentary modes).
- **Expanded `research/human-psychology/`:**
  - Audited 23 PDFs (`20` in `S:\psychology book` + `3` uploaded PDFs; excluded Haidt 8-pp. partial per instruction).
  - Added full structured notes (`book-06..book-15`) covering Sharot, Heath & Heath (*Power of Moments*), Zinsser, Storr, Pinker, Truby, Bruce Block, McKee, Aronson (*The Social Animal*), and 7 transparently flagged secondary Bookey guides, plus `book-inventory.md`, `book-inventory.csv`, and `book-reading-coverage.md` (4,704 PDF pages processed, 201 zero-text pages recovered via WinRT OCR).
  - Integrated 6 new academic papers (`paper-10..paper-15`: Hidi & Renninger 2006; Lang 2000/2006 LC4MP; Slater & Rouner 2002; Nabi & Green 2015; Appel & Richter 2007; Petty & Cacioppo 1986), bringing total verified paper analyses to **15**.
  - Executed and archived 3 live LOKKHOJ script tests (`research/human-psychology/script-tests/test-01..03.md`) and refined opening hook variety rules.

### Removed
- Removed `research/human-psychology/book-reading-notes/book-04-haidt-righteous-mind-partial.md` per user instruction excluding *The Righteous Mind*.
- Replaced 3 earlier reference filenames (`storytelling-and-transportation.md`, `memory-and-multimedia-load.md`, `communication-and-trust.md`) with the 12-module architecture.

---

## [1.0.0] — Initial Vault Release (2026-12-16)

### Added
- **Human Psychology Skill (`skills/human-psychology/`):** Created from scratch with valid `SKILL.md` and 5 modular reference files covering attention, curiosity gaps, storytelling & transportation, multimedia cognitive load, plain-language numeracy/trust, and ethical non-partisan engagement.
- **Psychology Research Library (`research/human-psychology/`):** Verified reading notes for 5 provided books (Kahneman full; Heath & Heath full accessible; Cialdini full; Haidt 8-pp. intro only; Gottschall 14-pp. partial Ch. 2 only) and all 9 specified academic papers (Mayer 2017 noted as abstract/paywalled), plus `research-reading-list.md`, `practical-principles.md`, and `source-register.csv`.
- **Content Creation Collection (`skills/content-creation/`):** Added `content-creation` collection router `SKILL.md` and preserved all 135 standalone specialist skills (including 106 `social-media-skills`, 16 `blender-*`, 7 `viral-*`, and 6 custom/LOKKHOJ skills).
- **Coding Collection (`skills/coding/`):** Added `coding` collection router `SKILL.md` and preserved all 33 specialist software engineering, architecture, debugging, test, database, Git, DevOps, and `ponytail*` skills.
- **Other / Security Collection (`skills/other/`):** Preserved all 85 specialized bug-bounty, recon, red-team, and smart-contract audit skills.
- **Local Plugins (`plugins/`):** Backed up non-marketplace `blender-skills`, `engineering-team`, and `ponytail`.
- **Manifests (`manifests/`):** Generated validated `skills-manifest.json`, `skills-manifest.csv`, `plugins-manifest.json`, `dependencies.json`, and `skill-classification.md` covering all 474 detected host instances plus `human-psychology`.
- **Portable Restoration System (`installers/`, `docs/`):** Implemented Windows PowerShell and macOS/Linux bootstrap & restore scripts with dry-run support, backup-before-overwrite, duplicate detection, SHA-256 verification, and manual-dependency reporting.
