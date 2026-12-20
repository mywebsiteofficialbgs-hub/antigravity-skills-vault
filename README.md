# Antigravity Skills Vault (`antigravity-skills-vault`)

Private, portable, version-controlled backup and restoration vault for my complete Antigravity AI skill library, including the research-backed **`human-psychology`** skill, **`content-creation`** collection (144 skills), **`coding`** collection (33 skills), **`other`** security/red-team collection (85 skills), and non-marketplace local plugins.

- **Visibility:** Private GitHub repository (`mywebsiteofficialbgs-hub/antigravity-skills-vault`)
- **Version:** `1.4.1` (see `VERSION` and `docs/change-log.md`)

---

## Inventory Snapshot

| Collection / Group | Count | Path in Vault |
|---|---:|---|
| **Human Psychology Skill** (`human-psychology`) | 1 | `skills/human-psychology/` |
| **Content Creation** (`content-creation` organizer + 144 individual skills) | 1 + 144 | `skills/content-creation/` |
| **Coding & Programming** (`coding` organizer + 33 individual skills) | 1 + 33 | `skills/coding/` |
| **Security, Bug Bounty & Red-Team** (individual skills preserved safely) | 85 | `skills/other/individual-skills/` |
| **Local Non-Marketplace Plugins** (`blender-skills`, `engineering-team`, `ponytail`) | 3 (22 bundled skills) | `plugins/` |
| **Marketplace Plugins** (reinstalled via Antigravity Plugins Manager) | 13 (96 bundled skills) | `manifests/plugins-manifest.json` |
| **Deduped Host Copies** (exact duplicates across `~/.claude/skills/` & `~/.agents/`) | 87 | Recorded in `manifests/skills-manifest.*` |
| **Antigravity Built-in Skills** (shipped with host runtime) | 16 | Recorded in `manifests/skills-manifest.*` |

---

## One-Command Restore on a New Laptop

1. Install **Git** and sign in to GitHub (`git` credential helper / GCM / SSH / GitHub CLI).
2. Clone this private repository and run the restoration script:

### Windows (PowerShell)
```powershell
git clone https://github.com/mywebsiteofficialbgs-hub/antigravity-skills-vault.git "$env:USERPROFILE\antigravity-skills-vault"
& "$env:USERPROFILE\antigravity-skills-vault\installers\restore-windows.ps1" -DryRun
# When ready to install:
& "$env:USERPROFILE\antigravity-skills-vault\installers\restore-windows.ps1"
```

### macOS / Linux
```bash
git clone https://github.com/mywebsiteofficialbgs-hub/antigravity-skills-vault.git "$HOME/antigravity-skills-vault"
bash "$HOME/antigravity-skills-vault/installers/restore-macos-linux.sh" --dry-run
# When ready to install:
bash "$HOME/antigravity-skills-vault/installers/restore-macos-linux.sh"
```

3. Restart or reload Antigravity, then sign in to any Marketplace plugins listed in `manifests/dependencies.json`.

---

## Repository Structure

- `skills/` — Organized `human-psychology`, `content-creation`, `coding`, and `other` collections
- `research/` — Book notes, 9 academic paper analyses, synthesis, and source register for `human-psychology`
- `manifests/` — Authoritative `skills-manifest.json`, `skills-manifest.csv`, `plugins-manifest.json`, `dependencies.json`, `skill-classification.md`
- `plugins/` — Backups of local non-marketplace plugins
- `installers/` — Windows PowerShell & macOS/Linux restore and bootstrap scripts
- `docs/` — Backup, restoration, catalog, compatibility, and changelog documentation
