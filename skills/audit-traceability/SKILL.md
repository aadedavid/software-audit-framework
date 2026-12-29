---
description: TRACEABILITY / SPECIFICATION audit (7th SAF front). Reverse-engineers the codebase to produce a traceability matrix (Idea->Hypothesis->Spec->Use Case->Acceptance Criteria->Data Model->Code->Test->Deployment), a use case catalog with ACs (Given/When/Then) and test scenarios, and detects FE<->BE contract gaps (calls to non-existent endpoints, orphaned endpoints, missing audit log, missing Pydantic validation, type mismatches such as empty-string->date). Use when the user asks for "traceability matrix", "document use cases", "acceptance criteria", "traceability", "spec recovery", or when investigating an edge-case FE<->BE bug. Part of the SAF framework.
user_invocable: true
---

# /audit-traceability - Traceability audit (7th SAF front)

Reverse-engineers the specification from the code: what the system **actually** does today, linked in a traceable chain from requirement to deployment. Complements the 6 backward-looking SAF audits with the *specification-linking* dimension (forward + linking).

## Why it exists (gap it fills)

The 6 SAF fronts (quality, complexity, security, performance, scalability, mobile) evaluate **the quality of what exists**. None of them answers: *what are the use cases? does each one have an AC? does each frontend call have a backend endpoint? does each endpoint have a test?* **FE<->BE edge bugs** (non-existent endpoint, type mismatch, missing audit log) slip through undetected because no front crosses both ends. This skill closes that gap.

Founding principle (the lesson that originated this skill): **bug analysis is traceability-first, not technical-cause-first.** Before hypotheses about infra/DB, ask: which UC? which AC was violated? what is the FE->BE contract including **types**?

## When to use

- User asks for "traceability matrix", "document use cases", "acceptance criteria", "test scenarios", "spec recovery", "traceability"
- Project crosses the CLAUDE.md threshold (5+ modules OR 10+ use cases OR sensitive data OR horizon >6 months)
- Investigation of an FE<->BE edge bug (broken form, button with no effect, silent 404)
- QA onboarding / test contract
- Part of a `/sw-quality-assessment` (invoked by the orchestrator as front 7)

## Prerequisites

- Read `docs/auditorias/00-meta-framework.md` (scales + rubric + priority_score)
- Template: `docs/auditorias/templates/traceability-matrix.md` (copied from `~/.claude/skills/saf-templates/` on bootstrap)
- Access to FE + BE code + migrations/schema

## Flow in 5 steps

### Step 1 - Frontend inventory (10-20 min)

1. **Routes:** parse the router (`App.js`/`App.tsx`/`routes.*`) -> list pages and paths.
2. **Network calls per page:** grep `axios.{get,post,put,patch,delete}` + `fetch(` in each page/hook.
   ```bash
   grep -rnE "axios\.(get|post|put|patch|delete)\(|fetch\(" frontend/src/ | grep -oE "/api/[a-zA-Z0-9_/{}\$-]+"
   ```
3. **Payloads + field types:** for forms, capture the `formData`/body and the **type of each field** (especially `<input type="date|number">` that emit `""` when empty - classic bug source).

### Step 2 - Backend inventory (10-20 min)

1. **Endpoints:** grep for route decorators.
   ```bash
   grep -rnE "@(api_)?router\.(get|post|put|patch|delete)\(|@app\.(get|post|put|patch|delete)\(" backend/ \
     | sed -E "s/.*\((get|post|put|patch|delete)//I"
   ```
2. **Handlers + Pydantic models:** for each endpoint, the input model and the types of its fields.
3. **Tables touched + audit:** which `.table('X')`, and whether `log_audit(`/`_persist_audit`/trigger is present.
4. **Real schema vs source:** if DB access is available, validate actual columns/types/constraints (do not trust `schema.sql` which may be outdated). Key command:
   ```sql
   SELECT column_name, data_type, is_nullable FROM information_schema.columns
   WHERE table_schema='public' AND table_name='<tbl>' ORDER BY ordinal_position;
   ```

### Step 3 - FE<->BE cross-reference (gap detection) (10 min)

