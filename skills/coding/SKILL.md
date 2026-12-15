---
name: coding
description: Collection organizer and routing guide for all 33 software engineering and programming skills covering architecture planning, frontend and backend development, Python, JavaScript/TypeScript, APIs, databases, debugging, testing, code review, Git, security auditing, reverse engineering, and production deployment. Select only relevant specialist skills.
---

# Coding Skills Collection (`coding`)

This collection preserves all **33** software engineering, architecture, debugging, testing, and DevOps skills under `individual-skills/` in their original form, alongside references to local developer plugins (`plugins/ponytail`, `plugins/engineering-team`, `plugins/blender-skills`) and Antigravity Marketplace developer plugins (`firebase`, `flutter`, `chrome-devtools-plugin`, `android-cli-plugin`, `modern-web-guidance-plugin`).

---

## Selection Protocol (Selective Routing Only)

1. **Select only what the task demands** (typically 1–3 specialist skills in `individual-skills/<skill-name>/SKILL.md`).
2. **Preserve existing project architecture** and combine with **`ponytail`** principles whenever minimal complexity and readable diffs are desired.
3. **For dedicated penetration testing, bug-bounty hunting, or red-team assessments**, look also in `skills/other/individual-skills/` (`85` specialized offensive/AppSec/Web3 audit skills).

---

## Domain Routing Directory (All 33 Specialist Skills)

### 1. Planning, Architecture & Codebase Audits
- `architecture-planning` — system design, component boundaries, data flow modeling, tech selection
- `feature-planning` — breaking product requirements into concrete file edits, API/DB specs, and verification steps
- `project-audit` — full repo architecture, config health, and tech-debt assessment
- `dependency-audit` — outdated packages, security vulnerabilities, bundle bloat, license compliance, lockfiles

### 2. Frontend, UI & Responsive Design
- `frontend-development` — React, Next.js, Vue, Svelte UI components, state management, Core Web Vitals, accessibility
- `responsive-ui-review` — viewport, mobile touch, tablet, high-DPI, and layout fluidity audits

### 3. Backend, Languages & APIs
- `backend-development` — business logic, services, controllers, workers, middleware across **Python**, **Node.js (JS/TS)**, **Go**, and **Dart**
- `api-development` — REST, tRPC, GraphQL URL conventions, HTTP verbs, payload schemas, pagination, rate limiting, OpenAPI specs

### 4. Databases & Migrations
- `database-design` — PostgreSQL, Supabase, SQLite, MongoDB schema modeling, normalization, indexes
- `database-migration` — zero-downtime migrations, rollbacks, backfills, lock avoidance (Prisma, Drizzle, Knex, Supabase)

### 5. Debugging, Performance & Incident Response
- `bug-investigation` — forensic root-cause isolation of crashes, unhandled exceptions, and regressions before editing code
- `systematic-debugging` — surgical bug fixes with minimal blast radius and regression checks
- `incident-investigation` — outage triage, timeline reconstruction, blast radius, blameless post-mortems
- `performance-optimization` — Core Web Vitals, API latency, database query tuning, profiling, bundle size reduction
- `reverse-engineer-anything` — binary/Electron/JS/managed/packaged artifact decompilation and analysis (skip for ordinary source repos)

### 6. Code Review, Simplicity & Technical Debt (`ponytail*` + Refactoring)
- `code-review` — holistic PR, commit, and diff review (logic, security, performance, test coverage)
- `refactoring` — structural cleanup preserving external behavior
- `ponytail` — smallest complete working change (lazy senior dev mode)
- `ponytail-review` — change review checking connected code and over-engineering
- `ponytail-audit` — whole-repo audit for bugs, bloat, dead paths, security holes
- `ponytail-debt` — tracks `shortcut:` debt markers
- `ponytail-gain` / `ponytail-help` — Ponytail metrics & quick command guide

### 7. Testing, Builds & Continuous Improvement
- `test-generation` — unit, integration, and E2E suites (Pytest, Vitest, Jest, Go test, Playwright)
- `build-verification` — type checking, compilation, bundling, and artifact verification
- `continuous-improvement` — post-task retrospective, recurring error capture, verification refinement

### 8. Git, Documentation, Security & Deployment/DevOps
- `git-management` — atomic commits, conventional commits, safe branching, conflict resolution
- `documentation-maintenance` — syncing READMEs, ADRs, API specs, and diagrams with code
- `development-workflow` — 10-step end-to-end engineering workflow orchestrator
- `security-audit` — OWASP Top 10, injection flaws, XSS/CSRF/SSRF, secret hygiene, supply-chain assessment
- `authentication-review` — session integrity, JWT, OAuth2/OIDC, password hashing, MFA, authorization boundaries
- `deployment-checklist` — pre/post-deploy validation across Vercel, Cloudflare, Firebase, AWS, GCP
- `production-readiness` — availability, monitoring, rate limits, backups, disaster recovery before launch

---

## Companion Marketplace Plugins & Local Plugins
- **Local Backed-Up Plugins (`plugins/`):** `engineering-team`, `ponytail`, `blender-skills`
- **Marketplace Plugins (`manifests/plugins-manifest.json`):** `firebase`, `flutter`, `chrome-devtools-plugin`, `android-cli-plugin`, `google-antigravity-sdk`, `google-developer-knowledge`, `google_maps_platform`, `modern-web-guidance-plugin`, `zapier` (automation)
- **Specialized Security Collection (`skills/other/individual-skills/`):** 85 offensive AppSec, Web2/Web3, cloud IAM, and bug-bounty methodology skills.
