# SAF case study: AI Builder OS (April 2026)

## Project vision

AI Builder OS is a personal agentic operating system for solo builders and small teams. It accepts natural-language commands through a messaging channel, routes them through an intelligent classifier and a chain of specialized agents, and executes the full idea-to-deployment pipeline, including research, content generation, specification writing, code generation, preview deployment, and human-in-the-loop approval gates. The system is designed to operate autonomously on routine tasks while escalating irreversible or high-risk actions for explicit human confirmation, making it suitable for a power user managing multiple products in parallel without engineering support.

## Tech stack (category level)

| Layer | Category |
|---|---|
| Channel interface | Messaging platform bot (Python async) |
| Interpreter | Lightweight LLM (classification and routing) |
| Orchestration | Python agent framework (custom A2A pattern) |
| Build/deploy integrations | Version control API, BaaS, deployment platform (in-process MCP servers) |
| Database | Cloud-hosted PostgreSQL (BaaS provider) |
| Dashboard | Server-rendered TypeScript frontend |
| Hosting | Container platform (backend), frontend CDN (dashboard) |
| AI models | Three-tier strategy: nano/balanced/premium across two providers |

## Repo size

Medium - approximately 1,100 Python and TypeScript source files (excluding generated artifacts and dependencies), with the Python bot core accounting for roughly 11,000 lines.

## Top-line result

**SAF maturity score: 47 / 100 - Beta tier**

The system demonstrates a well-designed core loop and a thoughtful architecture, but remains in Beta due to incomplete observability, absent legal/commercial readiness, early-stage scalability controls, and a monitoring posture that relies on manual checks rather than automated instrumentation.

## Method statement

- Framework: SAF v3.1 (18-dimension completeness model)
- Audit run date: 2026-04-25
- Audit duration: approximately 3 hours (static analysis, no live environment access)
- Auditor: AI agent - Claude Sonnet 4.6 (claude-sonnet-4-6)
- Methodology: static code review, documentation analysis, architecture review against SAF rubric templates

## File index

| File | Contents |
|---|---|
| [executive-summary.md](executive-summary.md) | Narrative, top strengths, top risks, recommended focus |
| [per-axis-scores.md](per-axis-scores.md) | Score and rationale for each of the 6 audited axes |
| [heatmap.md](heatmap.md) | Findings count by axis and severity |
| [findings-summary.md](findings-summary.md) | Aggregate finding counts and top categories |
| [action-plan.md](action-plan.md) | Three-horizon action plan by category |
| [audit-method.md](audit-method.md) | Framework version, auditor, redaction policy, limitations |
