---
name: project-audit
description: Comprehensive codebase and project architecture audit. Use when starting work on an existing codebase, evaluating technical debt, inspecting directory structure, tech stack, dependencies, and configuration health.
---

# Project Audit Skill

## Purpose
Systematically inspect and evaluate an entire software repository to establish an authoritative baseline of its architecture, tech stack, dependencies, test coverage, security posture, and code health.

## Activation Triggers
- First-time onboarding onto an existing codebase.
- User requests: "audit this project", "review repository structure", "assess technical debt", "analyze this repo".
- Before major cross-cutting refactoring or re-architecting initiatives.

## Step-by-Step Procedure

1. **Workspace & Toolchain Reconnaissance**:
   - Inspect project root directory for configuration files (`package.json`, `tsconfig.json`, `Cargo.toml`, `go.mod`, `pyproject.toml`, `pubspec.yaml`, `Dockerfile`, `.env.example`).
   - Identify active language, runtime versions (`.nvmrc`, `.node-version`), and package manager (`npm`, `pnpm`, `yarn`, `bun`).
   - Check version control status (`git status`, active branch, recent commit history).

2. **Architecture & Module Mapping**:
   - Map entry points (e.g. `src/main.tsx`, `src/index.ts`, `app/page.tsx`, `api/server.ts`).
   - Identify layer separation: presentation/UI, business logic/services, database/ORM, external API clients, middleware, background workers.
   - Detect framework conventions (Next.js App/Pages router, Vite SPA, NestJS, Express, FastAPI, Django).

3. **Dependency Health Check**:
   - Scan direct vs development dependencies. Check for bloated, redundant, or deprecated libraries.
   - Verify lockfile consistency (`package-lock.json`, `pnpm-lock.yaml`, `bun.lock`).
   - Check for license compliance and known vulnerable packages (`npm audit --production` or equivalent).

4. **Code Quality & Consistency Review**:
   - Locate linter and formatter configurations (`eslint.config.js`, `.prettierrc`, `ruff.toml`).
   - Run type checks (`npx tsc --noEmit`) to verify clean type definitions.
   - Inspect error handling patterns, logging consistency, and presence of dead/commented-out code.

5. **Test Suite & Coverage Inspection**:
   - Discover test frameworks (`vitest`, `jest`, `playwright`, `pytest`).
   - Check test distribution across unit, integration, and end-to-end tests.
   - Run test suite in dry-run/quiet mode to verify pass/fail baseline.

6. **Environment & Secrets Hygiene**:
   - Ensure `.env` files are ignored in `.gitignore`.
   - Verify `.env.example` provides complete documentation of all required variables without containing live secrets.

## Required Checks
- [ ] Language server and build toolchains match installed dependencies.
- [ ] No uncommitted unstaged modifications are overwritten.
- [ ] Dependency count is cataloged and outdated packages flagged.
- [ ] Build and type-checking commands run without blocking errors.

## Expected Output
A structured Markdown report containing:
- **System Overview**: Primary stack, architecture pattern, runtime requirements.
- **Key Modules & Entry Points**: Directory breakdown and responsibilities.
- **Health Ratings**: Security, dependency freshness, test coverage, code quality.
- **Critical Findings**: Blocking issues, missing configurations, deprecated APIs.
- **Recommended Action Items**: Prioritized low-hanging fruit vs long-term improvements.

## Common Failure Cases
- Running destructive clean commands (`git clean -fd`) during audit. Never execute destructive cleanup.
- Scanning `node_modules`, `.git`, or build outputs (`dist/`, `build/`). Always exclude generated directories.
- Assuming outdated documentation or README matches the actual code state. Always verify against source.

## Security Considerations
- Never print live API tokens, passwords, or private keys found in files to terminal logs or artifacts.
- Immediately flag exposed credentials or private keys in tracked files as Critical vulnerabilities.
