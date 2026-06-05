# Documentation index

Finding the right document in a growing project should take seconds, not minutes. This index is the single front door to all project documentation. It is organized by intent ("I need to...") rather than by file hierarchy, because developers rarely think in hierarchies - they think in goals. Every row answers one question: given what I need to do right now, where do I go first?

This file is not a substitute for the documents it links to. It is a navigation layer that reduces the cognitive cost of onboarding and minimizes the time lost to "where is the thing that tells me how to do X?"

Keep this file short and honest. A row that points to a document that does not exist is worse than no row at all.

---

## Quick navigation

| I need to... | Go to | Why this file |
|---|---|---|
| Understand what this system does and why it exists | `README.md` | Top-level overview: purpose, key concepts, and project status in under five minutes |
| Trace a feature from requirement to implementation to test | `docs/traceability-matrix.md` | Maps every significant item (feature, endpoint, database object) to its spec, code, and test |
| See all active use cases and acceptance criteria | `docs/living-documentation.md` | The authoritative list of what the system must do, with links to the tests that prove it |
| Understand why a specific architectural decision was made | `docs/decisions/` | Architecture Decision Records (*ADRs*) catalog, one file per decision, with context and rejected alternatives |
| Run the automated test suite | `tests/README.md` | Step-by-step instructions for running unit, integration, and end-to-end tests locally and in CI |
| Deploy the application to the production environment | `docs/runbooks/deploy.md` | Pre-deploy checklist, deployment commands, post-deploy verification steps, and rollback procedure |
| Respond to a live incident or outage | `docs/runbooks/incident-response.md` | Incident classification, escalation contacts, triage steps, and post-mortem template |
| Understand the API contract (request/response shapes, auth, error codes) | `docs/api/openapi.yaml` | OpenAPI specification; import into Postman, Insomnia, or any OpenAPI-compatible client |
| Understand the data model (tables, columns, relationships, enums) | `docs/data-model.md` | Entity-relationship diagram and field-level annotations; generated from migrations when possible |
| See what is planned for the next sprint and beyond | `docs/roadmap.md` | Prioritized backlog, current sprint scope, and milestone targets |
| Set up the project locally for the first time | `docs/contributing.md` | Prerequisites, local environment setup, branch naming conventions, and PR checklist |
| Configure environment variables and secrets | `docs/configuration.md` | All environment variables, their purpose, allowed values, and which ones are required vs optional |
| Read the project's governance and engineering principles | `docs/governance/principles.md` | Non-negotiable engineering standards, code review expectations, and decision-making process |
| Find the on-call schedule and escalation contacts | `docs/governance/on-call.md` | Who is on call this week, how to page them, and what falls within on-call scope |
| Understand how to add a new database migration | `docs/runbooks/migrations.md` | Migration naming conventions, safety rules (no destructive changes without a plan), and rollback strategy |
| Read the security threat model | `docs/security/threat-model.md` | Trust boundaries, data classification, known attack surfaces, and mitigations |
| Understand monitoring, alerts, and dashboards | `docs/observability.md` | Links to dashboards, alert definitions, SLO targets (error budget), and log query examples |
| Generate or update the traceability matrix automatically | `scripts/sync_traceability.py` | Automation script that greps source tree and diffs against `docs/traceability-matrix.md` |

---

## Document ownership

Each row in the navigation table implies an owner: the team or individual responsible for keeping the linked document accurate. Ownership does not mean sole authorship - it means someone is accountable for noticing when the document becomes stale and raising it.

When starting a new project from this template, assign owners to at least the following documents before the first sprint ends:

- `README.md` - typically the team lead or project owner
- `docs/traceability-matrix.md` - typically the engineering lead
- `docs/living-documentation.md` - shared between product and engineering
- `docs/runbooks/deploy.md` - the team member who owns the deployment pipeline
- `docs/runbooks/incident-response.md` - the on-call rotation lead

Documents without an owner will drift. The index makes ownerless documents visible: if no one can answer "who updates this?", that is the first thing to fix.

---

## Maintenance

This index should be updated whenever a new category of documentation is added to the project - not whenever a document within an existing category is added. The signal is "we now have a new type of thing" (e.g., "we just added runbooks" or "we just adopted ADRs"), not "we added the fifth runbook."

The owner of a given row is the team or person responsible for the linked document. When a document is deleted or renamed, the row in this index must be updated in the same commit. A broken link here is higher-visibility than a broken link buried in a subsection of another doc, so the cost of not maintaining it is higher.

Review this file at each major milestone or release. Ask: is every linked document still accurate? Is there a new category of intent that new team members repeatedly search for but cannot find here?

A useful signal that this index needs attention: a new team member asks "where is X?" and the answer is not a row in this table. That question is a pull request waiting to happen.
