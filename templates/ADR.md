# ADR-NNN: short title here (sentence case)

## Status

Proposed

*(Replace with one of: Proposed, Accepted, Deprecated, Superseded by ADR-NNN)*

---

## Context

Describe the forces at play. What is the problem? What constraints exist? Why does this decision need to be made now, rather than deferred or avoided?

This section should be written from the perspective of someone who was not in the room when the decision was made. It should describe the situation as it was at the time of the decision, including any external pressures (deadlines, regulatory requirements, team size, existing infrastructure) that shaped the available options.

The context section is deliberately neutral. It does not advocate for any option. It sets the stage so that the decision section reads as a logical response to the forces described here.

---

## Decision

State the choice that was made, in plain language. One or two sentences for the decision itself, followed by enough elaboration to explain *how* the decision is implemented in practice.

Do not justify the decision here by comparing it to alternatives - that belongs in "Alternatives considered." This section answers "what did we decide?" not "why is this better than X?"

---

## Consequences

### Positive

- List the benefits and advantages that this decision produces.
- Be specific: "reduces median deploy time from 12 minutes to 3 minutes" is more useful than "improves deployment speed."

### Negative

- List the costs, risks, or constraints that this decision introduces.
- Include operational costs (on-call complexity, monitoring requirements) alongside technical costs.

### Neutral

- List the changes that are neither clearly positive nor negative but are worth noting (e.g., "teams must learn a new toolchain," "this changes the on-call runbook for X but not its difficulty").

---

## Alternatives considered

For each rejected option, include a brief description of what it is and why it was not chosen. The "why not" should be honest about trade-offs, not a dismissal.

**Option A: [name]**
Description. Why not: ...

**Option B: [name]**
Description. Why not: ...

**Option C: [name]**
Description. Why not: ...

---

## Date

YYYY-MM-DD

---

## Authors

- Name or handle
- Name or handle

---

---

## Example: ADR-001: use PostgreSQL for primary datastore

## Status

Accepted

---

## Context

The team is building a multi-tenant SaaS application that needs to store structured relational data (users, organizations, resources, audit events) with strong consistency guarantees. At the time of this decision, the team consists of four engineers, all of whom have prior experience with relational databases. The expected initial scale is up to 50 tenants and 500 concurrent users, growing to an estimated 500 tenants over 18 months.

Several decisions about the product shape are relevant here. The product requires complex multi-table queries with joins (e.g., fetching a user's activity across multiple resource types with filters). The audit log requirement demands that every write operation produce an immutable record with referential integrity. Row-level security is a candidate mechanism for tenant isolation, which is a native feature in some relational databases.

The team evaluated this decision in the context of a 12-week MVP timeline. The infrastructure budget for year one is modest, which rules out managed services with premium pricing at scale. The team has no dedicated database administrator, so operational simplicity is a significant factor.

---

## Decision

We will use PostgreSQL (version 15 or later) as the primary datastore for all application data. PostgreSQL will be deployed as a managed instance on the chosen cloud provider (AWS RDS or equivalent). All schema changes will be managed through versioned migration files using a migration tool compatible with the selected application framework.

Row-level security (RLS) policies will be used to enforce tenant isolation at the database layer, in addition to application-layer checks. This provides defense in depth for the most critical security boundary in the system.

---

## Consequences

### Positive

- Strong ACID guarantees eliminate a class of consistency bugs common in eventually-consistent stores.
- Native JSON/JSONB support allows semi-structured data to coexist with relational data without a separate document store.
- Row-level security policies provide a hard enforcement layer for tenant isolation that application bugs cannot bypass.
- All four engineers are productive from day one - no new database technology to learn.
- Rich ecosystem of tooling: query analyzers, migration frameworks, monitoring integrations, backup solutions.

### Negative

- Vertical scaling has a ceiling; at very high write throughput, sharding or a different architecture will be required. This is not a concern at MVP scale but will need revisiting beyond 10,000 concurrent users.
- Schema migrations on large tables require careful planning (e.g., adding a non-nullable column to a table with millions of rows can cause downtime without tooling like `pg_repack` or a multi-step migration strategy).
- Managed RDS costs are higher than a self-hosted instance; accepted as the cost of reduced operational burden.

### Neutral

- The team must adopt a consistent migration tool and conventions. This is necessary regardless of the database chosen.
- Backup and point-in-time recovery configuration is handled by the managed service, but the team must document the recovery procedure and test it at least once per quarter.

---

## Alternatives considered

**Option A: MySQL / MariaDB**
Well-understood relational database with similar capabilities. Why not: PostgreSQL has superior support for advanced data types (JSONB, arrays, custom types), more mature RLS support, and better behavior with complex queries involving window functions and CTEs. The team's existing experience is predominantly with PostgreSQL.

**Option B: MongoDB**
Document-oriented database with flexible schema. Why not: the product's data model is inherently relational with strong referential integrity requirements. A document store would require the application to enforce constraints that a relational database provides natively. The audit log requirement is significantly harder to implement correctly without native foreign keys.

**Option C: PlanetScale (MySQL-compatible, serverless)**
Managed serverless database with branch-based schema workflow. Why not: the serverless pricing model becomes expensive at sustained high read/write throughput, and the branch workflow, while interesting, adds process complexity during MVP. PlanetScale also does not support foreign key constraints by default, which conflicts with the audit log integrity requirement.

**Option D: SQLite (for local development parity)**
Using SQLite in development and production for the MVP. Why not: SQLite has meaningful behavioral differences from PostgreSQL (e.g., type affinity, concurrency model, lack of row-level security). Running a different database in development and production is a reliable source of environment-specific bugs. The added complexity of managing a lightweight Postgres container in development is minimal.

---

## Date

2025-03-14

---

## Authors

- platform-team
