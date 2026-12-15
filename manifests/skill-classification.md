# Skill Audit & Classification Methodology

This document records how every Antigravity skill detected on the host machine was audited, deduplicated, classified by actual instructions (`SKILL.md`), and backed up into the three primary collections plus the security/bug-bounty collection.

---

## 1. Audited Host Discovery Roots

All five skill/plugin installation roots on the machine were scanned (with `SKILL.md` frontmatter, body inspection, supporting files, lockfile provenance, and SHA-256 checksums recorded):

1. `~/.gemini/config/skills/` — **161** standalone skills (Antigravity primary global skill path).
2. `~/.agents/skills/` — **93** skills (**7** unique `viral-*` content-creation skills from `vyralcontent/content-skills`, **1** duplicate `reverse-engineer-anything` containing 4 `.rea.backup` files, and **85** bug-bounty/security/red-team skills).
3. `~/.claude/skills/` — **86** skills (**100% SHA-256 duplicates**: 85 identical copies of the `~/.agents/skills/` security skills + 1 identical copy of `motion-director`).
4. `~/.gemini/config/plugins/` — **16** plugin directories containing **118** plugin-bundled `SKILL.md` files:
   - **13 Antigravity Marketplace plugins** (`installedFrom` tracked in `config.json`) -> cataloged in `manifests/plugins-manifest.json` rather than duplicating vendor cache folders.
   - **3 non-marketplace local plugins** (`blender-skills`, `engineering-team`, `ponytail`) -> backed up intact under `plugins/`.
5. `~/.gemini/antigravity/builtin/skills/` — **16** Antigravity built-in system skills -> inventoried in `manifests/skills-manifest.*` and excluded from backup (automatically bundled with Antigravity releases).

**Total Detected Instances Across All 5 Roots:** `161 + 93 + 86 + 118 + 16 = 474`
**Plus Newly Built Skill in Vault:** `1` (`human-psychology`) -> **475** rows in `manifests/skills-manifest.json` & `.csv`.

---

## 2. Classification Results (Standalone Backed-Up Skills)

| Category | Collection Path | Count | Contents Summary |
|---|---|---|---|
| **Human Psychology and Behaviour** | `skills/human-psychology/` | **1** | Newly synthesized `human-psychology` skill built from the 5 provided psychology books (3 full, 2 partial) and 9 peer-reviewed research papers (`5` reference modules + research notes in `research/human-psychology/`). |
| **Content Creation** | `skills/content-creation/` | **135** + 1 collection `SKILL.md` | **106** MIT `social-media-skills/skills` + **16** Apache-2.0 `blender-*` 3D/product skills + **6** custom/LOKKHOJ production skills (`canva-documentary`, `lokkhoj-intelligence`, `lokkhoj-studio`, `motion-director`, `political-explainer-video`, `youtube-viral-clipper`) + **7** MIT `viral-*` skills recovered from `~/.agents/skills/`. |
| **Coding and Programming** | `skills/coding/` | **33** + 1 collection `SKILL.md` | **27** custom engineering/DevOps/architecture/debugging/test/database/security-audit skills + **6** MIT `ponytail*` skills (`ponytail`, `-audit`, `-debt`, `-gain`, `-help`, `-review`). |
| **Other / Unclassified (Security, Bug Bounty & Red-Team)** | `skills/other/` | **85** | Dedicated bug-bounty hunting (`hunt-*`), recon (`web2-recon`, `osint-methodology`), red-team (`apk-redteam-pipeline`, `ios-redteam-pipeline`, `cloud-iam-deep`, `okta-attack`, etc.), and smart-contract auditing (`web3-audit`, `meme-coin-audit`) from `~/.agents/skills/`. Placed in `skills/other/individual-skills/` to avoid cluttering general software-engineering selection while preserving 100% of skills safely. |
| **Total Standalone Skills Preserved** | `skills/*` | **254** (`+ 2` collection routers) | `1 + 135 + 33 + 85 = 254` unique standalone skills backed up with zero omissions. |

---

## 3. Cross-Category Relationships

- **`human-psychology` <-> Content Creation:** Directly informs `viral-hooks`, `storytelling-and-narrative`, `audience-research`, `writing-style-and-tone`, `caption-writer`, `lokkhoj-studio`, `lokkhoj-intelligence`, `political-explainer-video`, and `canva-documentary`.
- **Content Creation <-> Coding:** `blender-threejs-export`, `blender-blender-toolkit`, `lokkhoj-intelligence`, `political-explainer-video`, and `youtube-viral-clipper` include Python, WebGL/Three.js, or FFmpeg automation pipelines.
- **Coding <-> Other (Security / Bug Bounty):** `security-audit`, `authentication-review`, and `reverse-engineer-anything` sit in `coding/` as SDLC defensive skills, while the 85 specialized vulnerability-hunting skills sit in `other/`.

---

## 4. Deduplications & Exclusions Log

1. **Deduplicated (87 instances):** All **86** identical copies in `~/.claude/skills/` and the duplicate `reverse-engineer-anything` in `~/.agents/skills/` (whose 4 `.rea.backup` files were excluded).
2. **Ephemeral Virtualenv Excluded:** `lokkhoj-intelligence/.venv/` (4,072 files, ~49 MB) and 3 `__pycache__` files excluded via builder & `.gitignore`; dependency metadata documented in `manifests/dependencies.json`.
3. **Marketplace & Built-in Exclusions:** 13 Marketplace plugins tracked in `manifests/plugins-manifest.json` + `manifests/dependencies.json`; 16 Antigravity built-ins inventoried as system-bundled.
4. **Machine-Specific Sidecar Configs Excluded:** `youtube-auto-publisher/sidecar.json` and `extension-enablement.json` contain hard-coded local paths (`S:\clipping`, `/C:/Users/Harsh Singh/...`) and were excluded from portable backup.
