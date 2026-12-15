# Backup & Maintenance Guide (`backup-guide.md`)

Use this workflow whenever you install new Antigravity skills, update existing instructions, or retire unused skills so this private repository stays synchronized.

---

## 1. Adding a New Skill

1. Place the new skill folder into the appropriate collection under `individual-skills/`:
   - Content/media/writing/design -> `skills/content-creation/individual-skills/<skill-name>/`
   - Software engineering/architecture/DevOps -> `skills/coding/individual-skills/<skill-name>/`
   - Security/bug-bounty/red-team -> `skills/other/individual-skills/<skill-name>/`
2. Exclude ephemeral/local artifacts before staging (`node_modules/`, `.venv/`, `__pycache__/`, `.env`, API keys, `.rea.backup`).
3. Add the new skill's one-line description under the relevant heading in `skills/content-creation/SKILL.md` or `skills/coding/SKILL.md`.
4. Update `manifests/skills-manifest.json` and `manifests/skills-manifest.csv` (plus `manifests/dependencies.json` if new CLI/runtime tools are needed).

## 2. Updating an Existing Skill

1. Inspect upstream vs. local changes cleanly (`git diff`).
2. Copy the updated files (excluding `.venv` and secrets) into the vault directory.
3. Update its SHA-256 hash and file count in `manifests/skills-manifest.*`.

## 3. Removing an Unwanted Skill

1. Delete its directory from `skills/<collection>/individual-skills/<skill-name>/`.
2. Remove its entry from the collection organizer `SKILL.md` and note the removal in `docs/change-log.md`.

## 4. Secret Check, Versioning & Pushing Updates

```bash
git status
git diff --stat
# Check carefully that no tokens, .env, .venv, or PDFs are staged
git add -A
```
- Bump the semantic version in `VERSION` and record changes in `docs/change-log.md` (`PATCH` for minor skill fixes, `MINOR` for new skills, `MAJOR` for layout changes).
- Commit with Conventional Commits (`feat:`, `fix:`, `docs:`, `chore:`) and push:
```bash
git commit -m "chore(vault): update skills backup (v1.x.y)"
git push origin main
```

## 5. Rolling Back an Earlier Version

1. Inspect commit history: `git log --oneline -n 20`
2. Restore a specific skill or version from an older commit without rewriting history:
```bash
git checkout <commit-sha> -- skills/content-creation/individual-skills/<skill-name>
```
3. Run `restore-windows.ps1 -UpdateExisting` (or `.sh --update-existing`) to roll back your live Antigravity installation safely (previous files are backed up automatically before replacement).
