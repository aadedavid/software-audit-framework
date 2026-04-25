# Scalability, reliability, and observability audit — {{ PROJECT }}

- **Date:** YYYY-MM-DD
- **Auditor:** name / agent
- **Standards:** Google SRE Book & Workbook, DORA 2024, AWS Well-Architected Reliability, ISO 25010:2023, OpenTelemetry 1.30+
- **Scope:** how the system behaves under load / failure / recovery / growth

## Executive summary

Score **Scalability _N_/5 · Reliability _N_/5 · Observability _N_/5**. DORA tier: _elite/high/medium/low_.

_3 primary risks._

## 1. Scalability

### 1.1 Scaling dimensions

- [ ] Vertical scaling documented (provider limit)
- [ ] Horizontal scaling proven in load test
- [ ] Cross-region (Vercel Edge / CloudFront / Fastly)
- [ ] Read/write split with replicas

### 1.2 Stateless design

- [ ] 100% stateless endpoints
- [ ] Cookie/JWT for identity
- [ ] Redis/KV for session
- [ ] No sticky sessions (except persistent WebSocket)

### 1.3 Cache layers

| Layer | Use | Target hit ratio |
|---|---|---|
| Browser | `Cache-Control`, SWR | >70% assets |
| CDN pop | `s-maxage`, SWR | >85% assets |
| Edge cache | Vercel Data Cache / CF Cache API | >70% cacheable API |
| Distributed (Redis/KV) | Session, feature flags, rate limits | >80% |
| In-memory | LRU, unstable in serverless | - |

Invalidation: TTL / tag-based (`revalidateTag`) / path / event-based via webhook.

### 1.4 Queue + worker

- [ ] Operations >1s outside the request path
- [ ] DLQ configured + alerting
- [ ] Idempotency-Key on writes
- [ ] Retry with backoff
- [ ] Visibility timeout > processing time

Options: BullMQ, SQS, Vercel Queues, Supabase pgmq, Inngest, Trigger.dev.

### 1.5 Distributed rate limiting

- [ ] Per-user + per-IP + per-tenant
- [ ] `X-RateLimit-*` headers + `Retry-After`
- [ ] Bypass for health checks
- [ ] 429 rate on legitimate traffic < 0.5%

Algorithms: token bucket (default), sliding window counter (default distributed), sliding window log (precise but expensive).

### 1.6 Connection pooling at scale

- [ ] Transaction mode pooler on 100% of serverless functions
- [ ] Pool size x max_instances < 80% of `max_connections`
- [ ] Wait time p95 < 10ms

### 1.7 Serverless scaling

- [ ] Concurrent execution limit known
- [ ] Cold start p95 < 500ms
- [ ] Memory tuning validated (512/1024/3008MB)
- [ ] Provisioned concurrency on hot endpoints

### 1.8 Multi-region / multi-tenant

