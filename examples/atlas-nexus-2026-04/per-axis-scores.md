# Per-axis scores — Atlas Nexus (April 2026)

Scoring rubric: 0 = absent, 1 = minimal, 2 = basic, 3 = adequate, 4 = strong, 5 = exemplary.

---

## Axis 1: Code quality (ISO 25010)

**Score: 3 / 5 — Adequate**
**Confidence: High**

The backend codebase follows consistent structural conventions: separate layers for models, schemas, services, agents, connectors, and API routers. The use of a typed settings system for configuration, centralized LLM routing, and a structured logging library throughout reflects deliberate engineering discipline. Pydantic v2 schemas are used for all API contracts on both sides. The frontend uses a typed single-file API client rather than scattered fetch calls, which is a maintainable pattern.

The main quality deductions come from the accumulation of vestigial duplicate files (multiple versions of several modules visible in the repository, apparently residue from a parallel-worktree development workflow), a thin test suite that covers only a fraction of the surface area, and the absence of CI pipelines running linting, type-checking, or tests on every commit. Maintainability is otherwise reasonable: modules are small, single-responsibility, and well-named.

Top findings by severity:
- High: No CI pipeline; linting and tests are manual only
- High: Very thin test coverage on AI pipeline agents (enrichment, ranking, synthesis, insights, NEXUS chat service)
- Medium: Multiple duplicate versioned files in the repository create maintenance confusion

---

## Axis 2: Complexity

**Score: 3 / 5 — Adequate**
**Confidence: High**

Essential complexity is genuinely high: the system orchestrates six external data source types, two LLM providers, a vector database, a background scheduler, a real-time ingestion pipeline with four stages, and a secondary personal LLM workspace with context injection and audit logging. This is legitimately complex domain logic, not over-engineering.

Accidental complexity is moderate and concentrated. The largest single file in the backend (the NEXUS chat service, nearly 1,000 lines) handles conversation management, context injection, streaming, multi-model routing, audit logging, embedding, and background classification in one place. The architectural split between the main Atlas subsystem and the NEXUS subsystem is well-motivated and well-documented, but the two subsystems share database infrastructure in ways that could create coupling over time. The scoring formula is documented and explicit, which is a complexity management strength. The duplicate files (multiple gateway versions, multiple router versions) add accidental complexity without adding capability.

Functional size estimate places the system in the medium range (approximately 350-600 IFPUG Function Points), appropriate for its complexity level.

Top findings by severity:
- Medium: Chat service concentration (single module responsible for too many concerns)
- Medium: Duplicate module versions adding dead code and maintenance surface
- Low: Cross-subsystem database sharing without formal boundary contracts

---

## Axis 3: Security

**Score: 2 / 5 — Basic**
**Confidence: High**

This is the weakest dimension and the highest business risk. The OWASP ASVS Level 1 minimum requires authentication on all API endpoints. The system has none. Every endpoint, including those that trigger LLM calls, read personal knowledge content, manage webhook URLs, and control content ingestion, is open to any unauthenticated caller. This is a critical finding.

Positive security practices exist: secrets are loaded via a typed configuration system and never hardcoded; the gitignore correctly excludes environment files; the Telegram webhook validates a shared secret (a correct pattern); CORS is configured to a specific whitelist of origins; and the main orchestration and NEXUS gateway code uses try/except boundaries that prevent unhandled exceptions from leaking stack traces.

The AI-specific risk surface is notable: there is no rate limiting on endpoints that invoke LLM providers, meaning a caller can trigger unbounded concurrent LLM completions. The NEXUS chat workspace accepts user messages that are injected into LLM prompts alongside knowledge-base context; there is no documented prompt injection mitigation strategy. Cost runaway from unprotected LLM endpoints is a concrete risk.

Top findings by severity:
- Critical: No authentication or authorization on any API endpoint
- High: No rate limiting on LLM-triggering endpoints (unbounded cost exposure)
- High: No documented prompt injection mitigation in the personal LLM workspace
- Medium: Webhook delivery accepts arbitrary URLs without SSRF (server-side request forgery) validation
- Medium: CORS allows wildcard subdomain pattern for a cloud deployment platform, which is broad

---

## Axis 4: Performance

**Score: 2 / 5 — Basic**
**Confidence: Medium**

The database configuration demonstrates sound thinking: NullPool is used to delegate connection management to an external pooler, and prepared-statement caching is disabled for compatibility with transaction-mode pooling. The migration history shows deliberate index additions for common filter columns (15+ indexes documented).

