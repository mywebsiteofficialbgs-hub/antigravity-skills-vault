---
name: api-development
description: Design, implementation, and standardization of REST, tRPC, and GraphQL APIs. Covers URL conventions, HTTP verbs, status codes, payload schemas, pagination, rate limiting, and OpenAPI specs.
---

# API Development Skill

## Purpose
Design and build clean, predictable, resilient, and well-documented HTTP APIs. Enforces RESTful conventions, robust pagination, consistent error contracts, and contract-first schema design.

## Activation Triggers
- Designing or implementing new API endpoints.
- Requests: "create API endpoint for X", "design REST API for Y", "standardize API responses", "add pagination to Z".
- Writing OpenAPI/Swagger specs or API documentation.

## Step-by-Step Procedure

1. **Resource URI & Verb Standardization**:
   - Use plural nouns for resources: `/api/v1/users`, `/api/v1/orders/{id}/items`.
   - Use standard HTTP methods according to idempotency semantics:
     - `GET`: Safe & idempotent retrieval. No server-side mutations.
     - `POST`: Non-idempotent resource creation or complex operation execution.
     - `PUT`: Idempotent full replacement of a resource.
     - `PATCH`: Idempotent partial update of specific fields.
     - `DELETE`: Idempotent removal of a resource.
   - Avoid action verbs in URLs (use `POST /api/v1/orders/{id}/cancel` rather than `/api/v1/cancelOrder`).

2. **Standardized Response Envelope**:
   - For single resources: `{ "data": { ... } }`.
   - For lists/collections: `{ "data": [ ... ], "pagination": { "page": 1, "pageSize": 20, "totalItems": 150, "totalPages": 8 } }`.
   - For errors: `{ "error": { "code": "RESOURCE_NOT_FOUND", "message": "User with ID 42 was not found.", "details": [] } }`.

3. **Robust Pagination, Filtering, and Sorting**:
   - Implement offset-based (`?page=1&limit=20`) or keyset/cursor-based (`?cursor=eyJpZCI6NDJ9&limit=20`) pagination for unbounded collections. Keyset pagination is required for large or real-time tables.
   - Sanitize and whitelist filterable fields (`?status=active&category=electronics`).
   - Limit maximum `pageSize` to 100 to prevent denial-of-service via huge allocations.

4. **HTTP Status Code Discipline**:
   - `200 OK`: Successful read or update.
   - `201 Created`: Successful creation (include `Location` header or created object).
   - `204 No Content`: Successful deletion or action with no response body.
   - `400 Bad Request`: Schema validation failure or malformed payload.
   - `401 Unauthorized`: Missing or invalid authentication token.
   - `403 Forbidden`: Authenticated user lacks permission to access target resource.
   - `404 Not Found`: Target resource does not exist.
   - `409 Conflict`: Uniqueness constraint violation or version mismatch.
   - `429 Too Many Requests`: Rate limit exceeded (include `Retry-After` header).
   - `500 Internal Server Error`: Unhandled server exception.

5. **Versioning & Backward Compatibility**:
   - Version endpoints via URL prefix (`/api/v1/`) to avoid breaking existing clients.
   - Deprecate old fields gracefully before removal; never remove an active field in the same minor version.

6. **Contract Verification & Testing**:
   - Write automated API integration tests verifying response status, headers, and schemas for 2xx, 4xx, and 5xx conditions.

## Required Checks
- [ ] No `GET` requests mutating database state.
- [ ] Maximum page size enforced on all collection endpoints.
- [ ] Error responses follow the unified `{ error: { code, message } }` schema.
- [ ] Appropriate cache-control headers set (`Cache-Control: no-store` for private user data).

## Expected Output
- Clean route and controller implementation with input validation.
- OpenAPI/Swagger schema or TypeScript client contract.
- Integration tests validating all HTTP status code paths.

## Common Failure Cases
- Returning `200 OK` with an error message `{ "success": false, "error": "failed" }`. Always use correct HTTP status codes.
- Exposing internal database table column names directly to external clients.
- Allowing unbounded database queries without pagination.

## Security Considerations
- Enforce rate limiting (e.g., token bucket or sliding window via Redis) on public endpoints.
- Strip sensitive internal fields (password hashes, internal flags) before serializing responses.
