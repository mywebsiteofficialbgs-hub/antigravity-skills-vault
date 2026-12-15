---
name: documentation-maintenance
description: Maintaining, updating, and synchronizing project documentation, READMEs, Architecture Decision Records (ADRs), API specifications, and system diagrams with actual source code state.
---

# Documentation Maintenance Skill

## Purpose
Ensure project documentation remains accurate, concise, discoverable, and synchronized with actual source code implementations. Eliminates stale setup instructions, broken links, outdated architecture diagrams, and tribal knowledge silos.

## Activation Triggers
- Completing a significant architectural change, new feature, or major refactoring.
- User requests: "update documentation", "document this feature", "create ADR for X", "update README", "generate system diagram".
- Onboarding new developers or updating setup runbooks.

## Step-by-Step Procedure

1. **Stale Documentation Audit**:
   - Inspect existing documentation roots (`README.md`, `docs/`, `CONTRIBUTING.md`, `ARCHITECTURE.md`).
   - Compare documented setup commands against active scripts in `package.json` or build files.
   - Flag deprecated instructions, invalid environment variable descriptions, or references to deleted files.

2. **README.md Synchronization**:
   - Ensure the root `README.md` provides:
     - Clear, 1-paragraph summary of project purpose and capabilities.
     - Prerequisites and supported runtime versions (Node.js, Docker, Python).
     - Step-by-step setup instructions (`git clone`, package install, environment variable configuration).
     - Local development server launch commands.
     - Testing and build commands.
     - Deployment overview.

3. **Architecture Decision Records (ADRs)**:
   - For major technical decisions (framework selection, database change, auth strategy), author a new ADR in `docs/adr/YYYYMMDD-title.md`.
   - Format:
     - **Title & Date**: Descriptive title and creation timestamp.
     - **Status**: Proposed / Accepted / Superseded.
     - **Context & Problem Statement**: What technical challenge required a decision?
     - **Options Considered**: Alternatives evaluated with pros and cons.
     - **Decision Outcome**: What was chosen and why.
     - **Consequences**: Positive, negative, and operational trade-offs.

4. **Visual Diagram Maintenance**:
   - Maintain visual clarity with valid Mermaid diagrams embedded directly in Markdown files.
   - Supported diagram types: `flowchart TD`/`LR`, `sequenceDiagram`, `stateDiagram-v2`, `erDiagram`, `classDiagram`.
   - Always quote node labels containing parentheses, brackets, or special characters.
   - Update diagrams whenever module boundaries, data flows, or component interactions evolve.

5. **API & Contract Documentation**:
   - Maintain OpenAPI/Swagger specifications or TypeScript type exports.
   - Ensure parameter descriptions, required flags, and return types match current controller implementations.
   - Provide realistic request and response payload examples.

6. **Verification of Documented Procedures**:
   - Test every documented command in a clean shell to guarantee it executes successfully as written.
   - Verify that all relative markdown links (`[link](./path/to/file.md)`) resolve to existing files.

## Required Checks
- [ ] Documented setup and run commands tested and working.
- [ ] No broken relative file links in markdown documents.
- [ ] Mermaid diagrams render without syntax errors.
- [ ] Secrets and credentials completely excluded from examples.

## Expected Output
- Synchronized, high-clarity documentation files (`README.md`, `docs/ARCHITECTURE.md`, `docs/ADR.md`).
- Accurate Mermaid architectural diagrams.
- Clean verification that all instructions reflect live code reality.

## Common Failure Cases
- Documenting hypothetical or aspirational features as if they are currently implemented.
- Creating enormous, sprawling documentation that is tedious to read and quickly becomes obsolete.
- Failing to update documentation when renaming files or refactoring APIs.

## Security Considerations
- Never put real production keys, passwords, customer emails, or private URLs in documentation examples. Use RFC-compliant dummy domains (`example.com`, `user@example.com`).