- [ ] Data residency for LGPD (Brazil's General Data Protection Law) / GDPR respected
- [ ] Replication lag < 1s p99
- [ ] Conflict resolution defined (LWW / CRDT / manual)
- [ ] Tenant isolation: RLS / schema-per-tenant / DB-per-tenant

### 1.9 Load balancing

- [ ] Shallow health checks + deep health checks
- [ ] Graceful drain before kill
- [ ] No sticky sessions (except WS)

### 1.10 Traffic shaping

- [ ] Circuit breaker on external dependencies
- [ ] Retry budget < 10% of traffic
- [ ] Timeout hierarchy: client > gateway > service > DB

### 1.11 Capacity planning

- [ ] Baseline test reproduces typical traffic
- [ ] Stress test finds break point
- [ ] Spike test validates auto-scaling (10x in 30s)
- [ ] Soak test (4-24h) detects leaks
- [ ] Quarterly chaos game days

### 1.12 Backpressure / streaming

- [ ] RSC streaming on routes with async data
- [ ] SSE with heartbeat 15-30s
- [ ] WebSocket with reconnect + backoff
- [ ] Node streams with `pipeline` (not manual `on('data')`)

## 2. Reliability

### 2.1 Maturity

- [ ] Bug rate tracked (per deploy / per kloc)
- [ ] MTBF measured

### 2.2 Availability (SLO)

| SLO | Downtime/month | Downtime/year |
|---|---|---|
| 99% | 7h 18min | 3d 15h |
| 99.9% | 43min | 8h 45min |
| 99.95% | 21min | 4h 22min |
| 99.99% | 4min 19s | 52min |

- [ ] Uptime monitored (Pingdom / Checkly / Datadog Synthetic)
- [ ] Public status page (Instatus / Statuspage)

### 2.3 Fault tolerance

- [ ] Graceful degradation on secondary features
- [ ] Feature flags with kill switch (LaunchDarkly / PostHog / Unleash)
- [ ] Canary (5% - 25% - 100%)
- [ ] Blue-green deployment
- [ ] Dark launch (shadow traffic)
- [ ] Bulkhead per dependency

### 2.4 Recoverability

- [ ] RPO documented (e.g. 5min acceptable loss)
- [ ] RTO documented (e.g. 30min to recovery)
- [ ] Monthly mandatory backup testing
- [ ] Quarterly PITR drill
- [ ] 3-2-1 rule

### 2.5 Chaos engineering

- [ ] Hypothesis-driven experiments
- [ ] Controlled blast radius
- [ ] Injected failures: latency, packet loss, CPU, kill, DNS, third-party outage
- [ ] Quarterly game days

### 2.6 Runbooks

- [ ] Incident response playbook (SEV1-SEV4)
- [ ] On-call rotation < 1 consecutive week per person
- [ ] Blameless postmortem mandatory for SEV1/SEV2, published within 5 business days
- [ ] Template: timeline + impact + root cause (5 whys) + action items with owner + deadline

## 3. Observability

### 3.1 Logs

- [ ] Structured JSON with required fields (ISO 8601 timestamp, level, message, trace_id, span_id, service, env, version)
- [ ] Levels: debug / info / warn / error / fatal
- [ ] Correlation via W3C traceparent end-to-end
- [ ] Centralized (Loki / Datadog / Axiom / CloudWatch Insights)
- [ ] Retention: 30d hot + 90d cold + 1y archive
- [ ] PII scrubbing (LGPD art. 46, GDPR art. 32)

### 3.2 Metrics

**RED (request-driven):**
- [ ] Rate (req/s) per endpoint
- [ ] Errors (%)
- [ ] Duration (histogram p50/p95/p99/p99.9)

**USE (infra):**
- [ ] Utilization (% time busy)
- [ ] Saturation (queue depth)
- [ ] Errors

**Business:**
- [ ] Signups/hour
- [ ] Revenue/min
- [ ] Feature adoption funnel

### 3.3 Traces

- [ ] OpenTelemetry SDK + W3C Trace Context
- [ ] Head-based sampling (default) or tail-based (for outliers)
- [ ] Auto-generated service map
- [ ] Latency breakdown per tier
- [ ] >95% complete traces

Vendors: Datadog APM / Honeycomb / Jaeger / Grafana Tempo / New Relic / Sentry.

### 3.4 Continuous profiling + RUM

- [ ] Continuous profiling (Pyroscope / Datadog)
- [ ] RUM in production (Sentry / Vercel Speed Insights / Datadog RUM)
- [ ] Synthetic monitoring (Checkly / Pingdom)

### 3.5 SLI / SLO / Error budget

- [ ] SLI defined (e.g. requests with status<500 + latency<500ms / total)
- [ ] Internal SLO (99.9% over 28d rolling window)
- [ ] External SLA (if applicable)
- [ ] Error budget = 1 - SLO converted to time
- [ ] Multi-burn-rate alerts (SRE Workbook ch. 5)
- [ ] Budget exhausted - feature freeze

### 3.6 Alerting

- [ ] Alert only when human action is needed now
- [ ] Runbook link in each alert
- [ ] Dashboard link
- [ ] Clear ownership
- [ ] <2 pages per 12h shift
- [ ] Symptom-based over cause-based

## 4. Capacity planning

- [ ] Load testing with p95 threshold + error rate in CI
- [ ] Latency budget per tier documented
- [ ] DB capacity: IOPS + connections + storage growth + queries/s
- [ ] Forecasting with alert at 90d to limit

## 5. Scoring rubric (0-5)

### Scalability
| Score | Criteria |
|---|---|
| 0 | Does not support 2x traffic, no load test |
| 3 | Stateless, manual scaling, 5x proven |
| 5 | Auto-scaling validated at 10x load + chaos, multi-region, zero degradation at 5x |

### Reliability
| Score | Criteria |
|---|---|
| 0 | No SLO, no tested backup, no incident process |
| 3 | SLO 99.9%, quarterly PITR tested, main runbooks present |
| 5 | SLO 99.99%, continuous chaos, multi-region automatic failover |

### Observability
| Score | Criteria |
|---|---|
| 0 | console.log, no centralization, no tracing |
| 3 | Three pillars + OTel, SLO dashboard |
| 5 | High-cardinality + automatic correlation + business metrics on dashboards |

## 6. DORA benchmarks

| Tier | Deploy freq | Lead time | MTTR | CFR | Availability SLO |
|---|---|---|---|---|---|
| Elite | multiple/day | <1h | <1h | 0-5% | 99.95%+ |
| High | 1/day to 1/wk | 1d to 1wk | <1d | 10% | 99.9% |
| Medium | 1/wk to 1/mo | 1wk to 1mo | 1d to 1wk | 10-15% | 99.5% |
| Low | <1/mo | >1mo | >1wk | >15% | <99% |

## 7. Required questions (15)

1. Availability SLO defined + error budget consumed in 28d?
2. Largest traffic multiple validated in load test in the last 90d?
3. Where does session state live? Do endpoints depend on sticky sessions?
4. Cache hierarchy + hit ratio + invalidation strategy per layer?
5. Connection pool under peak + provider + p99 utilization?
6. External dependencies with circuit breaker + retry + explicit timeout?
7. RPO + RTO + last restore test + result?
8. On-call rotation + average alerts/shift + % actionable?
9. Chaos engineering / game days scheduled + failures already injected?
10. Three pillars correlated by trace_id end-to-end (including browser)?
11. Business metrics with their own SLO?
12. High-risk rollout strategy: canary / feature flag / blue-green / dark launch?
13. Rate limiting coverage per endpoint + granularity?
14. Capacity forecasting + days until scaling limit?
15. Blameless postmortem + SLA publication + % action items completed?

## 8. Remediation plan

### Tier 1 (quick wins, 1-4 weeks)

- OpenTelemetry SDK in FE + BE + sidecar
- Structured JSON logs with trace_id
- `/healthz` shallow + `/readyz` deep
- First SLO on critical endpoint
- PITR enabled + restore command documented
- Rate limiting on public endpoints (`@upstash/ratelimit`)
- Circuit breaker on third-party calls (opossum)
- Public status page

### Tier 2 (structural, 1-3 months)

- Session state out of memory (Redis/KV) + kill-test validation
- Tag-based cache + invalidation webhook
- Multi-burn-rate alerts (SRE Workbook)
- RUM + CWV dashboard
- First k6 load test in CI
- Runbook for top 5 alerts
- Feature flags with kill switch on high-risk features
- DLQ on all queues + alerting
- First documented restore drill
- Blameless postmortem template

### Tier 3 (maturity, 3-12 months)

- Continuous chaos engineering in staging + quarterly game day in prod
- Active-active multi-region + automatic DNS failover
- Tail-based sampling (100% errors + outliers)
- Continuous profiling correlated to traces
- Formal error budget policy with automatic feature freeze
- SLO per business journey (not just endpoint)
- Automated capacity forecasting
- Auto-scaling proven at 10x with graceful degradation
- High-cardinality observability (Honeycomb or equivalent)
