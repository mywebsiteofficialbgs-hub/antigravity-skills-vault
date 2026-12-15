---
name: code-review
description: Rigorous, holistic review of pull requests, commits, and git diffs. Evaluates logic correctness, architectural compliance, security risks, performance regressions, test coverage, and code cleanliness.
---

# Code Review Skill

## Purpose
Perform disciplined, objective, and comprehensive code reviews on modified files and diffs. Catch bugs, edge case omissions, performance traps, anti-patterns, and architectural regressions before code merges into master/production branches.

## Activation Triggers
- Preparing a pull request or inspecting a git diff before commit.
- User requests: "review this code", "review git diff", "review my PR", "audit these changes".
- Conducting peer reviews of code changes.

## Step-by-Step Procedure

1. **Context & Scope Comprehension**:
   - Inspect the complete git diff: `git diff HEAD~1` or `git diff main...HEAD`.
   - Understand the intent: What problem does this change solve? What are the acceptance criteria?
   - Check change volume: Flag PRs with excessive scope or unrelated edits that should be decoupled.

2. **Logic Correctness & Edge Cases**:
   - Verify core algorithmic logic: Does the code fulfill the functional requirements under all valid inputs?
   - Look for common runtime bugs:
     - Null / undefined dereferences.
     - Off-by-one errors in loops or slicing.
     - Unhandled promise rejections, missing `await`, or unhandled error paths.
     - Unintended mutation of shared arguments or global objects.
     - Type co-ercion issues (`==` vs `===`).

3. **Architecture & Design Adherence**:
   - Does this code follow existing project architecture (layering, naming, folder structure)?
   - Are concerns separated cleanly? (e.g. no database queries directly inside React components or API route definitions).
   - Is there duplicated code that should be factored into a shared utility?
   - Was a new external library added where existing packages or standard libraries would suffice?

4. **Performance & Scalability**:
   - Check for N+1 queries, unindexed queries, or unbounded array operations.
   - Check for memory leaks (uncleaned event listeners, intervals, open connections).
   - In frontend: check for unnecessary re-renders, missing keys, or heavy blocking computations.

5. **Security & Data Safety**:
   - Verify inputs are validated and sanitized.
   - Ensure parameterized SQL queries are used.
   - Verify that permissions/authorization checks are preserved.
   - Ensure no secrets, tokens, or debug print statements are committed.

6. **Test Verification**:
   - Are new or modified features accompanied by corresponding tests?
   - Do tests assert meaningful behavior (avoiding "tautological tests" that assert mocked return values)?
   - Did the automated test suite and linter pass?

7. **Format & Categorize Findings**:
   - Structure findings into clear severity tiers:
     - **[Blocker]**: Definite bugs, security holes, data corruption, or breaking regressions that must be fixed before merge.
     - **[Warning]**: Edge cases, performance concerns, or violations of project standards.
     - **[Suggestion]**: Non-blocking improvements, minor stylistic suggestions, or future optimizations.
   - Provide concrete, copy-pasteable code examples for every recommendation.

## Required Checks
- [ ] Diff examined line-by-line in context of surrounding source files.
- [ ] Security, correctness, and performance verified.
- [ ] All comments are constructive, actionable, and specific.

## Expected Output
A Code Review Summary Report containing:
- **Review Verdict**: Approved / Changes Requested.
- **Summary of Changes**: High-level overview of what the PR accomplishes.
- **Categorized Findings**: Detailed items tagged with [Blocker], [Warning], or [Suggestion] including file, line numbers, issue description, and corrected code.
- **Positive Highlights**: Well-written aspects of the implementation.

## Common Failure Cases
- Reviewing only the diff lines without inspecting the surrounding file context and caller functions.
- Nitpicking formatting (let the linter/formatter handle that) while missing deep logic bugs or security holes.
- Approving changes without verifying whether automated tests ran and passed.

## Security Considerations
- Scrutinize all dependency version changes in lockfiles for potential typosquatting or compromised packages.
