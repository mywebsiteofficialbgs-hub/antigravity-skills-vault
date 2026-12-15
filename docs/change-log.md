# Change Log (`change-log.md`)

All notable updates to `antigravity-skills-vault` are recorded here.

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
