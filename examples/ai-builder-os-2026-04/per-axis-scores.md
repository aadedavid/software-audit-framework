# Per-axis scores

Note: the Mobile axis is not applicable to this product (no mobile app, no PWA target). It is excluded from scoring per SAF v3.1 instructions.

---

## 1. Code quality

**Score: 3.0 / 5**
**Confidence: High**

The codebase demonstrates solid engineering discipline for a rapidly evolving solo project. Modules are small and focused (most files under 400 lines), separation of concerns is consistent across layers (bot, agents, MCP servers, skills), and error handling follows a documented pattern of never silencing failures. The eval suite is a standout: over 200 automated checks that run without live API keys cover core guards, memory modules, access control, and the MCP server contract. The main quality weaknesses are two god-files in the core bot module that exceed 2,000 lines each, creating high cyclomatic complexity and making future refactors costly. Type annotations are present but inconsistent, and no static type checker is enforced in CI. There is no linting gate, no code coverage metric, and the DORA deployment process (manual Railway push required after every code change) creates friction that discourages small, safe incremental deploys.

Key findings:
- High: two files exceed 2,000 lines each with high cyclomatic complexity, concentrating risk
- Medium: no linting or type-checking gate in CI; type annotations are partial and unenforced
- Medium: manual deploy step required after every code change (no auto-deploy from version control), increasing MTTR
- Low: optional dependencies commented out in requirements rather than managed via extras or feature flags

---

## 2. Complexity

**Score: 3.0 / 5**
**Confidence: High**

Essential complexity is genuinely high: the system coordinates three AI providers, two deployment platforms, a database backend, a messaging channel, a version control API, and a dashboard, all while maintaining a stateful pipeline with learned rules and multi-agent orchestration. This is a medium-to-medium-large system by function-point estimation (roughly 350-500 UFP), and the complexity is largely justified by the problem domain. Accidental complexity is moderate: the two oversized core files accumulate responsibilities that would benefit from extraction, and there are multiple partially overlapping routing layers (the legacy classifier, the deterministic detector, and the LLM-based interpreter agent) that create cognitive overhead. The migration from GitHub Actions (legacy) to the in-process MCP + A2A agent path is well managed with a feature flag, but the dual path adds conceptual surface area during the transition period.

Key findings:
- Medium: legacy execution path coexists with new MCP agent path behind a feature flag, doubling the routing complexity during the transition period
- Medium: the two largest files accumulate responsibilities that span multiple cohesive domains
- Low: partial overlap between the deterministic command detector and the LLM interpreter creates ambiguity about which layer handles edge cases

---

## 3. Security

**Score: 2.0 / 5**
**Confidence: High**

The security picture is mixed. On the positive side, the system has a meaningful RBAC implementation with three role levels, a double-confirmation guard for production deploys, an irreversibility scoring system that gates L3/L4 actions, and environment-variable-based secret management (secrets are not hardcoded). However, several material gaps exist. The messaging channel interface has no rate limiting at the bot layer, relying entirely on the operator's allow-list to prevent abuse. There is no prompt injection defense documented or implemented (noted as a future task requiring external infrastructure). The dashboard has no authentication. The deploy guard stores confirmation state in process memory rather than a persistent store, creating a TOCTOU window across restarts. No secret scanning runs in CI, and there is no documented rotation cadence for long-lived tokens. LGPD compliance is absent: no privacy policy, no data subject access procedure, no documented data retention policy.

Key findings:
- High: dashboard accessible without authentication, exposing full pipeline state
- High: no rate limiting at the messaging interface layer; API spend risk if allowlist misconfigured
- High: prompt injection defenses absent; explicitly deferred to future infrastructure
- Medium: deploy guard confirmation state is volatile (process memory), not persisted across restarts
- Medium: no secret scanning in CI pipeline; no rotation cadence documented for long-lived credentials
- Low: LGPD/data compliance posture entirely absent

---

## 4. Performance

**Score: 2.5 / 5**
**Confidence: Medium**

Performance has been addressed at the design level but not instrumented in production. The system uses an explicit three-tier model selection strategy (nano/balanced/premium) with automatic budget-driven downgrade, which is a mature cost-and-latency management pattern. The bot implements immediate ACK responses with typing indicators to satisfy the under-3-second response SLA. A plan cache with SHA-256 keying, TTL, and LRU eviction prevents redundant LLM calls for repeated task patterns. The main gap is the absence of any production measurement: there are no p50/p95/p99 latency metrics per command type, no cold start monitoring for the container, and no query performance tracking on the database side. The dashboard uses `force-dynamic` rendering with no explicit caching strategy, which creates unnecessary server-side work on every load. Background loops have no throttle beyond the circuit breaker, and no formal latency budget is documented.

Key findings:
- Medium: no latency instrumentation in production; SLOs are defined qualitatively in spec but never measured
- Medium: dashboard uses server-side dynamic rendering without caching strategy
- Medium: background agent loops have no formal throughput or latency budget
- Low: plan cache is in-memory only; evicted on container restart, losing warm-up benefit

---

## 5. Scalability and reliability

**Score: 2.0 / 5**
**Confidence: High**

Reliability has thoughtful design at the micro level (circuit breakers on reflection loops, fallback LLM providers, budget gates) but almost no infrastructure at the macro level. There are no formal SLOs, no uptime monitoring, no status page, no incident response runbook, and no tested backup/restore procedure. The bot runs as a single container instance with no documented horizontal scaling strategy. Background loop state survives only as long as the container is alive, and Redis (needed for durable session state) is noted as unavailable in the current hosting environment and explicitly deferred. The database backup and restore posture is managed by the BaaS provider but has not been tested, and RPO/RTO are not documented. DORA metrics place the project at Medium tier: deploys require manual intervention, lead time is measured in hours rather than minutes, and no formal change failure rate is tracked.

Key findings:
- Critical: no SLO defined, no uptime monitoring, no status page; undetected outages are possible
- High: session and loop state is process-local; container restart causes silent state loss
- High: no tested backup/restore procedure, no documented RPO/RTO
- Medium: no horizontal scaling path documented or tested; single-instance model with no health check endpoint
- Medium: no formal incident response process; operator discovery of failures is manual

---

## 6. Completeness

**Score: 2.5 / 5**
**Confidence: High**

The project demonstrates strong completeness on the dimensions that the operator cares about most: product specification (full PRD with use cases and acceptance criteria), a living production learnings document, a detailed roadmap with per-task traceability to use cases, and a working checkpoint protocol for agent state. The gaps are structural: no CHANGELOG, no semantic versioning, no community health files, no legal readiness (terms, privacy, LGPD), no commercial readiness, no formal on-call process, and no documented bus factor mitigation. The specification-to-implementation traceability is excellent within the roadmap but does not extend to PR-level linking. Testing maturity is strong for unit evals but lacks integration test coverage of the full pipeline and has no automated regression on the messaging flow. The product is well-specified, working in production for the operator, and clearly evolving, but it is not ready to onboard a second operator or face external scrutiny.

Key findings:
- High: no legal or privacy documentation; not suitable for external users
- High: no dashboard authentication; pipeline data is publicly accessible
- Medium: no CHANGELOG, semver, or release notes process; version history is implicit in git
- Medium: testing pyramid is inverted (strong unit evals, no integration/E2E automation)
- Low: bus factor is 1 across all domains; no documented onboarding procedure for a second contributor
