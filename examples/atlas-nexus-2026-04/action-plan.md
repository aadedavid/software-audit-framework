# Action plan — Atlas Nexus (April 2026)

Three horizons aligned with the SAF remediation model. Items are described as categories, not as specific file or code references.

---

## Horizon 1: 0-4 weeks (critical and high-severity blockers)

These items block any form of external access or team expansion.

- **Introduce API authentication:** Add a lightweight authentication layer to the API surface. For a single-user personal tool, a static API key checked via a header dependency is a significant improvement over the fully open current state. Document the mechanism and store the key via the existing secrets management approach.

- **Add rate limiting on AI-triggering endpoints:** Introduce per-IP or per-key rate limits on any endpoint that invokes LLM inference. Prioritize the endpoints that trigger batch ingestion and digest generation, as these can invoke the largest number of concurrent LLM calls.

- **Remove duplicate versioned files from the repository:** Clean up the accumulation of duplicate module files left over from parallel worktree development sessions. Ensure the merge protocol is followed so that only one authoritative version of each module exists going forward.

- **Add SSRF validation on user-configurable webhook URLs:** Before making outbound HTTP calls to user-supplied webhook URLs, validate that the target is not a private or loopback address.

---

## Horizon 2: 1-3 months (structural improvements)

These items improve operational robustness and reduce the risk of silent failures.

- **Add a deep health check endpoint:** Separate the shallow health check (process alive) from a deep check that verifies database connectivity and scheduler state. Use this for load balancer and monitoring integration.

- **Introduce distributed tracing for background pipelines:** Instrument the ingestion pipeline, digest generation, and insight generation tasks with trace context so that failures produce observable signals in an external system rather than only in local log files.

- **Build a test suite for AI pipeline agents:** Write unit and integration tests for the enrichment agent, the scoring formula, and the digest synthesizer. Use mock LLM providers to make tests deterministic and fast. Target at least 60% branch coverage on these components.

- **Set up a CI pipeline:** Run linting, type checking, and the test suite on every pull request or branch push. This is the minimum DORA maturity gate before any team growth or multi-developer scenario.

- **Add prompt injection mitigation documentation and controls:** Document the threat model for the personal LLM workspace, establish input validation or context-separation patterns for user messages, and add monitoring for anomalous output patterns.

- **Establish structured error reporting for background tasks:** Route background task failures to an external notification channel so that a failed digest generation is visible without requiring manual log inspection.

---

## Horizon 3: 3-12 months (maturity and scale readiness)

These items are necessary before multi-user access or external production deployment.

- **Design multi-user authentication and authorization from the ground up:** If the platform is to serve more than one user, authentication must be rebuilt with per-user data isolation (row-level security or equivalent), user-scoped LLM budget enforcement, and session management. This is a significant architectural change and should be planned before implementation.

- **Implement a metrics and dashboarding layer:** Expose RED metrics (rate, errors, duration) per endpoint and per pipeline stage. Establish SLOs for the critical user journeys (digest generation, semantic search, LLM workspace response time).

- **Establish a release process and changelog:** Define a versioning scheme, maintain a changelog, and document the deployment procedure. This enables rollback, communication of changes, and a baseline for DORA metrics.

- **Conduct a formal threat model for the AI subsystem:** Commission or perform a structured STRIDE threat model specifically for the personal LLM workspace, covering prompt injection, context exfiltration, model routing manipulation, and cost runaway scenarios.

- **Evaluate connection pooling architecture for production:** Review whether the current NullPool configuration is appropriate for the target production deployment model. If moving from a local Docker environment to a managed serverless database, validate connection limits and pool behavior under concurrent requests.

- **Plan export and data portability features:** The export service is currently a stub. For production, users expect to be able to export their knowledge base in standard formats. This also has legal readiness implications.
