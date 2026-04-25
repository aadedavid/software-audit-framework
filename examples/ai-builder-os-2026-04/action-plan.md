# Action plan

## Horizon 1: must-fix (0-4 weeks)

1. **Add authentication to the administrative dashboard** - Introduce at minimum a server-side auth check (shared secret, OAuth provider, or IP allowlist) before any dashboard route is rendered. No pipeline data should be publicly accessible.

2. **Implement per-user rate limiting at the channel interface** - Add a per-user token budget gate that runs before any LLM call is dispatched, independent of the global budget monitor. This prevents a single session from exhausting shared capacity.

3. **Persist deploy guard state to the database** - Move pending confirmation records from process memory to the existing database backend. This ensures that a container restart between confirmation steps does not silently invalidate an in-progress deploy authorization.

4. **Enable centralized structured logging** - Route all Python logger output to a centralized log sink with at minimum error-level alerting. Even a lightweight setup with a hosted log service achieves the goal. The execution traces table alone is insufficient for operational awareness.

5. **Add secret scanning to the CI pipeline** - Integrate a secret scanning step in the version control CI workflow to catch accidental credential commits before they reach the remote. Document a minimum rotation cadence for each long-lived credential.

## Horizon 2: should-fix (1-3 months)

1. **Define and publish a formal SLO for the core interaction loop** - Establish p95 response time and uptime targets, even if self-imposed, and instrument them. Start with the two most critical paths: message-to-ACK and message-to-result for common commands.

2. **Migrate background loop state to a durable store** - Implement the Redis (or database-backed) session state that is already planned in the architecture but deferred. This unblocks reliable loop auto-resume after container restarts.

3. **Extract the two largest bot modules into cohesive sub-modules** - The core bot file and the command dispatcher are the highest-complexity files in the codebase. Extracting well-scoped domains from each reduces the blast radius of future changes and makes the eval surface more targeted.

4. **Add a health check endpoint to the bot service** - Implement shallow and deep health checks on the container service. Shallow for liveness, deep for database and downstream API connectivity. This enables the hosting platform to restart unhealthy instances automatically.

5. **Introduce prompt injection defenses** - Add at minimum input sanitization at the interpreter layer and a declarative policy that prevents the bot from executing actions outside its defined action vocabulary based on raw user input. The full NeMo Guardrails integration can remain deferred, but a basic defensive layer should be active.

6. **Create a lightweight incident response runbook** - Document the five most likely failure modes (bot silent, deploy stuck, database unreachable, LLM provider unavailable, dashboard down) with step-by-step diagnosis and recovery steps. Keep it in the docs folder, consulted alongside the production learnings document.

## Horizon 3: nice-to-have (3-12 months)

1. **Publish a privacy policy and define a data retention policy** - As a prerequisite for any external user onboarding, document what data is stored, for how long, under what legal basis, and how a data subject can request deletion or correction.

2. **Add integration and end-to-end test automation** - Extend the eval suite beyond unit-level guard checks to cover the full command-to-state-change flow in a staging environment. This is especially important for the MCP agent path which currently has no automated integration coverage.

3. **Implement distributed tracing end-to-end** - Instrument the full request path from channel receipt through classifier, agent dispatch, LLM call, and database write with correlated trace IDs. This makes latency breakdowns and failure attribution possible without manual log correlation.

4. **Document and test a formal backup and restore procedure** - Execute a restore drill using the database provider's point-in-time recovery capability, document the RPO/RTO achieved, and schedule quarterly repeats.

5. **Design and validate a horizontal scaling path** - Document what changes would be needed to run multiple bot instances concurrently and validate that the state machine remains consistent under concurrent message processing. Even if single-instance operation is acceptable for the current scale, the path should be known.

6. **Introduce a CHANGELOG and semantic versioning discipline** - Establish a lightweight release process with a dated CHANGELOG and version tags. This supports operational auditability and makes it easier to identify which version is running in production after a deploy.
