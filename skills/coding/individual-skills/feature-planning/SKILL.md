---
name: feature-planning
description: Structured planning for new product features or enhancements. Breaks user stories into concrete file modifications, API contracts, database changes, tests, and incremental verification stages.
---

# Feature Planning Skill

## Purpose
Convert product feature requirements into an actionable, low-risk, step-by-step technical implementation roadmap before writing code. Prevents scope creep, unhandled edge cases, and unexpected regressions.

## Activation Triggers
- Starting development on a new feature or non-trivial enhancement.
- Requests: "plan feature X", "create implementation plan for Y", "how should we build Z".
- User provides a PRD, user story, or feature specification.

## Step-by-Step Procedure

1. **Requirements Decomposition & Scope Pinning**:
   - Parse requirements into acceptance criteria (Given / When / Then).
   - Identify in-scope functionality vs out-of-scope backlog items.
   - Clarify edge cases: empty states, offline behavior, permission denials, rate limits, invalid inputs.

2. **Impact Analysis & File Footprint Mapping**:
   - Enumerate existing files that require modification.
   - Enumerate new files to be created (components, routes, services, migrations, tests).
   - Check for shared utilities or types that might be affected, ensuring backward compatibility.

3. **Contract Definition**:
   - Define API contracts (endpoints, request/response schemas, validation rules).
   - Define UI state contracts (props, loading/error states, context providers).
   - Define database schema updates (tables, columns, indexes, constraints).

4. **Staging & Incremental Execution Plan**:
   - Stage 1: Data layer (migrations, models, repository functions).
   - Stage 2: Business domain & API layer (services, controllers, routes, validation).
   - Stage 3: Frontend presentation layer (hooks, components, styles, user feedback).
   - Stage 4: Test suites (unit tests, integration tests, E2E user flow).
   - Stage 5: Verification, linting, build check, and documentation.

5. **Risk Assessment & Mitigation**:
   - Identify points of failure: breaking database changes, third-party API rate limits, performance bottlenecks.
   - Establish rollback plan if feature deployment fails.

## Required Checks
- [ ] Every acceptance criterion maps to at least one automated test.
- [ ] No breaking changes to existing public APIs or database schemas.
- [ ] Required environment variables identified and documented.
- [ ] Estimated change size kept modular and reviewable.

## Expected Output
A Feature Implementation Plan artifact containing:
- Feature Summary & User Value.
- Acceptance Criteria Checklist.
- Concrete File Modification List (Path, Action: Create/Modify, Summary).
- Data Models & API Contracts.
- Step-by-Step Execution Sequence.
- Verification & Test Strategy.

## Common Failure Cases
- Beginning code edits before defining schema contracts.
- Neglecting to plan loading, empty, and error UI states.
- Big-bang execution: changing dozens of files simultaneously without intermediate testing.

## Security Considerations
- Validate authorization at every layer: ensure the feature verifies user permissions before performing operations.
- Avoid exposing internal database IDs or sensitive user attributes in feature responses.
