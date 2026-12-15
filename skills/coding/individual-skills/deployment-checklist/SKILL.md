---
name: deployment-checklist
description: Pre-deployment and post-deployment validation checklist across cloud environments (Vercel, Cloudflare, Firebase, AWS, GCP). Covers database migrations, environment variables, DNS, and rollback procedures.
---

# Deployment Checklist Skill

## Purpose
Systematically execute pre-flight and post-flight operational checks for software deployments. Eliminates configuration drift, missing secrets, unrun database migrations, broken DNS routing, and lack of rollback readiness.

## Activation Triggers
- Preparing to deploy code to staging, preview, or production environments.
- User requests: "prepare deployment", "run deployment checklist", "deploy to production", "verify release readiness".
- After completing a release milestone.

## Step-by-Step Procedure

1. **Pre-Flight Code & Artifact Verification**:
   - Verify that git working tree is clean and points to the intended release commit/tag.
   - Confirm that all automated CI pipelines, unit tests, and integration tests have passed.
   - Run type checks and production builds locally (`npm run build`) to ensure zero packaging surprises.

2. **Database & Persistence Readiness**:
   - Check if database migrations are required.
   - Determine migration order:
     - Expand/Contract: Run backward-compatible schema migration BEFORE code deployment.
     - Destructive cleanup (dropping columns/tables): Run AFTER new code is fully deployed and verified.
   - Confirm verified database backup or point-in-time recovery (PITR) snapshot exists.

3. **Environment & Secret Configuration**:
   - Verify that all newly introduced environment variables are configured in the target deployment platform (Vercel project settings, Cloudflare Wrangler secrets, GCP Secret Manager, Firebase config).
   - Verify correct values: staging variables point to staging databases; production variables point to production databases.
   - Check that CORS settings and callback URLs include the production domain.

4. **Deployment Execution & Routing**:
   - Execute deployment via designated CI/CD pipeline or platform CLI (`vercel --prod`, `wrangler deploy`, `firebase deploy`, `gcloud run deploy`).
   - Verify that the deployment build succeeded on the hosting provider's build servers.
   - Confirm DNS and SSL certificates are active and valid.

5. **Post-Flight Smoke Testing & Health Checks**:
   - Hit application health check endpoint (`/healthz` or `/api/health`) and verify `200 OK`.
   - Smoke test primary user flows in production: login, data fetch, main feature transaction.
   - Inspect browser console for uncaught exceptions, CORS errors, or missing static chunks (404s).
   - Check live error telemetry (Sentry, CloudWatch, Datadog) for error rate spikes.

6. **Rollback Strategy Confirmation**:
   - Verify that instant rollback is accessible (e.g. instant traffic rollback in Vercel/Cloudflare, or previous Docker container tag in Cloud Run).
   - Document rollback trigger criteria (e.g. error rate > 1% or latency > 2s).

## Required Checks
- [ ] Database migrations applied and verified before dependent code runs.
- [ ] All environment secrets present and verified.
- [ ] Health check endpoint responds with 200 OK.
- [ ] Smoke tests pass on live production URL.

## Expected Output
A Deployment Checklist Record containing:
- Target Environment (Staging / Production).
- Deployment Version / Git Commit Hash.
- Completed Verification Stages (Build, Database, Config, Deploy, Smoke Test).
- Health & Monitoring Status.
- Rollback Command and Recovery Window.

## Common Failure Cases
- Deploying new code before applying required database migrations.
- Forgetting to add newly required environment variables to the cloud dashboard.
- Assuming deployment succeeded because the CLI command exited, without smoke testing the live URL.

## Security Considerations
- Require human confirmation before executing any production deployment.
- Never print or export production secret values in deployment logs or CI scripts.
