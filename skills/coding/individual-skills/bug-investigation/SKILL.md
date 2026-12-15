---
name: bug-investigation
description: Deep triage and forensic investigation of bugs, unhandled exceptions, crashes, unexpected behaviors, and regressions. Isolates root cause before touching application code.
---

# Bug Investigation Skill

## Purpose
Perform systematic forensic investigation on software bugs, runtime crashes, and anomalies. Isolate the exact root cause with evidence, eliminating guesswork and preventing reckless trial-and-error code changes.

## Activation Triggers
- User reports an error, unexpected output, crash, or broken feature.
- Requests: "investigate this bug", "why is X failing", "triage this error log", "diagnose why Y happens".
- Continuous integration or automated test failures.

## Step-by-Step Procedure

1. **Information Gathering & Symptom Capture**:
   - Collect exact error messages, stack traces, HTTP status codes, and environment details.
   - Determine timeline: When did it start? Was there a recent commit, dependency upgrade, or deployment?
   - Identify affected user personas, browsers, or input payloads.

2. **Reproduction in Isolation**:
   - Reproduce the failure deterministically with the minimal possible set of inputs or steps.
   - Write or locate an automated test that mirrors the failure conditions.
   - Confirm the test fails consistently in the current environment with the exact expected error.

3. **Call Stack & Trace Analysis**:
   - Trace backwards from the point of failure (throw site / null access) to the origin of corrupted state.
   - Inspect variable state, arguments passed across function boundaries, and asynchronous execution order.
   - Check for race conditions, unawaited promises, stale closures, or mutation of shared state.

4. **Environmental & Dependency Cross-Checking**:
   - Check if runtime behavior differs between development and production (e.g. Node vs browser, SSR vs client).
   - Check environment variables and configuration files for misconfigurations.
   - Inspect recent git changes (`git log -p`, `git blame`) on the failing code path.

5. **Root Cause Formulation & Proof**:
   - Formulate a precise hypothesis explaining:
     a) Why the bug occurred.
     b) Why it was not caught earlier.
     c) Why the proposed fix addresses the root cause rather than merely masking the symptom.
   - Prove the hypothesis by testing against edge cases.

## Required Checks
- [ ] Bug is deterministically reproduced with minimal reproducible steps.
- [ ] Root cause identified at the foundational level, not just the surface error message.
- [ ] Unrelated parts of the system confirmed unaffected.

## Expected Output
A Root Cause Analysis (RCA) Summary containing:
- **Observed Behavior**: What actually happened vs what was expected.
- **Reproduction Steps**: Exact minimal sequence or failing test code.
- **Root Cause Explanation**: Underlying mechanism, code path, or faulty assumption.
- **Blast Radius**: Affected features, users, or datasets.
- **Recommended Remediation Strategy**: Surgical fix approach with verification criteria.

## Common Failure Cases
- "Fixing" an error by wrapping code in `try/catch` or adding `?.` without understanding why the value was null.
- Changing multiple variables simultaneously, making it impossible to identify which change fixed the bug.
- Modifying production code before establishing a reliable reproduction method.

## Security Considerations
- Sanitize error logs: do not print user passwords, auth headers, or PII when logging investigation findings.
- Verify whether the bug represents a security vulnerability (e.g., auth bypass or denial of service).
