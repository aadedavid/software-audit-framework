---
description: Complete software audit (Software Quality Assessment) covering 6 fronts in parallel: ISO 25010 quality, complexity, security, performance (FE+BE+DB), scalability+reliability+observability, and mobile. Produces an executive summary + heatmap + findings matrix + consolidated action plan. Uses the SAF framework documented in docs/auditorias/.
user_invocable: true
---

# /sw-quality-assessment - Complete SAF audit

Orchestrates the 6 specialized SAF (Software Audit Framework) audits and produces the consolidated outputs (executive summary, heatmap, CSV findings matrix, action plan).

## When to use

- Before a significant launch (public go-live, fundraising, due diligence)
- CTO onboarding / new architect staff
- Post severe incident (full review)
- Semester baseline cadence
- When the user asks to "audit this project", "quality assessment", "general health check"

## Prerequisites

- `docs/auditorias/` folder exists in the project (or is created on first use)
- Meta-framework read (`docs/auditorias/00-meta-framework.md`) - defines scales + rubric + priority_score
- Read access to code, configs, workflows, migrations

## Flow in 4 phases

### Phase 1 - Preparation + bootstrap (5 min)

1. **Automatic bootstrap if first use in project:**
   ```bash
   PROJETO_DIR="$(pwd)"
   TARGET="$PROJETO_DIR/docs/auditorias"
   if [ ! -d "$TARGET" ]; then
     mkdir -p "$TARGET"/{templates,consolidado,adrs,historico,resultados}
     cp ~/.claude/skills/saf-templates/*.md "$TARGET/"
     cp -r ~/.claude/skills/saf-templates/templates/* "$TARGET/templates/"
     touch "$TARGET/historico/metrics.jsonl"
     echo "# ADRs" > "$TARGET/adrs/README.md"
     echo "SAF bootstrapped at $TARGET"
   fi
   ```
2. Read `docs/auditorias/00-meta-framework.md` for scales + rubric.
3. Read `docs/auditorias/01-onboarding.md` for detailed procedure.
4. Create folder `docs/auditorias/resultados/YYYY-MM-DD/{qualidade,complexidade,seguranca,performance,escalabilidade,mobile,consolidado}/` with current date.
5. Initialize/append `docs/auditorias/02-evidence-catalog.md` (E-NNN registry).

### Phase 2 - Automated collection (10-30 min)

Run evidence collection commands from `01-onboarding.md` step 2:

- LOC + top files by size
- Cyclomatic complexity (lizard / radon)
- Tech debt markers (grep `any | TODO | FIXME | console.*`)
- Dep scan + secrets scan (`npm audit`, `trufflehog`)
- DORA metrics (git log, `gh pr list`)
- Tests + CI workflows

Save evidence to `02-evidence-catalog.md`.

### Phase 3 - 7 audits in parallel (15-30 min each)

Spawn Opus agents in parallel (one per audit), each referencing the corresponding template:

| # | Audit | Agent | Template |
|---|---|---|---|
| 1 | Quality | `/audit-quality` | `docs/auditorias/templates/qualidade.md` |
| 2 | Complexity | `/audit-complexity` | `docs/auditorias/templates/complexidade.md` |
| 3 | Security | `/audit-security` | `docs/auditorias/templates/seguranca.md` |
| 4 | Performance | `/audit-performance` | `docs/auditorias/templates/performance.md` |
| 5 | Scalability / reliability / observability | `/audit-scalability` | `docs/auditorias/templates/escalabilidade-reliability-observabilidade.md` |
| 6 | Mobile (if applicable) | `/audit-mobile` | `docs/auditorias/templates/mobile.md` |
| 7 | Traceability (if FE+BE coupled / 5+ modules) | `/audit-traceability` | `docs/auditorias/templates/rastreabilidade.md` |

Each agent fills `resultados/YYYY-MM-DD/<audit>/auditoria-<audit>.md` + appends findings to `resultados/YYYY-MM-DD/consolidado/matriz-achados.csv`.

### Phase 4 - Consolidation (15 min)

1. Open `resultados/YYYY-MM-DD/consolidado/matriz-achados.csv` - should contain findings from all 6 audits.
2. Calculate `priority_score` for each row: `impact * probability * (5 - effort)`.
3. Fill in:
   - `consolidado/sumario-executivo.md` (C-level, 1-2 pages)
   - `consolidado/heatmap.md` (dimension x severity, module x risk)
   - `consolidado/plano-de-acao.md` (short/medium/long, with suggested owner)
4. Record key metrics in `historico/metrics.jsonl` (one JSON line per execution).

## Expected output

At the end, the user sees:

1. **Executive summary** in chat (1 block)
2. Paths to documents in `resultados/YYYY-MM-DD/`
3. Link to findings matrix (if > 10 findings, reference path; otherwise show top 10)
4. Priority score + next 5 actions with SLA
5. Comparison with previous audit if `historico/metrics.jsonl` has a prior line

## Adaptations by scope

- **Quick assessment (< 1h)**: only 3 base audits (quality + complexity + security). Skip perf/scalability/mobile.
- **Full pre-launch (2-4h)**: all 6.
- **Targeted** (e.g. "just performance"): use the individual skill `/audit-performance`.

## Principles

- **Evidence-based.** Each finding references evidence in `02-evidence-catalog.md`.
- **Rerunnable.** Finding IDs are stable across runs. `metrics.jsonl` accumulates.
- **Actionable.** Each finding has a concrete fix + suggested owner + deadline.
- **Scale separation.** Never mix quality + complexity + security into a single score.

## Dependencies

- Repository with read access.
- `gh` CLI authenticated for DORA metrics.
- Opus available for subagents (each agent consumes ~$0.30-0.60 in tokens).

## Related skills

- `/audit-quality`, `/audit-complexity`, `/audit-security`, `/audit-performance`, `/audit-scalability`, `/audit-mobile` - individual audits
- Framework reference: `docs/auditorias/00-meta-framework.md` (when inside a project using SAF)
