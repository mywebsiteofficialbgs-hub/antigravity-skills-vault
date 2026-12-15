# Portability Guide (Any AI Agent / Any OS)

This skill directory requires **zero** hardcoded workspace paths, API keys, or external runtime dependencies.

## Installing into Other Agents
- **Claude Code / Open-Agent Skills:** Copy `lokkhoj-social-media-intelligence-growth/` into `.claude/skills/` or `~/.agents/skills/`.
- **Codex / Cursor / Custom Agents:** Copy into the workspace or global skills directory and ensure the agent reads `SKILL.md` first.

## Standalone Verification Checklist
1. All internal links in `SKILL.md` use relative paths (`references/`, `playbooks/`, `templates/`, `research/`, `repositories/`, `evaluations/`, `integrations/`).
2. Zero absolute machine paths (`C:\Users\...` or `/Users/...`), zero credentials, zero copyrighted book PDFs.
3. Works for non-LOKKHOJ brands simply by replacing the content-pillar taxonomy in `references/social-media-strategy.md`.
