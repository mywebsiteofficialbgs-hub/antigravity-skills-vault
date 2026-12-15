---
name: incident-investigation
description: Structured post-incident triage, outage forensics, timeline reconstruction, blast radius evaluation, blameless post-mortem authoring, and preventative action tracking.
---

# Incident Investigation Skill

## Purpose
Lead structured post-incident forensic investigations and author blameless post-mortems following outages, service degradations, or security incidents. Uncovers root systemic causes, documents timelines, and establishes durable preventative mechanisms.

## Activation Triggers
- Following a production outage, data incident, performance degradation, or security breach.
- User requests: "write incident post-mortem", "investigate production outage", "triage incident", "analyze service downtime".
- Preparing a post-incident review (PIR) for stakeholders.

## Step-by-Step Procedure

1. **Immediate Stabilization & Incident Scoping**:
   - Confirm current state: Is the incident currently resolved, mitigated, or actively ongoing?
   - If ongoing: prioritize immediate mitigation (rollback, traffic rerouting, scaling, rate limiting) over root cause analysis.
   - Establish communication channels and assign clear incident commander roles.

2. **Data & Forensic Evidence Gathering**:
   - Capture server logs, exception stack traces, APM latency graphs, and database connection metrics during the incident window.
   - Snapshot git commits, deployment events, configuration changes, or infrastructure modifications deployed immediately prior to the event.
   - Preserve affected database records or error state before automated cleanup runs.

3. **Chronological Timeline Reconstruction**:
   - Construct an exact, timestamped chronological timeline:
     - `T0`: Underlying trigger event (bad commit deployed, database lock acquired).
     - `T1`: Incident onset (error rate rises, latency spikes).
     - `T2`: Automated detection / alert fired.
     - `T3`: Engineering team acknowledged and responded.
     - `T4`: Mitigation applied (traffic rerouted, rollback completed).
     - `T5`: Full service recovery verified.

4. **Root Cause Analysis (The 5 Whys & Systemic Factors)**:
   - Apply the "5 Whys" methodology to look beyond human error:
     - Why did the service crash? (Out of memory error in worker).
     - Why out of memory? (Worker attempted to buffer a 2GB file in RAM).
     - Why was a 2GB file uploaded? (Client payload size limit was unbounded).
     - Why was it unbounded? (Default framework settings were not overridden in route config).
     - Why was it not caught in review/test? (Test suites only tested payloads < 10KB).
   - Evaluate contributing factors: tooling gaps, missing alerts, insufficient test coverage, architectural fragility.

5. **Blast Radius & Impact Quantification**:
   - Quantify customer impact: Number of affected users, failed transactions, error percentage, total downtime duration.
   - Assess data integrity: Was any data permanently lost, corrupted, or exposed?

6. **Author Blameless Post-Mortem & Action Items**:
   - Focus on systemic improvements, not individual blame.
   - Assign SMART action items (Specific, Measurable, Achievable, Relevant, Time-bound):
     - Preventative: Architectural changes or validation guards to make this failure class impossible.
     - Detective: Faster alerting, improved health checks, better telemetry dashboards.
     - Mitigative: Automated circuit breakers, instant rollback automation.

## Required Checks
- [ ] Complete chronological timeline with UTC timestamps.
- [ ] Root cause identified at the systemic/architectural level.
- [ ] Quantified customer and operational impact metrics.
- [ ] Assigned, concrete action items with clear owners.

## Expected Output
A Blameless Post-Mortem Document containing:
- Incident Summary & Impact Scorecard.
- Detailed Event Timeline.
- Root Cause Analysis & Contributing Factors.
- What Went Well / What Went Poorly / Where We Got Lucky.
- Prioritized Action Items (Preventative, Detective, Mitigative).

## Common Failure Cases
- Blaming an individual developer ("engineer forgot to add a check") instead of asking why the CI/test suite did not catch it.
- Skipping timeline construction and guessing when the failure began.
- Leaving action items vague ("improve testing") without specific code tasks and owners.

## Security Considerations
- Redact customer PII, session tokens, and passwords from logs and post-mortem exhibits.
- If data breach or credential leakage occurred, initiate formal incident disclosure procedures.
