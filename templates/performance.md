# Performance audit — {{ PROJECT }}

- **Date:** YYYY-MM-DD
- **Auditor:** name / agent
- **Standards:** Core Web Vitals (Google 2024-2025), DORA, Postgres Wiki, AWS Well-Architected
- **Scope:** 3-layer performance (frontend + backend + database)

## Executive summary

Overall score **FE _N_/5 · BE _N_/5 · DB _N_/5 · Average _X.X_/5**.

_3 primary bottlenecks identified._

## 1. Frontend

### 1.1 Core Web Vitals (field, p75)

| Metric | p75 current | Good target | Status |
|---|---|---|---|
| LCP | | <2.5s | |
| INP | | <200ms | |
| CLS | | <0.1 | |
| TTFB | | <800ms | |
| FCP | | <1.8s | |

**Collection method:** CrUX / Vercel Speed Insights / Sentry RUM / SpeedCurve.

### 1.2 Rendering strategies

| Route | Current strategy | Rationale | Recommendation |
|---|---|---|---|

Rule: `force-dynamic` without justification on >30% of routes is a red flag. PPR default for mixed routes.

### 1.3 Bundle

| Metric | Current | Target | Status |
|---|---|---|---|
| First Load JS per route | | <170KB gz | |
| Shared chunks | | <90KB | |
| Total third-party JS | | <100KB | |
| Top chunk size | | <300KB | |

Heavy libraries detected and replacements:
- moment (70KB) - dayjs (2KB) / date-fns
- lodash full - lodash-es named imports
- recharts (500KB) - visx / chart.js with dynamic import
- highlight.js - shiki (SSR-only)

### 1.4 Images and media

Checklist:
- [ ] `next/image` on 100% of images with dimensions
- [ ] AVIF + WebP in `formats`
- [ ] `priority` on LCP image
- [ ] Correct `sizes` for responsive
- [ ] Lazy loading by default except LCP
- [ ] Videos with `poster` + `preload="metadata"`

### 1.5 Fonts

- [ ] `next/font/google` or `next/font/local` (self-hosted, no external request)
- [ ] `display: swap`
- [ ] Subset by writing system
- [ ] WOFF2 only
- [ ] Preload only the above-the-fold font

### 1.6 Hydration / RSC / Islands

- [ ] `"use client"` boundary as deep as possible
- [ ] RSC payload < 50KB per route
- [ ] TBT < 200ms on mid-tier mobile

### 1.7 CSS

- [ ] Total CSS < 50KB gzipped
- [ ] No CSS-in-JS runtime on critical routes
- [ ] `content-visibility: auto` on long sections
- [ ] Unused CSS < 40% (via Coverage)

### 1.8 Third-party scripts

Inventory + INP impact:

| Script | Size | Strategy | INP impact |
|---|---|---|---|

Rules:
- `next/script` with correct `strategy` (`afterInteractive`/`lazyOnload`/`worker` Partytown)
- Sentry `tracesSampleRate: 0.1` in prod
- Chat widgets via lazy-mount after idle
- Consent Mode v2

### 1.9 Browser + CDN cache

| Type | Header | Status |
|---|---|---|
| Hash-immutable assets | `Cache-Control: public, max-age=31536000, immutable` | |
| Dynamic HTML | `s-maxage=60, stale-while-revalidate=300` | |
| Cacheable APIs | `s-maxage=X, stale-while-revalidate=Y` | |

### 1.10 Frontend observability

- [ ] RUM in production (Vercel / Sentry / SpeedCurve)
- [ ] Lighthouse CI in PR with budgets
- [ ] Scheduled WebPageTest
- [ ] Playwright trace for regressions

## 2. Backend

### 2.1 Latency budget

Budget documented per critical endpoint. Example TTFB 1.5s:

| Tier | Budget |
|---|---|
| Browser overhead | 50ms |
| DNS + TLS | 100ms |
| Edge | 50ms |
| Origin compute (warm) | <50ms |
| Origin cold start | up to 300ms |
| DB query p95 | <100ms |
| Render + stream | 100ms |

Measurement: p50/p95/p99 (never mean). Formalized SLO.

### 2.2 Async / event loop / GIL

- [ ] Zero `readFileSync` in hot path
- [ ] Zero `JSON.parse` >100KB in hot path
- [ ] Zero catastrophic regex on user input
- [ ] `clinic.js doctor` run periodically
- [ ] Event loop lag p95 < 30ms

### 2.3 Connection pooling

