# Atlas Nexus — SAF case study (April 2026)

## Product vision

Atlas Nexus is a personal intelligence operating system designed for high-agency knowledge workers who simultaneously track multiple fast-moving domains. It continuously ingests content from heterogeneous sources (academic feeds, video platforms, scientific databases, syndicated blogs), enriches each item with AI-generated summaries, entity extraction, topic classification, and composite relevance scoring, then surfaces knowledge through daily digests, weekly syntheses, cross-source insight clusters, and a semantic search interface. The platform's flagship differentiator is a personal LLM workspace (NEXUS) that retrieves context from the curated knowledge base before every response, turning passive content curation into an active reasoning partner.

## Technology stack (category level)

| Layer | Category |
|---|---|
| Backend | Python async web framework, async ORM, task scheduler |
| AI pipeline | Two LLM providers (reasoning and fast tasks), vector embedding provider |
| Database | Relational database with vector extension (cosine similarity search) |
| Schema migrations | Declarative migration tool, 16+ applied migrations |
| Frontend | TypeScript, React meta-framework with App Router, data-fetching library, utility-first CSS |
| Containerization | Docker Compose for local development |
| External connectors | Academic APIs (2), video platform, scientific publishers (2), RSS, messaging platform |
| Deployment target | Cloud deployment platform + managed database service |

## Repo size category

- Backend: approximately 120+ Python source files, ~6,300 Python LOC (excluding virtual environment)
- Frontend: approximately 43 TypeScript/TSX source files, ~960-LOC typed API client
- Migrations: 16 applied schema migrations
- Test files: approximately 5 test modules

**Functional size estimate: Medium (300-600 IFPUG Function Points).** The system has 13+ database entities, 37+ REST endpoints, 6 external connector types, 2 LLM providers, and 4 major AI pipeline stages.

## Top-line score

| Dimension | Score (0-5) | Confidence |
|---|---|---|
| Code quality | 3 | High |
| Complexity | 3 | High |
| Security | 2 | High |
| Performance | 2 | Medium |
| Scalability / reliability / observability | 2 | High |
| Mobile | N/A (web platform) | N/A |
| Completeness / maturity | 38% — Beta tier | High |

**SAF maturity tier: Beta.** The system delivers end-to-end value on the happy path and demonstrates genuine architectural care, but lacks authentication, rate limiting, observability infrastructure, and the operational readiness expected for production serving of external users.

## Method statement

This audit was conducted by the SAF v3.1 framework using static code analysis, architectural review, configuration inspection, and documentation review. No penetration testing, no load testing, and no live environment access were performed. All sensitive details (file paths, code snippets, credentials, vendor specifics, internal routes) have been redacted in accordance with the public-output redaction policy. See `audit-method.md` for full limitations.

## Files in this case study

- `README.md` — this file
- `executive-summary.md` — 1-2 page narrative for a non-technical decision maker
- `per-axis-scores.md` — per-dimension scores with rationale and findings
- `heatmap.md` — axis-by-severity finding count matrix
- `findings-summary.md` — aggregate counts and top finding categories
- `action-plan.md` — three-horizon action plan (0-4 weeks / 1-3 months / 3-12 months)
- `audit-method.md` — method, auditor, limitations, and redaction policy
