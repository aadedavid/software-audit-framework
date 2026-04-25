# Findings summary — Atlas Nexus (April 2026)

## Aggregate finding counts

| Severity | Count |
|---|---|
| Critical | 1 |
| High | 9 |
| Medium | 11 |
| Low | 4 |
| **Total** | **25** |

---

## Top 5 finding categories

The following categories represent the highest-impact clusters of findings. Descriptions are paraphrased; no specific file paths, code, or configuration details are included.

### 1. Absent authentication and authorization (Critical + High)

The platform exposes its full API surface with no authentication mechanism. All endpoints, including those that retrieve personal knowledge content, trigger AI inference calls, and configure delivery webhooks, can be accessed by any unauthenticated caller with network access to the server. This is the single most important remediation item and blocks any expansion of user access beyond the single-user local deployment scenario. Subfindings include the absence of both authentication and authorization checks, and the risk of elevated privilege through unprotected administrative operations.

### 2. Uncontrolled LLM cost exposure (High)

Multiple endpoints trigger LLM API calls, either synchronously or via fire-and-forget background tasks. Without per-request or per-period rate limiting, a caller can induce a large number of concurrent LLM completions, resulting in unbounded API spend. The digest generation endpoint, the ingestion pipeline, and the personal LLM workspace are all affected. This is compounded by the absence of authentication (any external caller can trigger these endpoints). No per-user, per-IP, or per-endpoint rate limits were found.

### 3. AI-specific risk surface in the personal LLM workspace (High)

The personal LLM workspace accepts arbitrary user messages that are combined with knowledge-base context and injected into model prompts. No documented mitigation strategy for prompt injection was found. Additionally, the workspace's model-routing logic (which delegates to different providers based on model name format) has no documented security review of how externally-supplied model identifiers are validated before being used in provider dispatch. The webhook delivery feature accepts user-configured URLs without SSRF validation.

### 4. Observability and operational readiness gaps (High + Medium)

The system lacks distributed tracing, metrics dashboards, alerting, and a deep health check endpoint. Background pipeline tasks (enrichment, digest generation, insight generation) can fail silently at the process boundary. The only failure signal is a structured log entry on the host, which requires manual log inspection to detect. There is no CI/CD pipeline, no automated deployment, and no defined incident response process. This cluster of findings is acceptable for a personal tool but must be addressed before production multi-user deployment.

### 5. Test coverage gap in AI pipeline components (High)

The AI enrichment pipeline, ranking formula, digest synthesizer, insight generator, and NEXUS chat service have no automated tests. Regressions in the core value-generating components of the platform are invisible until the owner observes degraded output quality. The existing test modules cover API endpoint contracts but do not exercise the agent logic, the LLM routing layer with real or mocked providers, or the scoring formula. Test coverage is estimated at below 10% of meaningful branch paths in the AI pipeline.