- [ ] Pooler transaction mode on 100% of serverless functions (Supabase port 6543)
- [ ] `connection_limit` = `pool_max / expected_concurrency`
- [ ] No `new PrismaClient()` per request
- [ ] `pg_stat_activity` < 80% of `max_connections`

### 2.4 N+1 detection

Methods:
- `pg_stat_statements` top queries by high `calls`
- Query count logs per request in staging
- Prisma `relationLoadStrategy: "join"` for nested includes

Threshold: >10 queries per request on a simple read endpoint.

### 2.5 Rate limiting

| Algorithm | Use | Implementation |
|---|---|---|
| Token bucket | Public APIs | `@upstash/ratelimit` |
| Sliding window counter | Default | Vercel KV |

Dimensions: per-user (JWT sub) + per-IP (X-Forwarded-For) + per-tenant + per-endpoint.

### 2.6 Circuit breakers + retry

- [ ] Aggressive timeout on external calls (2-5s)
- [ ] Retry only on idempotent operations
- [ ] Idempotency-Key on critical POSTs
- [ ] Retry budget < 10% of traffic (Google SRE)
- [ ] Exponential backoff with jitter

### 2.7 Server-side caching

Hierarchy: edge CDN > KV/Redis > in-memory > DB.

- [ ] Stampede protection (single-flight, `SET NX`)
- [ ] Versioned cache keys
- [ ] Cache hit ratio > 70% on read-heavy data
- [ ] Tag-based invalidation (Next `revalidateTag`) over time-based

### 2.8 Serverless specifics

- [ ] Cold start p95 < 500ms measured
- [ ] Bundle < 1MB per function
- [ ] No heavy top-level imports (lazy require)
- [ ] Function memory-tuned (test 512/1024/3008MB)
- [ ] Streaming enabled on RSC routes

### 2.9 Edge vs origin

Move to edge: auth checks, redirects, geo, feature flags, A/B, bot detection.
Keep at origin: direct DB, Node-only libs, binaries >1MB.

- [ ] Edge middleware < 1MB + < 50ms
- [ ] No TCP DB driver at edge

### 2.10 Backend observability

- [ ] OpenTelemetry end-to-end (browser - edge - origin - DB)
- [ ] Structured JSON logs with `trace_id`
- [ ] RED dashboards per service
- [ ] >95% complete traces

## 3. Database (Postgres)

### 3.1 Query plans

- [ ] `pg_stat_statements` enabled
- [ ] Top 20 queries by `total_exec_time` reviewed monthly
- [ ] `auto_explain` on queries >1s
- [ ] Zero Seq Scan on tables >100k in frequent queries

### 3.2 Index strategy

Types used:
| Type | When |
|---|---|
| B-tree | Default equality + range |
| GIN | Arrays, jsonb (`jsonb_path_ops`), full-text, pg_trgm |
| GiST | Geometry, ranges |
| BRIN | Huge append-only tables (logs) |
| Partial | `WHERE status = 'active'` |
| Expression | `LOWER(email)` |
| Covering | `INCLUDE` for index-only scan |

Checks:
- [ ] Zero duplicate indexes (`pg_stat_user_indexes`)
- [ ] Unused indexes (`idx_scan = 0` >30d) removed
- [ ] Cache hit ratio > 99%

### 3.3 Write performance

- [ ] `COPY` used for ingest >1k rows
- [ ] `UNLOGGED` tables for staging
- [ ] `synchronous_commit` evaluated per workload
- [ ] Write p99 < 100ms on simple OLTP

### 3.4 Read scaling

- [ ] Replica lag p99 < 1s
- [ ] Connection router by query type
- [ ] Read-your-writes handled at primary

### 3.5 Partitioning

Criteria: table >100M rows OR >100GB OR time-based retention.

- [ ] Types: range/list/hash as appropriate
- [ ] Pruning working (`EXPLAIN` shows only relevant partitions)
- [ ] Partition maintenance via `pg_partman`

### 3.6 Materialized views

- [ ] `REFRESH MATERIALIZED VIEW CONCURRENTLY` + unique index
- [ ] Staleness tolerance documented
- [ ] Refresh via `pg_cron` / CDC

### 3.7 Medallion (Bronze / Silver / Gold)

- [ ] Orchestrator defined (dbt-core / Airflow / Dagster)
- [ ] Lineage documented
- [ ] Quality tests (not null, unique, accepted, freshness)
- [ ] Idempotent runs

### 3.8 Transaction isolation

| Operation | Isolation | Retry |
|---|---|---|
| Payment | Serializable | 40001 |
| Inventory | Serializable | 40001 |
| Queue (`SELECT FOR UPDATE SKIP LOCKED`) | Read Committed | - |

