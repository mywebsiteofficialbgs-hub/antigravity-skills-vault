---
name: database-design
description: Relational and NoSQL database modeling, entity relationship design, normalization, indexing strategies, primary/foreign key relationships, and performance optimization for PostgreSQL, Supabase, SQLite, and MongoDB.
---

# Database Design Skill

## Purpose
Design durable, normalized, high-performance database schemas. Establish appropriate table structures, column data types, constraints, and index topologies to guarantee ACID integrity and low-latency queries.

## Activation Triggers
- Creating schemas for new features or greenfield databases.
- Requests: "design database schema for X", "create entity relationship model", "optimize table layout", "plan indexes for Y".
- Resolving slow database queries, lock contention, or duplicate data anomalies.

## Step-by-Step Procedure

1. **Entity Identification & Relationship Mapping**:
   - Identify core domain entities, their attributes, and cardinality (1:1, 1:N, N:M).
   - Use junction/pivot tables with composite keys for N:M relationships.
   - Choose appropriate normalization level (typically 3rd Normal Form for OLTP; controlled denormalization only for heavy read bottlenecks).

2. **Data Type Selection & Constraints**:
   - Choose compact, specific data types:
     - Primary Keys: `BIGINT GENERATED ALWAYS AS IDENTITY` or `UUIDv7` (for distributed systems with temporal sorting).
     - Text: `TEXT` or `VARCHAR(n)` with reasonable limits. Avoid unbounded varchar where strict limits exist.
     - Dates: `TIMESTAMPTZ` (always timezone-aware UTC).
     - Financials: `NUMERIC(18, 4)` or integers in cents. Never use floating-point (`FLOAT`/`DOUBLE`) for currency.
     - Enums/Status: Native database enum or `VARCHAR` with `CHECK` constraints.
   - Enforce data integrity at the database level: `NOT NULL`, `UNIQUE`, `CHECK`, and `FOREIGN KEY ... ON DELETE RESTRICT/CASCADE`.

3. **Indexing Strategy**:
   - Automatically index all foreign key columns to avoid full table scans during joins and deletes.
   - Create B-tree indexes for equality (`=`) and range (`<`, `<=`, `>`, `>=`) queries.
   - Create composite multi-column indexes following the "equality first, range second" rule (`(tenant_id, status, created_at)`).
   - Use partial/conditional indexes (`WHERE status = 'pending'`) to keep index sizes small for skewed data.
   - Use GIN/GiST indexes for JSONB, array containment, or full-text search.

4. **Row-Level Security (RLS) & Multi-Tenancy**:
   - In Supabase/PostgreSQL multi-tenant environments, enable Row-Level Security on every public table: `ALTER TABLE ... ENABLE ROW LEVEL SECURITY;`.
   - Create policies restricting `SELECT`, `INSERT`, `UPDATE`, `DELETE` to the authenticated tenant/user (`auth.uid() = user_id`).

5. **Entity-Relationship Diagram (ERD) Authoring**:
   - Generate valid Mermaid ER diagrams illustrating entities, attributes, and relationships.

## Required Checks
- [ ] Every table has an explicit primary key.
- [ ] Foreign keys have matching indexes.
- [ ] No currency amounts stored as floating-point numbers.
- [ ] Appropriate timestamps included (`created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()`, `updated_at`).

## Expected Output
A Database Design Specification containing:
- Mermaid Entity-Relationship Diagram.
- Table definitions with complete column types, defaults, and constraints.
- Explicit index declarations and justification for each index.
- Row-Level Security policies (if applicable).

## Common Failure Cases
- Missing indexes on foreign key columns, causing table locks and slow joins.
- Over-indexing: adding an index for every column, causing severe write performance degradation.
- Using client-side validation alone without database-level constraints.

## Security Considerations
- Never store raw passwords or plain secrets in database columns; use bcrypt/argon2id hashes.
- Protect sensitive PII (emails, phone numbers, tax IDs) with column-level encryption or restricted access views.
