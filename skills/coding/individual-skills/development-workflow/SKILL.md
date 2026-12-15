---
name: development-workflow
description: Standard 10-step software engineering workflow for complex development tasks in Antigravity. Guides understanding, planning, delegation, implementation, verification, security review, diff review, documentation, and reporting.
---

# Antigravity 10-Step Development Workflow

## Purpose
Enforce rigorous, predictable, high-discipline software engineering execution. Prevents unverified changes, premature coding, architectural drift, security oversights, and untested releases.

## Activation Triggers
- Any non-trivial feature development, refactoring, architectural update, or complex bug fix.
- User invokes `/plan` or requests a multi-step engineering task.
- Note: For simple 1-line typo fixes or minor text edits, use an appropriately lightweight path.

---

## The 10-Step Operational Protocol

### STEP 1 — UNDERSTAND
- Inspect relevant source code, configuration files, and existing interfaces.
- Verify directory structure and runtime requirements.
- Pin down the exact acceptance criteria and functional expectations.

### STEP 2 — EXPLORE
- If unfamiliar APIs, third-party libraries, or complex requirements are involved, delegate targeted, read-only research to the **Research Engineer** subagent.
- Collect official documentation references, API contracts, or deprecation notices.

### STEP 3 — PLAN
- Prepare a structured Implementation Plan artifact.
- Enumerate:
  - Exact files to be created or modified.
  - Dependencies affected.
  - Potential architectural risks and mitigations.
  - Concrete automated testing strategy.

### STEP 4 — REVIEW PLAN
- Evaluate the plan against project conventions with the **Principal Architect**.
- Check for unhandled edge cases, missing error boundaries, or potential data lock issues.
- Validate with the user if major technical decisions or trade-offs are involved.

### STEP 5 — IMPLEMENT
- Execute controlled, modular, and incremental code modifications.
- Preserve existing working code; never overwrite or silently remove functionality.
- Adhere strictly to the project's styling and type safety rules.

### STEP 6 — VERIFY
- Run automated unit and integration tests.
- Execute project type-checker (`npx tsc --noEmit` or equivalent).
- Run project linter and execute the production build (`npm run build`).

### STEP 7 — SECURITY REVIEW
- Invoke the **Security Auditor** or activate `security-audit`.
- Check for secret leakage, SQL injection, XSS, unvalidated inputs, and auth bypasses.

### STEP 8 — CODE REVIEW
- Inspect the complete git diff: `git diff`.
- Invoke the **Code Reviewer** or activate `code-review`.
- Verify cleanliness, lack of dead code, and adherence to atomic commit standards.

### STEP 9 — DOCUMENT
- Update project documentation (`README.md`, `docs/ARCHITECTURE.md`, `docs/DECISIONS.md`).
- If an architectural trade-off was made, record an Architecture Decision Record (ADR).

### STEP 10 — REPORT
Deliver a comprehensive completion report containing:
1. **What was implemented**: Clear, bulleted summary of features/fixes.
2. **Files changed**: Table of modified and created files with brief explanations.
3. **Important technical decisions**: Rationale and trade-offs.
4. **Tests executed**: Commands executed and concrete test results/evidence.
5. **Remaining issues**: Any deferred backlog items or known edge cases.
6. **Manual steps required**: Any user actions (environment variables, credential setup).
