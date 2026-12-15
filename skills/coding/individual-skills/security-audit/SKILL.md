---
name: security-audit
description: Comprehensive application security vulnerability scanning and code assessment. Covers OWASP Top 10, injection flaws, XSS, CSRF, SSRF, secret leakage, and dependency supply-chain risks.
---

# Security Audit Skill

## Purpose
Systematically scan and audit source code, configuration files, and dependencies for security vulnerabilities. Identifies attack vectors, assesses risk severity, and provides immediate, concrete remediation guidance.

## Activation Triggers
- Pre-release or pre-deployment security review.
- User requests: "audit security", "check for vulnerabilities", "find security flaws", "run OWASP check".
- Reviewing sensitive PRs involving payment processing, authentication, or external input handling.

## Step-by-Step Procedure

1. **Injection Vulnerability Analysis (SQLi, Command Injection, NoSQLi)**:
   - Check database queries: Ensure all queries use parameterized inputs or ORM prepared statements. Look for string concatenation or template literal interpolation into SQL strings (`db.query(`SELECT * FROM users WHERE id = '${id}'`)`).
   - Check command execution: Search for `child_process.exec()`, `eval()`, `system()`, or shell invocations with unsanitized user arguments.
   - Check NoSQL queries for operator injection (`$gt`, `$ne` in unvalidated JSON bodies).

2. **Cross-Site Scripting (XSS) & HTML Sanitization**:
   - Inspect frontend code for unescaped HTML injection (`dangerouslySetInnerHTML`, `v-html`, `innerHTML`).
   - Verify that any user-generated markdown or HTML is sanitized using DOMPurify with strict allowlists.
   - Check for Reflected XSS in server-rendered templates.

3. **Server-Side Request Forgery (SSRF) & Open Redirects**:
   - Inspect endpoints that fetch external URLs or webhooks based on user input.
   - Verify that target URLs are validated against strict whitelists and that requests to private IP ranges (`10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`, `127.0.0.1`, `169.254.169.254` cloud metadata) are blocked.

4. **Secret Leakage & Credential Exposure**:
   - Search for hardcoded secrets, private keys, API tokens (`AIza...`, `sk-proj-...`, `ghp_...`, `-----BEGIN PRIVATE KEY-----`).
   - Inspect `.gitignore` to ensure `.env`, `.env.local`, credentials files, and private keys are ignored.
   - Check git history for accidentally committed credentials (`git log -S "secret"`).

5. **Access Control & Insecure Direct Object References (IDOR)**:
   - Verify that resource lookup endpoints enforce ownership checks: does user A have permission to read/update resource B belonging to user C?
   - Verify role-based authorization guards on administrative routes.

6. **Dependency Supply Chain Vulnerability Scan**:
   - Run dependency vulnerability tools (`npm audit`, `pip-audit`, `cargo audit`).
   - Check for obsolete or unmaintained dependencies with known CVEs.

## Required Checks
- [ ] Zero SQL string concatenations with user input.
- [ ] No hardcoded secrets or API tokens in tracked files.
- [ ] All external URLs validated against private IP blocks before fetch.
- [ ] Strict object ownership checks enforced on all mutation routes.

## Expected Output
A Security Audit Assessment containing:
- **Executive Summary**: Overall security posture and risk profile.
- **Vulnerability Findings Table**: ID, Category, Severity (Critical, High, Medium, Low), Affected File/Line, Description.
- **Detailed Remediation**: Code diffs showing how to safely fix each finding.
- **Hardening Recommendations**: Suggested security headers (CSP, HSTS, X-Content-Type-Options) and dependencies.

## Common Failure Cases
- Relying on client-side regex or validation to stop malicious inputs.
- Allowing user-controlled input in redirect URLs (`res.redirect(req.query.url)`).
- Hardcoding secrets in source files with intentions to "remove before deployment".

## Security Considerations
- Read-only execution: do not run destructive penetration tests or write malicious payloads into production databases.
- Treat discovered credentials as compromised: advise immediate rotation and invalidation.
