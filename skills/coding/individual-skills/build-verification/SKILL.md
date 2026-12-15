---
name: build-verification
description: End-to-end verification of project builds, type systems, compiler output, bundling, and artifact generation. Ensures zero build warnings, missing dependencies, or runtime bundling errors.
---

# Build Verification Skill

## Purpose
Perform definitive, end-to-end build verification across the project toolchain. Guarantees that code builds cleanly, types check without errors, assets bundle properly, and generated output is ready for staging and production deployment.

## Activation Triggers
- Prior to completing any significant task, feature implementation, or bug fix.
- User requests: "verify build", "run project build", "check for build errors", "test compilation".
- Pre-commit and pre-release gates.

## Step-by-Step Procedure

1. **Clean Workspace & Environment Pre-Flight**:
   - Check version control status: ensure working directory has no unexpected detached files.
   - Verify environment dependencies: ensure correct node, python, go, or rust versions are active.
   - Verify package manager lockfile consistency (`npm ls`, `pnpm check`, or lockfile integrity).

2. **Static Type Checking & Linting**:
   - Execute project type checker:
     - TypeScript: `npx tsc --noEmit` (or project-specific `tsconfig.app.json` / `tsconfig.json`).
     - Python: `mypy` or `pyright`.
     - Go: `go vet ./...`.
     - Rust: `cargo check`.
   - Execute linter:
     - `npm run lint` or `npx eslint .`.
   - Ensure all type errors, implicit `any`s, and linter warnings are completely resolved.

3. **Asset Compilation & Bundling Execution**:
   - Execute the project's production build command:
     - Next.js / Vite: `npm run build`.
     - Dart/Flutter: `flutter build web` or `flutter build appbundle`.
     - Cloudflare Worker: `npx wrangler deploy --dry-run`.
     - Docker: `docker build -t app:test .`.
   - Capture full compiler output and exit code.

4. **Output Artifact Inspection**:
   - Verify that output build directories exist and contain expected bundles (`dist/`, `build/`, `.next/`).
   - Inspect bundle asset sizes: ensure no single asset exceeds performance thresholds without code-splitting.
   - Check for missing environment variable warnings during static asset optimization.

5. **Dry-Run / Preview Execution (If Applicable)**:
   - Run the production build preview (`npm run preview` or test server).
   - Verify application starts cleanly without runtime crash on entry point initialization.

## Required Checks
- [ ] Build process exits with code 0.
- [ ] Zero TypeScript or compiler type errors.
- [ ] Zero unresolved import or missing module errors.
- [ ] Build artifacts generated in designated output directory.

## Expected Output
A Build Verification Report containing:
- Commands executed and exact execution durations.
- Exit codes and compiler output summary.
- Bundle asset summary (chunk count, total bundle size).
- Clean bill of health confirming project readiness.

## Common Failure Cases
- Claiming build passed without actually executing the build command in the terminal.
- Overlooking type errors by running `npm run build` when `build` script skips type checks (`next build` with ignoreBuildErrors). Always run `tsc --noEmit` separately.
- Missing environment variables that cause silent build failures or broken static pages.

## Security Considerations
- Verify that source maps do not expose proprietary internal code or secrets in public client-accessible bundles unless intended.
- Ensure build cache directories (`.cache/`, `.next/cache/`) do not leak into deployed images.