For each FE call, match against a BE endpoint (method + path, normalizing `{id}` vs `${var}`):

| Gap | Detection | Typical severity |
|-----|----------|-------------------|
| **Non-existent endpoint** (latent 404) | FE call with no matching BE endpoint | HIGH (silent broken UX) |
| **Orphaned endpoint** (dead code) | BE endpoint with no FE/external consumer | LOW-MEDIUM |
| **Type mismatch** | FE field emits `""`/`undefined` for non-string BE type (date/number/uuid/bool) | HIGH (INSERT/UPDATE fails) |
| **Missing audit log** | mutation (POST/PUT/PATCH/DELETE) without `log_audit` | MEDIUM (compliance) |
| **Missing validation** | uniqueness/FK not checked in handler (e.g. duplicate phone, non-existent client_id) | MEDIUM |
| **Missing test** | UC with no corresponding test in `tests/` | MEDIUM |
| **entity_type not allowed** | `log_audit(entity_type=X)` where X is not in CHECK constraint | HIGH (INSERT rollback) |

### Step 4 - Matrix + use case catalog (20-40 min)

1. **Matrix** (`docs/traceability.md`): master table with `UC-ID | module | action | FE | BE | table(s) | type | audit | FE<->BE status | gap`. Keep a routing section + change history.
2. **Catalog** (`docs/use-cases-acceptance-criteria.md`): per UC - description, actors, preconditions, flow, **ACs Given/When/Then**, test scenarios (happy + edge + error). Reference by **function/endpoint name**, not line number (those shift with formatting).

### Step 5 - Findings in SAF format (10 min)

Each gap becomes a row in `resultados/YYYY-MM-DD/consolidado/matriz-achados.csv` with `audit_type=traceability`, `priority_score = impact * probability * (5 - effort)`. Each finding references E-NNN in the evidence catalog.

## Deliverables

| File | Content |
|---------|----------|
| `docs/traceability.md` | **Impact matrix**: object (endpoint/view) -> consumers -> status + auto-generated inventory section |
| `docs/use-cases-acceptance-criteria.md` | UC catalog + ACs (list + Given/When/Then for critical ones only) + test scenarios |
| `scripts/gen_traceability.*` (optional, high ROI) | Deterministic generator (grep) that regenerates the inventory and runs as a **CI gate** (`--check` fails if FE calls a non-existent endpoint) |
| `docs/auditorias/.../matriz-achados.csv` | Gaps as prioritized findings (append) |
| `docs/auditorias/02-evidence-catalog.md` | E-NNN of factual findings (append) |

> **Reference inspiration:** an auto-generated impact matrix produced by grep, with `--check`/`--write` modes. For SPA+API stacks (e.g. React+FastAPI), the generator crosses `axios(...)` calls from the FE against `@router` declarations in the BE and flags mismatches - a gain that Next.js-directly-on-DB stacks don't have. **Do not** replicate a theoretical 9-link chain per UC: that is over-engineering. Document only what protects against regression.

## 5 mandatory questions (answer at the end)

1. **Spec coverage:** % of use cases with a documented AC?
2. **FE<->BE integrity:** how many FE calls have no endpoint? how many orphaned endpoints?
3. **Test coverage:** % of critical UCs with a test?
4. **Biggest open traceability risk?**
5. **Does the FE<->BE data contract have a type mismatch in any form?** (date/number/uuid receiving `""`)

## Anti-patterns this skill hunts (checklist)

- [ ] `<input type="date">` optional -> body with `""` -> `date` column (use `value || null` in FE or Pydantic coercion)
- [ ] UI button (edit/delete) calling a non-existent endpoint
- [ ] Mutation without an audit trail
- [ ] `entity_type` logged outside the audit_log CHECK constraint
- [ ] Generic `toast.error("Save error")` hiding the real backend `detail`
- [ ] FK referenced in payload but not validated (insert breaks or creates orphan)

## What this is NOT

- Does not replace writing specs for new features (use `spec-writer` for forward-from-idea).
- Does not run the tests (generates the scenarios; execution is QA/CI's job).
- Is not the ISO quality audit (it is the requirement<->code<->test link, not the quality score).
