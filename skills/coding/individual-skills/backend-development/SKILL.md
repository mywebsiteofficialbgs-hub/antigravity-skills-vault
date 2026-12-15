---
name: backend-development
description: Guidelines and patterns for implementing backend business logic, services, controllers, data access layers, background workers, and middleware across Node.js, Python, Go, and Dart.
---

# Backend Development Skill

## Purpose
Build robust, performant, secure, and maintainable backend services and server-side logic. Enforces clear separation of concerns, strong type validation, standardized error handling, and transactional integrity.

## Activation Triggers
- Implementing new backend services, routes, middleware, or background workers.
- Requests: "build backend service for X", "implement business logic for Y", "create middleware for Z", "refactor controller".
- Handling async jobs, message queues, or server-side workflows.

## Step-by-Step Procedure

1. **Layered Architecture Setup**:
   - Maintain strict separation of concerns:
     - **Controller/Route Layer**: Parses HTTP request, validates input, maps HTTP status codes.
     - **Service/Domain Layer**: Executes pure business logic, coordinates workflows, enforces domain rules.
     - **Data Access/Repository Layer**: Performs database queries, handles transactions, abstracts ORM/SQL.
   - Prohibit business logic leaks into route handlers or raw SQL queries inside UI/controller layers.

2. **Strict Boundary Validation**:
   - Validate every external payload (headers, query params, path params, request body) using runtime schema validators (Zod, Pydantic, Joi).
   - Reject unparseable or unexpected inputs immediately with `400 Bad Request` and structured validation errors.
   - Coerce and sanitize data types explicitly at the boundary.

3. **Authentication & Multi-Tenant Authorization**:
   - Extract and verify caller identity before service execution.
   - Enforce tenant isolation in every query: automatically scope by `tenant_id` or `user_id`.
   - Never trust client-supplied tenant or user IDs without matching server-side session claims.

4. **Structured Error Handling & Logging**:
   - Use custom application error classes (`AppError`, `NotFoundError`, `UnauthorizedError`, `ConflictError`).
   - Centralize error handling in global middleware:
     - Catch known operational errors and return standard JSON error envelopes (`{ error: { code, message, details } }`).
     - Catch unhandled programmer errors, log full stack trace securely, and return generic `500 Internal Server Error`.
   - Log events using structured JSON logs with context: `timestamp`, `level`, `requestId`, `userId`, `action`.

5. **Concurrency, Transactions & Integrity**:
   - Use database transactions (`BEGIN ... COMMIT`) for multi-step mutations to prevent partial state corruption.
   - Guard against race conditions using row-level locking (`SELECT ... FOR UPDATE`) or optimistic concurrency control (`version` checks).
   - Ensure external side effects (e.g. sending emails, charging credit cards) occur only after database transactions commit successfully.

6. **Automated Verification**:
   - Write integration tests executing real HTTP requests against test databases.
   - Run linter and type-checker to ensure zero defects.

## Required Checks
- [ ] Inputs validated with strict schemas before domain logic runs.
- [ ] Database mutations wrapped in atomic transactions where applicable.
- [ ] No unhandled promise rejections or uncaught exceptions.
- [ ] Standardized error responses and proper HTTP status codes.

## Expected Output
- Complete, type-safe backend service and controller code.
- Clean route registration with schema validation middleware.
- Passing integration tests verifying successful operations and failure edge cases.

## Common Failure Cases
- Catching errors with empty `catch (e) {}` blocks that swallow failures silently.
- Leaking stack traces or internal database errors to client responses in production.
- Forgetting to handle connection timeouts, database retries, or rate limiting.

## Security Considerations
- Prevent ReDoS (Regular Expression Denial of Service): avoid complex nested regexes on user input.
- Limit request payload sizes (`body-parser` limits) to prevent memory exhaustion attacks.
- Enforce CORS rules: allow only explicitly whitelisted origins.
