---
description: Specialized SCALABILITY + RELIABILITY + OBSERVABILITY audit. Measures stateless design, cache layers, queue/worker, distributed rate limiting, SLO/SLI, error budget, chaos engineering, the three pillars (logs/metrics/traces), and DORA tier. Answers whether the system can handle 10x traffic without a refactor. Part of the SAF framework.
user_invocable: true
---

# /audit-scalability - Scalability, reliability, observability

Produces a specialized audit on how the system behaves under load, failure, recovery, and growth. Different focus from performance (which measures speed under ideal load): this measures behavior under variable load + partial failure + degradation.

## When to use

- User wants to "prepare for 10x traffic", "SRE maturity check", "pre-launch reliability"
- Part of `/sw-quality-assessment`
- Post severe incident (SEV1/SEV2)
- Before multi-region migration
- Fundraising or technical due diligence

## Prerequisites

- Template: `docs/auditorias/templates/escalabilidade-reliability-observabilidade.md`
- Access to: code, infra configs (IaC), APM, logs, metrics, *runbooks*
- Incident history for the last 90 days

## Dimensions

### 1. Scalability
- Stateless design (100% of endpoints?)
- Cache layers (browser -> CDN -> edge -> distributed -> in-memory -> DB)
- Queue + worker (DLQ? idempotency? backoff?)
- Distributed rate limiting (Redis/KV, not just in-memory)
- Connection pooling (transaction mode, p99 utilization)
- Serverless specifics (cold start, memory tuning)
- Multi-region, multi-tenant
- Load testing maturity (baseline, stress, spike, soak)
- Circuit breakers + retry budget

### 2. Reliability
- SLO defined + error budget consumed
- Availability tier (99.9% / 99.95% / 99.99%)
- Feature flags + canary + blue-green + dark launch
- RPO / RTO documented and tested
- Chaos engineering (game days)
- *Runbooks* + on-call rotation + blameless postmortem

### 3. Observability
- **Logs:** structured JSON with trace_id, centralization, retention, PII scrubbing
- **Metrics:** RED (request), USE (infra), business metrics
- **Traces:** OpenTelemetry + W3C Trace Context, % completeness
- **Profiling:** continuous (Pyroscope/Datadog)
- **RUM:** field data in production
- **Synthetic:** Checkly / Datadog Synthetic
- **SLI/SLO/Error budget policy** formal
- **Alerting:** actionable, *runbook* link, < 2 pages/shift

## Flow

1. Collect evidence (code + config scan + APM + *runbook* audit).
2. Fill checklist for each dimension (see template).
3. Score 0-5 for scalability + reliability + observability.
4. Classify in DORA tier (Elite / High / Medium / Low) via metrics:
   - Deploy frequency
   - Lead time for changes
   - MTTR
   - Change failure rate
5. Answer 15 mandatory questions (see template).
6. Remediation plan Tier 1 (quick wins 1-4 weeks) / Tier 2 (structural 1-3 months) / Tier 3 (maturity 3-12 months).
7. Save to `resultados/YYYY-MM-DD/escalabilidade/auditoria-escalabilidade.md`.
8. Append findings to `matriz-achados.csv` with `audit_type=scalability`.

## DORA 2024 benchmarks

| Tier | Deploy freq | Lead time | MTTR | CFR | Availability SLO |
|---|---|---|---|---|---|
| Elite | multiple/day | <1h | <1h | 0-5% | 99.95%+ |
| High | 1/day to 1/week | 1d to 1week | <1d | 10% | 99.9% |
| Medium | 1/week to 1/month | 1week to 1month | 1d to 1week | 10-15% | 99.5% |
| Low | <1/month | >1month | >1week | >15% | <99% |

## Key questions

1. Largest traffic multiple validated in a load test in the last 90 days?
2. SLO defined + error budget consumed?
3. Where does session state live? Sticky anywhere?
4. Three pillars correlated by trace_id end-to-end?
5. Chaos engineering / game days scheduled?
6. When was the last restore test?
7. Formal blameless postmortem + SLA publication?

## Tools

- OpenTelemetry + Grafana (Tempo, Loki, Mimir)
- Sentry Performance, Datadog APM, Honeycomb
- Pyroscope (continuous profiling)
- k6 Cloud, Artillery, Locust (load)
- Gremlin, Litmus, Chaos Mesh (chaos)
- Checkly, Pingdom, Datadog Synthetic

## References

- Google SRE Book (2016) + SRE Workbook (2018)
- DORA State of DevOps 2024
- AWS Well-Architected Reliability Pillar
- ISO/IEC 25010:2023 Reliability
- OpenTelemetry Spec 1.30+

## Principles

- **SLO before optimization.** Without an SLO, optimization is subjective.
- **Symptom-based alerting > cause-based.** Alert on "user affected", not "CPU high".
- **Load test is measurement, not estimation.** Never say "handles 10x" without having tested it.
