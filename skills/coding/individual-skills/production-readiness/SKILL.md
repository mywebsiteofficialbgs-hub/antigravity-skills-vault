---
name: production-readiness
description: Comprehensive operational readiness review before launching applications or major services into production. Evaluates availability, security, logging, monitoring, rate limits, backups, and disaster recovery.
---

# Production Readiness Skill

## Purpose
Systematically evaluate an application or service against production-grade operational, security, reliability, and observability benchmarks. Prevents production outages, unmonitored failures, data loss, and operational blind spots.

## Activation Triggers
- Preparing a new service, app, or major architecture for initial production launch.
- User requests: "is this production ready?", "production readiness review", "check operational readiness", "go-live checklist".
- Major architecture promotions from proof-of-concept/staging to production.

## Step-by-Step Procedure

1. **Security & Perimeter Hardening**:
   - Verify all authentication and authorization barriers are enforced.
   - Confirm HTTPS/TLS termination with modern ciphers and HSTS headers.
   - Enforce Content Security Policy (CSP), CORS allowlists, and Anti-CSRF mechanisms.
   - Confirm zero exposed debug endpoints (e.g. `/debug`, Swagger UI on public production, Django debug mode = False).
   - Ensure rate limiting is active on public authentication and search endpoints.

2. **Observability, Metrics & Telemetry**:
   - Structured JSON logging: logs include timestamps, log level, trace ID, user ID, and contextual metadata.
   - Error tracking & alerting: Sentry, Datadog, or CloudWatch integrated with active alert routing (Slack/PagerDuty).
   - Health checks: implement `/healthz` (liveness: process is running) and `/ready` (readiness: database and redis connections established).
   - Performance monitoring: APM metrics tracking p95/p99 latency, request throughput, and error rates.

3. **Data Integrity, Backups & Disaster Recovery**:
   - Verify automated daily/continuous database backups with Point-In-Time Recovery (PITR).
   - Test backup restoration: confirm a snapshot can be restored to an isolated database within the target RTO (Recovery Time Objective).
   - Verify database connection pooling (PgBouncer, Supabase pooler) to prevent connection exhaustion under traffic spikes.

4. **Scalability & Resiliency Under Load**:
   - Verify graceful degradation: timeouts and circuit breakers configured on all downstream external APIs.
   - Horizontal auto-scaling configured based on CPU/memory thresholds.
   - Static assets offloaded to Global CDN (Cloudflare, Vercel Edge, CloudFront).
   - Verify database query indexes to prevent table locks under concurrent load.

5. **Operational Runbooks & Incident Response**:
   - Rollback runbook documented: how to revert deployment in under 5 minutes.
   - Database restore runbook documented.
   - Emergency secret rotation procedure documented.

6. **Build & Release Pipeline Integrity**:
   - CI/CD pipeline enforces automated testing, linting, and security audits before deployment.
   - Artifacts tagged with immutable semantic versions or git commit SHAs.

## Required Checks
- [ ] Debug modes disabled in production configurations.
- [ ] Automated database backups confirmed active and tested.
- [ ] Centralized error logging and alerting operational.
- [ ] Instant rollback mechanism confirmed.

## Expected Output
A Production Readiness Scorecard containing:
- Pillar Ratings: Security, Reliability, Observability, Scalability, Disaster Recovery.
- Production Blockers (Must resolve before launch).
- Non-blocking Operational Recommendations.
- Final Go / No-Go Decision.

## Common Failure Cases
- Launching with default administrator passwords or test API credentials.
- Leaving database connection limits unconfigured, leading to crashing under load.
- Having no alerts configured, leaving the team unaware of production outages until reported by customers.

## Security Considerations
- Require senior engineer / architect sign-off on the readiness checklist before public DNS cutover.
