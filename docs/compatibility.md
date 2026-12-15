# Compatibility & Portability Notes (`compatibility.md`)

---

## 1. Antigravity Skill Discovery Conventions
- Antigravity discovers global user skills inside `<UserHome>/.gemini/config/skills/<skill-name>/SKILL.md` and workspace skills in `.agents/skills/<skill-name>/SKILL.md`.
- Accordingly, the vault keeps tidy collection subfolders inside Git (`skills/content-creation/individual-skills/...`), while the portable restoration scripts (`installers/restore-*`) install each collection organizer and every individual skill flat under `<UserHome>/.gemini/config/skills/<skill-name>/` so Antigravity indexes all skills automatically.

## 2. Cross-Platform Script Compatibility
- **Windows:** Requires PowerShell 5.1+ or PowerShell 7+, plus `git` on `PATH`. Uses `[Environment]::GetFolderPath("UserProfile")` — zero hard-coded user directories.
- **macOS / Linux:** Bash scripts use POSIX `find`, `cp -a`, and `sha256sum` / `shasum` / `python3` fallback. `.gitattributes` enforces `LF` line endings for `.sh` files so Windows edits never break UNIX execution.

## 3. Known Host-Specific Paths Inside Preserved Original Skills
Four custom content-creation skills preserve original `SKILL.md` or config instructions containing local paths or external studio references:
- `lokkhoj-studio` — references `LOKKHOJ-CREATIVE-STUDIO` and approved voice profiles (`Piper Pratham`, `VoxCPM2`).
- `political-explainer-video` — references `Political-Explainer-Studio`, Piper TTS, and FFmpeg.
- `youtube-viral-clipper` — references local `Clipsmith` installation path (`S:\clipping\clipsmith`) and local LLM/FFmpeg tooling.
- `canva-documentary` — relies on the `canva` Antigravity Marketplace plugin (`canva_canva` MCP).

Per the backup preservation requirement, original skill instructions were preserved intact; update or symlink your media studio folders on a new laptop and consult `manifests/dependencies.json`.

## 4. Machine-Specific Files Intentionally Excluded
- `lokkhoj-intelligence/.venv/` (4,072 Python virtualenv files; recreate locally if needed)
- `youtube-auto-publisher/sidecar.json` & `extension-enablement.json` (contain machine-local drive/user paths)
- `~/.claude/skills/` (86 exact duplicates) and duplicate `~/.agents/skills/reverse-engineer-anything` (4 `.rea.backup` files excluded)
- Complete PDF books and paywalled/bot-gated third-party source files
