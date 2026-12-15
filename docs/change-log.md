# Change Log (`change-log.md`)

All notable updates to `antigravity-skills-vault` are recorded here.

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
