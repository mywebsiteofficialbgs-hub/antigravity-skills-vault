---
name: systematic-debugging
description: Executes minimal, surgical bug fixes and regression remediation following root cause isolation. Ensures precise edits, zero collateral damage, and verified resolution.
---

# Systematic Debugging Skill

## Purpose
Apply precise, surgical fixes to verified bugs. Prevents code bloat, unintended side effects, and regressions by adhering to minimal-diff discipline and automated verification.

## Activation Triggers
- Applying a fix after root cause isolation has succeeded (following `bug-investigation`).
- User requests: "fix this error", "resolve the bug in X", "make this test pass".
- Hotfixing production issues safely.

## Step-by-Step Procedure

1. **Verify Baseline & Failing Test**:
   - Confirm the reproduction test fails cleanly before any code is modified.
   - Inspect `git status` to ensure working directory is clean.

2. **Formulate Minimal Surgical Intervention**:
   - Design the smallest code modification that completely eliminates the bug.
   - Avoid refactoring surrounding code, renaming variables, or reformatting unrelated lines in the same commit.
   - Ensure the fix handles boundary conditions (empty arrays, undefined, null, zero, special characters).

3. **Apply the Patch**:
   - Modify the target file(s) with surgical precision.
   - Maintain existing coding style, indentation, and conventions.
   - Add inline comments only if the fix works around a non-obvious runtime quirk or external bug.

4. **Execute Verification Test**:
   - Re-run the reproduction test. Confirm that it now passes completely.
   - Run the broader test suite for the affected module to ensure no existing tests broke.

5. **Regression & Boundary Verification**:
   - Test edge cases around the fix (e.g. boundary numbers, malformed payloads, timeout conditions).
   - Verify that performance is unaffected (no newly introduced tight loops or redundant allocations).

6. **Static Analysis & Build Verification**:
   - Run linter (`npm run lint`, `eslint`) and type checker (`npx tsc --noEmit`).
   - Run full project build (`npm run build`).

## Required Checks
- [ ] Reproduction test passes with the patch applied.
- [ ] Entire adjacent test suite passes with zero failures.
- [ ] Git diff contains ONLY lines directly related to the bug fix.
- [ ] Zero lint or type-check regressions.

## Expected Output
A Debugging Resolution Report containing:
- **Patch Summary**: What lines were changed and why.
- **Git Diff**: Exact diff of the minimal surgical fix.
- **Verification Evidence**: Output showing reproduction test now passing.
- **Regression Suite Results**: Confirmation of adjacent test suite passing.
- **Preventative Recommendations**: Suggested linter rules or types to prevent future reoccurrence.

## Common Failure Cases
- Expanding scope into a general refactoring during a bug fix.
- Introducing silent regressions by altering function return types or signatures.
- Assuming the fix works without running the reproduction test against it.

## Security Considerations
- Ensure the fix does not weaken authorization checks or bypass input sanitization.
- For cryptographic or authentication bug fixes, verify that timing attack protections remain intact.
