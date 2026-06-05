---
description: Specialized PERFORMANCE audit in 3 layers. Frontend (Core Web Vitals + bundle analysis + rendering strategy + third-party). Backend (latency budget + concurrency + N+1 + caching + serverless cold start). Database (query plans + index strategy + partitioning + migration safety). Produces 30+ measurable metrics, 0-5 scoring per layer, and a tier 1/2/3 plan. Part of the SAF framework.
user_invocable: true
---

# /audit-performance - Performance audit (FE + BE + DB)

Produces a specialized 3-layer performance audit following the SAF framework.

## When to use

- User wants to "audit performance", "why is the site slow", "optimize"
- Part of `/sw-quality-assessment`
- User complaints about slowness
- Before a campaign with expected traffic spike
- Core Web Vitals regressing

## Prerequisites

- Template: `docs/auditorias/templates/performance.md`
- Access to: code, cache/CDN configs, production metrics (CrUX, RUM, APM)
- Optional: DB read replica access for `EXPLAIN ANALYZE`

## Flow

### Layer 1: Frontend

Collect:
- Core Web Vitals p75 in the field (CrUX / Vercel Speed Insights / Sentry RUM)
- Bundle: `npx next build` + `ANALYZE=true`
- Rendering strategy per route (SSR/SSG/ISR/PPR/client-only)
- Third-party JS inventory + INP impact
- Font loading config
- Image optimization (`next/image` coverage)

Score 0-5 based on template rubric.

### Layer 2: Backend

Collect:
- Latency budget per critical endpoint (p50/p95/p99)
- OpenTelemetry traces -> breakdown by tier
- Cold start p95 (Vercel logs)
- Event loop lag (Node perf_hooks)
- Connection pool utilization
- Rate limit coverage
- Retry/circuit breaker on external deps
- Cache hit ratios

### Layer 3: Database

Collect:
- `pg_stat_statements` top 20 by `total_exec_time`
- `EXPLAIN ANALYZE` on p95 queries > 100ms
- Index usage (`pg_stat_user_indexes` - idx_scan, idx_tup_read)
- Bloat (`pgstattuple`)
- Replication lag
- Connection pool metrics
- Migration safety review (expand/contract? `CREATE INDEX CONCURRENTLY`?)

## Output

For each layer:
- Table of collected metrics vs. targets (Elite / Acceptable / Alert)
- Score 0-5 with justification
- Top findings with evidence

Consolidated:
- Table of 30+ metrics
- Answers to mandatory questions (7 per layer)
- Remediation plan Tier 1 (<1 week) / Tier 2 (1-4 weeks) / Tier 3 (>1 month)

Save to `resultados/YYYY-MM-DD/performance/auditoria-performance.md`.
Append findings to `matriz-achados.csv` with `audit_type=performance`.

## Reference thresholds (Google CrUX 2024-2025)

| Metric | Good p75 | Poor |
|---|---|---|
| LCP | <2.5s | >4s |
| INP | <200ms | >500ms |
| CLS | <0.1 | >0.25 |
| TTFB | <800ms | >1.8s |
| First Load JS per route | <170KB gz | >250KB |
| DB query p95 | <100ms | >500ms |
| Cold start p95 | <500ms | >1s |

## Tools

- Lighthouse CI, WebPageTest, Chrome DevTools Performance panel
- `@next/bundle-analyzer`
- OpenTelemetry + Honeycomb/Datadog/Jaeger
- `pg_stat_statements`, `auto_explain`, `pg_partman`, `pgstattuple`
- k6, Artillery, Locust

## Principles

- **Field data > lab data.** Measure real users before optimizing synthetically.
- **p95/p99 > average.** Averages hide the long tail.
- **Optimization without a baseline metric is premature.**
