---
name: refactoring
description: Systematic code refactoring to improve readability, maintainability, modularity, and reduce technical debt while preserving external behavior and verifying zero functional regressions.
---

# Refactoring Skill

## Purpose
Systematically improve internal code structure, eliminate code smells, enhance modularity, and reduce cognitive complexity while strictly preserving all existing external behavior. Guarantees zero regressions through safety harnesses and test verification.

## Activation Triggers
- Code smells, excessive complexity, duplicated logic, or sprawling functions.
- User requests: "refactor this module", "clean up this code", "extract shared utility", "simplify complex function".
- Preparing code for a new feature by improving underlying design first.

## Step-by-Step Procedure

1. **Establish Safety Harness (Test First)**:
   - Verify that automated tests exist covering all observable behavior of the code to be refactored.
   - If tests are missing or insufficient: write characterization tests (unit/integration) capturing current behavior BEFORE touching the implementation.
   - Confirm all tests pass cleanly to establish the working baseline.

2. **Identify Code Smells & Refactoring Goals**:
   - Long functions (> 50 lines doing multiple disparate things).
   - Large classes/modules with too many responsibilities (SRP violation).
   - Duplicated logic across multiple files.
   - Deeply nested conditional structures (`if-else` staircases).
   - Long parameter lists (> 4 arguments -> convert to options object/interface).
   - Primitive obsession: using raw strings/numbers instead of typed domain models.

3. **Select & Apply Proven Refactoring Patterns**:
   - **Extract Function / Component**: Isolate cohesive sub-blocks into well-named, single-purpose functions.
   - **Replace Conditional with Polymorphism or Strategy Pattern**: Eliminate brittle switch statements.
   - **Introduce Parameter Object**: Group related arguments into structured interfaces.
   - **Decompose Conditional**: Replace complex boolean expressions with descriptive predicate functions (`isEligibleForDiscount(user)`).
   - **Rename Symbol**: Replace ambiguous names (`d`, `temp`, `handleData`) with clear, intent-revealing identifiers (`deliveryDate`, `customerProfile`).

4. **Execute in Small, Atomic Increments**:
   - Apply one refactoring transformation at a time.
   - Re-run the test suite immediately after each micro-step.
   - If tests fail, revert the single change immediately and diagnose why.
   - Keep git commits atomic to enable clean rollbacks if necessary.

5. **Static Analysis & Type Verification**:
   - Run type checks (`npx tsc --noEmit`) to verify that no public signatures or return types were broken.
   - Run linter (`npm run lint`) to maintain clean style.

6. **Diff & Regressions Review**:
   - Review git diff: verify that only internal structure changed and no external behavior was altered or deleted.
   - Run full project build (`npm run build`).

## Required Checks
- [ ] Baseline tests pass before starting.
- [ ] Tests pass after every individual transformation.
- [ ] External API signatures and return contracts remain 100% backward-compatible.
- [ ] Zero lint, type, or build warnings.

## Expected Output
A Refactoring Summary Report containing:
- Target Module & Code Smells Addressed.
- Refactoring Patterns Applied.
- Before vs After Code Comparison.
- Verification Evidence showing passing test suite.

## Common Failure Cases
- Combining refactoring with new feature additions or bug fixes in the same commit.
- Changing function behavior or public API contracts during a refactor.
- Refactoring without an automated test harness to catch regressions.

## Security Considerations
- Verify that refactoring does not accidentally bypass validation middleware or authorization checks.
