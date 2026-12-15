---
name: database-migration
description: Safe, zero-downtime database schema migrations, rollback scripts, data backfills, lock avoidance, and migration verification for PostgreSQL, Supabase, Prisma, Drizzle, and Knex.
---

# Database Migration Skill

## Purpose
Execute safe, reproducible, zero-downtime database schema migrations. Prevents long table locks, connection pool exhaustion, data loss, and application downtime during schema evolution.

## Activation Triggers
- Adding, altering, or dropping tables, columns, constraints, or indexes.
- Requests: "create migration for X", "run database migration", "add column to Y safely", "generate rollback script".
- Executing data backfills or schema changes in production.

## Step-by-Step Procedure

1. **Pre-Migration Analysis & Lock Assessment**:
   - Check table size and query traffic before running schema changes.
   - Beware of operations that acquire exclusive table locks (`ACCESS EXCLUSIVE` in PostgreSQL):
     - Adding a column with a volatile default value on older Postgres versions.
     - Changing a column data type.
     - Creating an index without `CONCURRENTLY`.
     - Adding a foreign key constraint without `NOT VALID`.
   - Set lock timeouts (`SET lock_timeout = '2s';`) so migration fails quickly rather than queuing up queries and taking down production.

2. **Zero-Downtime Migration Patterns (Expand / Contract)**:
   - **Adding a Column**: Add column as nullable or with a constant default.
   - **Renaming a Column**:
     1. Expand: Add new column.
     2. Sync: Dual-write to both old and new columns via trigger or app code.
     3. Backfill: Copy data from old to new column in batched chunks.
     4. Switch: Update application code to read from new column.
     5. Contract: Drop old column and trigger in a future migration.
   - **Adding an Index**: Always use `CREATE INDEX CONCURRENTLY` in PostgreSQL to avoid blocking table writes (note: cannot run inside a multi-statement transaction).

3. **Author Migration & Rollback Scripts**:
   - Create timestamped migration file according to project tool (e.g. `migrations/20261105000000_add_user_status.sql`).
   - Write paired forward (`up`) and backward (`down`) scripts.
   - Ensure migration is idempotent (`IF NOT EXISTS`, `IF EXISTS`).

4. **Batched Data Backfills**:
   - Never run unbounded `UPDATE table SET new_col = expr;` on millions of rows at once.
   - Backfill in batches (e.g. 1,000–5,000 rows per batch) with small pauses to prevent replication lag and lock contention.

5. **Local & Staging Verification**:
   - Test migration execution against local database.
   - Test rollback script (`down`) to verify schema returns cleanly to prior state.
   - Re-run forward migration to ensure repeatability.

## Required Checks
- [ ] No `CREATE INDEX` without `CONCURRENTLY` on high-traffic tables.
- [ ] Migration is paired with a tested rollback script.
- [ ] Lock timeout configured to prevent queue congestion.
- [ ] Application code verified backward-compatible with pre- and post-migration schema.

## Expected Output
- Forward migration file (`up.sql`).
- Rollback migration file (`down.sql`).
- Step-by-step rollout plan (deployment order: migration first vs code first).
- Verification log demonstrating local execution and rollback success.

## Common Failure Cases
- Running `CREATE INDEX CONCURRENTLY` inside a transaction block (causes syntax error in PostgreSQL).
- Dropping a column that is still actively being read by currently deployed application containers.
- Omitting rollback scripts, making emergency recovery high-risk.

## Security Considerations
- Require explicit user confirmation before executing any migration against staging or production databases.
- Back up database metadata and verify recent snapshots before running schema alterations.
