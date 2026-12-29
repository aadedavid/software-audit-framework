---
description: SOFTWARE COMPLETENESS / MATURITY audit. Answers "how complete and ready is this system?" with an EXPLAINABLE 0-100% score. Evaluates dimensions not covered by the other 6 audits (docs, git hygiene, legal, commercial, operational, specification-vs-implementation, team readiness, product/UX completeness). Aggregates signals from the other audits and produces a final weighted sum. Part of the SAF framework.
user_invocable: true
---

# /audit-completeness - Maturity Score 0-100%

Answers the single question: **"how complete and mature is this system?"** with an explainable score.

## When to use

- User wants "how ready are we", "maturity score", "can we launch?"
- Final step of `/sw-quality-assessment` (consolidates the 6 technical audits + adds product/legal/commercial dimensions)
- Go/no-go launch decision
- Quarterly C-level review
- Due diligence

## Prerequisites

- Ideally have run the 6 prior audits (quality, complexity, security, performance, scalability, mobile) - this skill aggregates their scores.
- If not available, runs standalone on its NEW dimensions (docs, legal, commercial, operational, team).
- Template: `docs/auditorias/templates/completeness.md`

## Dimensions evaluated (17 + aggregators)

### New dimensions (owned by this audit)
1. **Technical documentation** - README, API docs, ADRs, glossary, newdev onboarding
2. **Git hygiene + release process** - conventional commits, semver, CHANGELOG, CODEOWNERS, PR/issue templates, branch strategy
3. **Legal readiness** - terms, privacy policy, LGPD DSAR, SBOM, dependency licenses
4. **Commercial readiness** - billing wired, pricing synced, refund policy, support channels, analytics funnel
5. **Operational readiness** - on-call, status page, incident process, postmortem culture, *runbooks*
6. **Team readiness** - newdev onboarding, knowledge silos, bus factor
7. **Specification vs implementation** - user stories mapped, roadmap tracking, features shipped %
8. **Product / UX completeness** - empty/loading/error states, i18n, broken flows detection

### Aggregators (pulled from other audits)
9. **ISO 25010 quality** (average of 8 characteristics) - from `/audit-quality`
10. **Manageable complexity** - from `/audit-complexity`
11. **Security** - from `/audit-security`
12. **Consolidated performance** (FE+BE+DB) - from `/audit-performance`
13. **Scalability** - from `/audit-scalability`
14. **Reliability** - from `/audit-scalability`
15. **Observability** - from `/audit-scalability`
16. **Mobile** - from `/audit-mobile`
17. **Testing + CI/CD** - meta-signal (coverage + pipelines + gates)

## Formula

```
maturity_pct = sum( (score_i / 5) * weight_i * 100 )
```

Where:
- `score_i` = dimension score 0-5
- `weight_i` = weight (sum = 100%)

Suggested weights (adjustable per project):

| Dimension | Default weight |
|---|---|
| ISO 25010 quality | 12% |
| Security | 12% |
| Testing + CI/CD | 10% |
| Consolidated performance | 8% |
| Reliability | 7% |
| Observability | 6% |
| Scalability | 6% |
| Manageable complexity | 5% |
| Technical documentation | 5% |
| Operational readiness | 6% |
| Git hygiene + release | 4% |
| Legal readiness | 4% |
| Commercial readiness | 4% |
| Product/UX completeness | 5% |
| Specification vs implementation | 3% |
| Mobile | 2% |
| Team readiness | 1% |
| **Total** | **100%** |

Weights are a starting point. B2C SaaS may weight Mobile higher (5%) and Commercial (7%). B2B enterprise may weight Security (15%) and Compliance more.

## Maturity tiers

| Score | Tier | Criteria |
|---|---|---|
| 0-30% | Prototype / MVP | Proof of concept, not for production. Ignores half the dimensions by design. |
| 31-50% | Private beta | Functional for happy paths. Security + reliability still immature. OK for testers. |
| 51-70% | Initial production | Runnable in prod with active supervision. Minimal observability. Legal + commercial partial. |
| 71-85% | Mature production | SLO defined, postmortem culture, serious docs, stable billing. Ready to grow. |
| 86-100% | Elite production | DORA elite in practices, zero open CRITICALs, proven operational excellence. Ref: mature SRE. |

## Flow

1. **Bootstrap:** if `docs/auditorias/` does not exist, create via `saf-templates`.
2. **Collect scores from the 6 previous audits** by reading `resultados/YYYY-MM-DD/*/auditoria-*.md` (regex parse of "Score: X/5").
3. **Audit new dimensions** (docs, git hygiene, legal, commercial, operational, team, spec-vs-impl, product UX). Each 0-5.
4. **Calculate contribution:** `contrib_i = (score_i / 5) * weight_i * 100`.
5. **Sum:** `maturity_pct = sum(contrib_i)`.
6. **Classify in tier** (Prototype / Beta / Initial production / Mature production / Elite production).
7. **Generate report:**
   - Final score + tier
   - Breakdown by dimension with visual bar + contribution
   - Top 5 gaps (largest `weight * (5 - score)`)
   - Plan to reach next tier
   - Comparison with baseline (if available in `historico/metrics.jsonl`)
8. **Save** to `resultados/YYYY-MM-DD/completude/auditoria-completude.md`.
9. **Append** to `metrics.jsonl` for temporal tracking.

## Expected chat output

```
Maturity Score: 67% - Initial production
──────────────────────────────────────
Top 5 gaps (highest impact):
1. Observability 1/5 x 6% = -4.8% potential
2. Reliability 1/5 x 7% = -5.6% potential
3. Testing + CI/CD 2/5 x 10% = -6.0% potential
4. Legal readiness 3/5 x 4% = -1.6% potential
5. Operational 1/5 x 6% = -4.8% potential

To reach "Mature production" tier (71%+):
- Implement Sentry + OTel (+3.6% directly)
- SLO 99.5% + top-5 runbooks (+4.2%)
- Vitest + 40% coverage (+3.0%)
= 77% projected
```

## Mandatory questions (10)

1. What is the current score and which tier?
2. Which dimensions contribute most negatively?
3. If investing 1 sprint (2 weeks), where is the ROI per % highest?
4. How many % away is the next tier?
5. Is there a dimension with score 0 or 1 that is a **launch blocker**?
6. Which 3 dimensions carry the highest risk of **regressing** without vigilance?
7. Actual DORA tier (based on metrics, not declarations)?
8. Are there user stories / PRD to compare against implementation? Coverage %?
9. Does documentation allow a new dev to contribute in < 1 week?
10. Does the CI/CD pipeline prevent regressions in the top 5 most critical dimensions?

## Principles

- **Explainability is the main feature.** Any stakeholder understands how the % was reached.
- **Weights are declared and adjustable per project.** Not universal.
- **Score is not a ranking between projects.** It is a temporal signal (this project today vs. last month).
- **Tier is not a medal.** It is a diagnosis to guide the next investment.

## References

- CMMI (Capability Maturity Model Integration) v2.0
- DORA State of DevOps 2024
- 12-factor app (12factor.net)
- AWS Well-Architected Operational Excellence pillar
- ISO/IEC 15504 (SPICE)
- Architectural Decision Records (adr.github.io)
- GitHub community health files standard
- OpenSSF Scorecard

## Related skills

- `/audit-quality`, `/audit-complexity`, `/audit-security`, `/audit-performance`, `/audit-scalability`, `/audit-mobile` - the 6 audits whose scores are aggregated
- `/sw-quality-assessment` - master orchestrator that invokes all including this one
