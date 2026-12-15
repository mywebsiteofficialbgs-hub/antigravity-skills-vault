---
name: architecture-planning
description: High-level architectural planning, system design, component boundaries, data flow modeling, and technology selection for major features or system overhauls.
---

# Architecture Planning Skill

## Purpose
Design durable, modular, maintainable, and scalable software architectures. Establish clear system boundaries, interface contracts, state flow, and data persistence strategies before writing implementation code.

## Activation Triggers
- Designing a new system, major subsystem, or significant architectural pivot.
- Requests: "plan system architecture", "design the architecture for X", "create system design document", "evaluate tech stack for Y".
- Resolving scalability, throughput, latency, or decoupling challenges.

## Step-by-Step Procedure

1. **Clarify Requirements & Operational Constraints**:
   - Extract Functional Requirements (FRs): user flows, core domain entities, operations.
   - Extract Non-Functional Requirements (NFRs): latency targets, read/write throughput, availability SLA, compliance/data privacy requirements.
   - Identify technical constraints: existing tech stack, hosting environment, budget, team skill set.

2. **Establish System Boundaries & Separation of Concerns**:
   - Decompose into cohesive layers: UI Layer -> Presentation/State -> API/Controller -> Domain/Business Logic -> Data Access/Storage.
   - Define inter-service or inter-module communication protocols (synchronous REST/gRPC/tRPC vs asynchronous event queues/pub-sub).
   - Enforce unidirectional data flow: avoid circular dependencies across modules.

3. **Data Architecture & Persistence Modeling**:
   - Choose data storage paradigm: Relational (PostgreSQL) vs Document (MongoDB) vs Key-Value (Redis) vs Object (S3).
   - Draft entity relationship models, primary/foreign keys, uniqueness constraints, and index strategy for high-frequency queries.
   - Plan data migration and schema evolution strategy.

4. **Security, Auth & Boundary Isolation**:
   - Design authentication (JWT, Session cookies, OAuth2, OIDC) and authorization model (RBAC, ABAC, Row-Level Security).
   - Enforce zero-trust perimeter: validate all incoming payloads using schema validators (Zod, Pydantic).
   - Plan secret management, encryption at rest, and TLS termination.

5. **Operational Resiliency & Observability**:
   - Design fault tolerance: timeouts, circuit breakers, retries with exponential backoff, rate limiting.
   - Plan telemetry: structured JSON logs, distributed trace IDs, health check endpoints (`/healthz`).
   - Define caching layers (CDN, Redis, browser caching) and cache invalidation policies.

6. **Author Architecture Decision Record (ADR)**:
   - Format: Context, Options Considered, Decision, Trade-offs, Consequences.
   - Include a Mermaid architecture diagram illustrating components and data flow.

## Required Checks
- [ ] No circular module dependencies in design.
- [ ] Clear single source of truth for critical domain state.
- [ ] Database queries avoid unindexed sequential table scans.
- [ ] Fallback and degradation strategies identified for external dependencies.

## Expected Output
An Architectural Blueprint document containing:
- Executive Summary & Goals.
- Mermaid System & Data Flow Diagram.
- Module Boundary Definitions & Interface Contracts.
- Data Storage & Schema Design.
- Security & Compliance Architecture.
- Architecture Decision Record (ADR).

## Common Failure Cases
- Over-engineering: introducing distributed microservices when a modular monolith is simpler and faster.
- Neglecting failure modes: assuming network calls, external APIs, or database writes never fail.
- Ignoring existing codebase patterns: imposing alien abstractions that clash with project norms.

## Security Considerations
- Ensure tenant data isolation is enforced at the database or query level, not solely in client-side code.
- Prevent SSRF in microservice communication: restrict egress from internal API nodes.