### 3.9 Migration safety

- [ ] Expand / contract pattern (3 phases)
- [ ] `CREATE INDEX CONCURRENTLY`
- [ ] `ADD CONSTRAINT NOT VALID` + `VALIDATE CONSTRAINT` separately
- [ ] `lock_timeout = 3s` default on migrations
- [ ] Rollback script for each migration

### 3.10 Backup / PITR / DR

- [ ] RPO / RTO documented per tier
- [ ] Restore tested quarterly in isolated environment
- [ ] Off-region backups
- [ ] 3-2-1 rule: 3 copies, 2 media, 1 off-site

### 3.11 Database observability

- [ ] Dashboards: top queries, long-running, connections, cache hit ratio, replication lag, bloat
- [ ] Slow query log (`log_min_duration_statement = 1000`)
- [ ] Bloat < 20% (pgstattuple)
- [ ] Deadlocks < 1/hour

## 4. Consolidated metrics (30+)

See `audits/performance/metrics-catalog.md` for the full table with Elite/Acceptable/Alert targets.

## 5. Scoring rubric (0-5)

### Frontend
| Score | Criteria |
|---|---|
| 0 | CWV Poor >50%, no RUM, bundle >500KB without splitting |
| 3 | CWV Good >75%, Lighthouse CI in PR, budgets ok |
| 5 | CWV Good >95% sustained, budgets as a gate, p99 INP <200ms |

### Backend
| Score | Criteria |
|---|---|
| 0 | No APM, no tracing, silent errors |
| 3 | OTel end-to-end, SLOs defined, queues for async, layered caching |
| 5 | Mature SRE, error budget drives roadmap, p99 <1s for 99.9% of weeks |

### Database
| Score | Criteria |
|---|---|
| 0 | No indexes beyond PK, migrations block, no tested backup |
| 3 | Indexes documented, EXPLAIN in PRs, PITR tested, expand/contract standard |
| 5 | Query perf as SLO, zero-downtime migrations guaranteed by CI, DR tested quarterly |

## 6. Required questions

### Frontend
1. What is p75 LCP/INP/CLS in the field over the last 28 days by device and route?
2. Which routes use which rendering strategy and why?
3. What is First Load JS per route and top 3 chunks?
4. What is the measured impact of third-party scripts on INP?
5. Does a performance budget gate exist in CI?
6. Is the LCP image prioritized, sized, and in a modern format on critical routes?
7. Are RUM + lab metrics consolidated in a single platform?

### Backend
1. Formal SLO per critical endpoint + error budget consumed?
2. Do traces cover browser to DB? Percentage complete?
3. Pool wait p95?
4. Endpoints with p99 >3x p95 (long tail) and root cause?
5. Operations in the request path that should be async?
6. Cold start p95 + impact on field TTFB?
7. Hit ratio per cache layer?

### Database
1. Top 20 queries by `total_exec_time` reviewed?
2. Tables >100k without adequate index?
3. Do migrations use expand / contract + lock review?
4. Replication lag + read/write routing?
5. Last restore test + RPO / RTO met?
6. Isolation level + retry on critical operations?
7. Bloat / dead tuples / cache hit monitored?

## 7. Remediation plan

### Tier 1 (< 1 week)
- Enable `pg_stat_statements` + `auto_explain`
- `next/image` on LCP images + `priority`
- `next/font` self-hosted + `display: swap`
- Replace moment - dayjs, lodash full - selective imports
- PgBouncer transaction mode
- Cache-Control immutable on versioned assets
- RUM (Vercel Speed Insights / Sentry)
- Lighthouse CI in PR with budgets
- Obvious B-tree indexes on frequent filters
- Basic rate limit on public endpoints

### Tier 2 (1-4 weeks)
- PPR on mixed routes
- Queue for async operations
- OpenTelemetry end-to-end
- Dataloader to resolve N+1
- Materialized views with REFRESH CONCURRENTLY
- `CREATE INDEX CONCURRENTLY` for pending indexes
- SLOs per service + alerting
- Expand / contract pattern on migrations
- Stampede protection on hot cache
- Circuit breaker on external dependencies

### Tier 3 (> 1 month)
- Read replicas + router
- Partitioning on tables >50GB
- Medallion with dbt-core
- Edge-first for auth / redirects / A/B
- Streaming RSC by default
- Continuous capacity planning (k6)
- DR runbook with quarterly restore
- SRE maturity: error budget policy, chaos engineering