However, performance instrumentation is absent. There are no query plans reviewed in CI, no latency budgets documented per endpoint, no APM traces, and no p95/p99 latency measurements. The ingestion pipeline performs multiple sequential LLM calls per item with a concurrency cap of 3, which is appropriate for API rate-limit friendliness but means a batch of 20 items may take several minutes. The list-items endpoint joins enrichments but duplicates the filter predicate across two separate queries (count and data fetch), an N+0 duplication that is a minor inefficiency. The frontend has no bundle size analysis, no Core Web Vitals measurement, and no performance budget in CI.

Top findings by severity:
- High: No request latency measurement or SLO for any endpoint
- Medium: No frontend bundle size analysis or performance budget
- Medium: Duplicate query predicate in list endpoint (minor inefficiency, pattern could spread)
- Low: No cache layer between frontend and backend for stable, frequently-read data

---

## Axis 5: Scalability, reliability, and observability

**Score: 2 / 5 — Basic**
**Confidence: High**

The system is architected for a single trusted user on a single server, and this is appropriate for its current purpose. Structured logging via a modern library is in place throughout the backend, and the database schema includes audit tables for ingestion runs, which is a reliability foundation. The startup hook that cleans up stuck records from previous crashes is a pragmatic reliability improvement.

Beyond logging, the observability three pillars are incomplete: there are no distributed traces, no metrics endpoints, no dashboards, and no alerting. Background tasks (digest generation, insight generation, enrichment) can fail silently - the failure is logged locally but never surfaced to an external monitoring system. There is no health check differentiation between shallow (process alive) and deep (database reachable, scheduler running). Rate limiting, circuit breakers, and retry budgets on external calls are absent. The DORA tier for this system, based on available evidence, is Low to Medium: deployments are manual, there is no CI/CD pipeline, and there is no incident response process.

Top findings by severity:
- High: No distributed tracing (background task failures are invisible externally)
- High: No alerting or monitoring dashboards
- High: No CI/CD pipeline (manual deploy, unknown change failure rate)
- Medium: No deep health check endpoint
- Medium: No circuit breaker or explicit timeout on external API calls

---

## Axis 6: Mobile

**Score: N/A — Not applicable**

Atlas Nexus is a web platform (Next.js App Router frontend). There is no native mobile application and no PWA manifest. The frontend is responsive, but no mobile-specific audit was conducted. A future mobile dimension would be relevant if a PWA or native companion app is planned (noted in the project roadmap as a Phase 5 consideration).

---

## Axis 7: Completeness / maturity

**Score: 38% — Beta tier**
**Confidence: High**

Computed using the SAF completeness template 18-dimension weighted model:

| Dimension | Score/5 | Weight | Contribution |
|---|---|---|---|
| D1 Code quality | 3 | 8% | 4.8% |
| D2 Complexity | 3 | 5% | 3.0% |
| D3 Security | 2 | 10% | 4.0% |
| D4 Performance | 2 | 6% | 2.4% |
| D5 Scalability/Reliability/Observability | 2 | 9% | 3.6% |
| D6 Mobile readiness | 0 (N/A) | 3% | 0.0% |
| D7 Technical documentation | 4 | 7% | 5.6% |
| D8 Git hygiene | 2 | 3% | 1.2% |
| D9 Release process | 1 | 3% | 0.6% |
| D10 Community health files | 1 | 2% | 0.4% |
| D11 Legal readiness | 1 | 5% | 1.0% |
| D12 Commercial readiness | 1 | 4% | 0.8% |
| D13 Operational readiness | 1 | 6% | 1.2% |
| D14 Team readiness / bus factor | 3 | 3% | 1.8% |
| D15 Product/UX completeness | 3 | 5% | 3.0% |
| D16 Specification vs implementation | 4 | 3% | 2.4% |
| D17 Testing maturity | 2 | 5% | 2.0% |
| D18 Compliance / audit trail | 2 | 2% | 0.8% |
| **Total** | | **100%** | **38.6%** |

Notable D7 (documentation) score of 4: the master CLAUDE.md document is unusually detailed for a personal project, capturing product vision, architecture, PRDs, coding conventions, incident postmortems, and quality gates. D16 (spec vs implementation) scores 4 because every implemented feature maps to a PRD with explicit verification criteria. These are genuine strengths that push the score above a pure Beta floor.

The Beta tier is accurate: the system serves its owner well and is ready for careful external testing, but authentication, observability, and operational maturity must be addressed before production use with external users.
