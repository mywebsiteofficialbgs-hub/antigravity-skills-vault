---
name: continuous-improvement
description: Continuous engineering improvement feedback loop. Evaluates completed tasks, identifies recurring errors or frictions, extracts reusable skills, updates project memory, and refines verification routines.
---

# Continuous Improvement Skill

## Purpose
Systematically review completed development cycles to refine engineering processes, eliminate friction, prevent recurring mistakes, capture reusable skills, and keep project documentation perpetually synchronized.

## Activation Triggers
- Following completion of a major milestone, complex debugging session, or multi-step feature implementation.
- User requests: "review what we learned", "improve our workflow", "capture lessons learned", "update project memory".
- When an agent or developer encounters repeated friction or missing procedural runbooks.

## Step-by-Step Procedure

1. **Cycle Retrospective & Friction Analysis**:
   - What went smoothly in this cycle?
   - What unexpected hurdles, build errors, or test failures occurred?
   - Were instructions ambiguous, leading to back-and-forth clarification turns?

2. **Error Pattern Isolation**:
   - Did the same type error, missing mock, or configuration oversight happen more than once?
   - Identify whether the root cause was:
     a) Missing context in `AGENTS.md`.
     b) Inadequate pre-flight verification in a skill.
     c) Missing validation in the safety gate hook.

3. **Knowledge Extraction & Project Memory Update**:
   - Update `docs/ARCHITECTURE.md` if components or interface contracts changed.
   - Record significant trade-offs in `docs/DECISIONS.md`.
   - Update `AGENTS.md` with newly discovered project constraints (e.g. specific node flags, port restrictions).

4. **Skill Harvesting**:
   - If a complex multi-step sequence was performed manually (e.g. setting up a specific test runner or deploying to a custom target), package it into a new reusable `SKILL.md` under `~/.gemini/config/skills/<name>/`.

5. **Pruning & De-duplication**:
   - Remove obsolete instructions, expired temporary workarounds, or duplicated rules.
   - Ensure instructions stay under the 24KB file limit and rules token budget.

6. **Safety Rule for Modifying Global Instructions**:
   - **CRITICAL**: Agents must NEVER autonomously rewrite global rules (`~/.gemini/config/AGENTS.md`) without explicitly presenting proposed diffs to the human user and obtaining direct approval.

## Required Checks
- [ ] Retrospective covers both successes and failure modes.
- [ ] Project documentation updated to reflect current reality.
- [ ] No unauthorized autonomous rewriting of global governance rules.

## Expected Output
A Continuous Improvement Retrospective containing:
- Friction Points Identified.
- Root Cause & Preventative Adjustments.
- Memory & Documentation Updates Made.
- Candidate Skills for Future Automation.
