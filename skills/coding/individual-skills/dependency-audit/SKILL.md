---
name: dependency-audit
description: Comprehensive audit of project dependencies, outdated packages, security vulnerabilities, bundle bloat, licensing compliance, and lockfile integrity across npm, pnpm, pip, and cargo.
---

# Dependency Audit Skill

## Purpose
Inspect, analyze, and maintain external third-party dependencies. Identifies security vulnerabilities, outdated packages, redundant libraries, license risks, and bundle size bloat to ensure a lean, secure, and maintainable software supply chain.

## Activation Triggers
- Routine maintenance or pre-release dependency health checks.
- User requests: "audit dependencies", "check outdated packages", "fix npm audit vulnerabilities", "reduce dependency bloat".
- Adding a new external library to an existing project.

## Step-by-Step Procedure

1. **Dependency Inventory & Manifest Triage**:
   - Parse package manifests (`package.json`, `requirements.txt`, `Cargo.toml`, `go.mod`).
   - Categorize packages into:
     - Direct runtime dependencies (`dependencies`).
     - Development-only tooling (`devDependencies`).
     - Peer dependencies.
   - Count total package footprint and assess complexity.

2. **Security Vulnerability Scanning**:
   - Run native package manager security audits:
     - Node: `npm audit` or `pnpm audit`.
     - Python: `pip-audit` or `safety check`.
     - Rust: `cargo audit`.
   - Categorize CVE findings by severity (Critical, High, Moderate, Low).
   - Evaluate whether vulnerabilities are reachable in the application code or confined to unused dev tools.

3. **Outdated Package Inspection**:
   - Check available version upgrades: `npm outdated` or equivalent.
   - Distinguish semantic versioning impacts:
     - Patch updates (`1.0.0` -> `1.0.1`): Bug fixes, safe to apply immediately.
     - Minor updates (`1.0.0` -> `1.1.0`): Backward-compatible new features.
     - Major updates (`1.0.0` -> `2.0.0`): Breaking changes, requires changelog inspection and code migration.

4. **Bloat & Redundancy Detection**:
   - Identify redundant packages: e.g. having both `axios` and `fetch`, or `lodash`, `ramda`, and `underscore` concurrently.
   - Identify heavy packages that can be replaced by native standard library capabilities (e.g. `is-odd`, `left-pad`, `moment` -> native `Intl` / `date-fns`).
   - Inspect bundle impact using tools like `bundlephobia` or `vite-bundle-visualizer`.

5. **Lockfile Integrity & Verification**:
   - Ensure lockfile (`package-lock.json`, `pnpm-lock.yaml`, `bun.lock`) is synchronized with manifest.
   - Verify that package installation is strictly reproducible using clean install commands (`npm ci` rather than `npm install`).

6. **Controlled Remediations & Upgrades**:
   - Apply security patches: `npm audit fix` (avoid `--force` without manual verification of breaking changes).
   - For major version upgrades: upgrade one package at a time, review release notes, run full test suites, and verify builds before proceeding to the next.

## Required Checks
- [ ] Vulnerability audit run and findings triaged.
- [ ] Lockfile checked into version control.
- [ ] Application builds and passes all tests after any dependency upgrade.
- [ ] No licenses incompatible with project distribution (e.g. AGPL in proprietary commercial software).

## Expected Output
A Dependency Audit Report containing:
- Dependency Count & Category Breakdown.
- Vulnerability Scan Results (CVEs, Severities, Packages).
- Outdated Dependencies List with Recommended Upgrade Paths.
- Redundant / Deprecated Packages Recommended for Removal.
- Verification Log of passing tests following upgrades.

## Common Failure Cases
- Running `npm audit fix --force`, which can silently install breaking major versions and corrupt the codebase.
- Adding heavy third-party packages for simple utilities that require only 5 lines of native code.
- Failing to commit the updated lockfile alongside the manifest.

## Security Considerations
- Guard against typosquatting: verify exact package names, download statistics, and repository links before installing unfamiliar libraries.
- Check for post-install script execution risks (`npm install --ignore-scripts` where appropriate).
