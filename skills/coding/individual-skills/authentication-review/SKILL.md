---
name: authentication-review
description: Auditing and hardening authentication mechanisms, session management, JWT handling, OAuth2/OIDC flows, password hashing, MFA, and authorization boundary enforcement.
---

# Authentication Review Skill

## Purpose
Audit, evaluate, and harden application authentication and session lifecycle management. Identifies vulnerabilities in token verification, session storage, OAuth implementations, password policies, and tenant boundary enforcement.

## Activation Triggers
- Implementing or modifying user login, signup, token issuance, or password reset flows.
- Requests: "review authentication security", "check JWT implementation", "audit OAuth flow", "verify session security".
- Security reviews of auth-related pull requests.

## Step-by-Step Procedure

1. **Authentication Mechanism Triage**:
   - Determine auth strategy: Session cookies (stateful) vs JWT tokens (stateless) vs third-party provider (Supabase Auth, Firebase Auth, Auth0, Clerk, Cognito).
   - Identify token lifetimes: Access tokens (short-lived: 15–60 minutes) vs Refresh tokens (longer-lived: 7–30 days with rotation).

2. **Session & Cookie Security Audit**:
   - Verify cookie flags:
     - `HttpOnly`: Prevents client-side JavaScript access (mitigates XSS token theft).
     - `Secure`: Ensures cookies are transmitted only over HTTPS.
     - `SameSite`: Set to `Lax` (standard) or `Strict` to prevent Cross-Site Request Forgery (CSRF).
   - Check session invalidation: Verify that logging out explicitly revokes the session on the server and invalidates refresh tokens.

3. **JWT Implementation Verification**:
   - Check signature algorithm: Ensure algorithm is explicitly verified on the server (reject `alg: "none"` or algorithm switching between HMAC and RSA).
   - Verify claims: Inspect validation for `exp` (expiration), `nbf` (not before), `iss` (issuer), and `aud` (audience).
   - Secret key strength: Verify HMAC secret is at least 256 bits of high entropy, stored securely in environment variables, and never committed to source code.

4. **Password Hashing & Credential Handling**:
   - Verify password hashing uses modern, adaptive algorithms: Argon2id, bcrypt (work factor >= 12), or PBKDF2 with SHA-256 (>= 600,000 iterations). Never use MD5, SHA-1, or plain SHA-256.
   - Verify rate limiting and account lockout/exponential backoff on login and password reset endpoints to thwart brute-force attacks.

5. **OAuth2 & Social Login Verification**:
   - Verify `state` parameter usage in OAuth authorization redirects to prevent CSRF in OAuth handshakes.
   - Verify PKCE (Proof Key for Code Exchange) is enforced for public/SPA clients.
   - Verify that account linking securely checks email verification status before merging identities.

6. **Authorization & Tenant Isolation Verification**:
   - Ensure the server validates that the authenticated subject has rights to the requested tenant (`user.tenant_id === resource.tenant_id`).
   - Check for Insecure Direct Object References (IDOR): never allow a user to modify another user's record by guessing an ID.

## Required Checks
- [ ] Cookies have `HttpOnly`, `Secure`, and `SameSite` enabled.
- [ ] JWT tokens have explicit expiration checks and strong signature keys.
- [ ] Passwords hashed with Argon2id or bcrypt.
- [ ] Multi-tenant isolation verified on all mutation endpoints.

## Expected Output
An Authentication Security Audit Report containing:
- Auth Architecture Summary & Token Flow.
- Checklist of Security Headers & Cookie Flags.
- Identified Vulnerabilities (categorized by Critical, High, Medium, Low).
- Concrete remediation patches and code snippets.

## Common Failure Cases
- Storing unencrypted access tokens or JWTs in browser `localStorage`.
- Verifying JWTs without specifying allowed algorithms, enabling algorithm substitution attacks.
- Allowing password reset tokens to remain valid indefinitely or after single use.

## Security Considerations
- Never log raw passwords, authorization headers, or session tokens in application logs.
- Enforce Multi-Factor Authentication (MFA) for administrative or privileged roles.
