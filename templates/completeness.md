# Completeness / maturity audit — {{ PROJECT }}

- **Date:** YYYY-MM-DD
- **Auditor:** name / agent
- **Standards:** CMMI v2.0, DORA 2024, 12-factor app, AWS Well-Architected Operational Excellence, ISO/IEC 15504 (SPICE), adr.github.io, GitHub community health files, OpenSSF Scorecard
- **Scope:** explainable 0-100% score answering "how complete and production-ready is this system?"

## Executive summary

**Maturity score: _XX_% | Tier: _Prototype / Beta / Initial production / Mature production / Elite production_**

_3 primary gaps + 3 next actions._

## Tiers

| Score | Tier | Criteria |
|---|---|---|
| 0-30% | Prototype/MVP | PoC, not for production. Half the dimensions at 0-1. |
| 31-50% | Beta | Happy paths ok; security + reliability immature. Accepts testers. |
| 51-70% | Initial production | Aggregators >=3. Minimum legal. Prod billing. Fit for paying users with supervision. |
| 71-85% | Mature production | SLO defined, postmortem culture, serious docs. Formal SLA possible. |
| 86-100% | Elite production | DORA elite, chaos engineering, mutation testing, release automation. |

## 18 dimensions

### Aggregators (pulling from the other 6 audits) - total weight 41%

| Dim | Name | Weight | Source |
|---|---|---|---|
| D1 | Code quality (ISO 25010) | 8% | `/audit-quality` |
| D2 | Controlled complexity | 5% | `/audit-complexity` |
| D3 | Security (AppSec) | 10% | `/audit-security` |
| D4 | Performance (FE+BE+DB consolidated) | 6% | `/audit-performance` |
| D5 | Scalability/Reliability/Observability | 9% | `/audit-scalability` |
| D6 | Mobile readiness | 3% | `/audit-mobile` |

**Rule:** if an audit was not run, score = 0 and mark "not run". Silent zero is prohibited.

### Standalone (completeness-specific) - total weight 59%

| Dim | Name | Weight | What it measures |
|---|---|---|---|
| D7 | Technical documentation | 7% | README + API docs + ADRs + runbooks + onboarding + glossary |
| D8 | Git hygiene | 3% | Conventional commits + semver + branch protection + hooks |
| D9 | Release process | 3% | CHANGELOG + release notes + versioning + cadence |
| D10 | Community health files | 2% | CODEOWNERS + PR/issue templates + SECURITY/CONTRIBUTING/CoC |
| D11 | Legal readiness | 5% | Terms + privacy + LGPD (Brazil's General Data Protection Law) DSAR + SBOM + licenses |
| D12 | Commercial readiness | 4% | Prod billing + pricing sync + support + refund + funnel analytics |
| D13 | Operational readiness | 6% | On-call + status page + incident process + postmortem + runbooks |
| D14 | Team readiness / bus factor | 3% | New-dev onboarding + reviews + distributed knowledge |
| D15 | Product/UX completeness | 5% | Empty/loading/error states + i18n + a11y AA + complete flows |
| D16 | Specification vs implementation | 3% | User stories mapped + traceable roadmap + PRs linked to issues |
| D17 | Testing maturity (process) | 5% | Pyramid + CI as gate + flaky tracking + automated regression |
| D18 | Compliance / audit trail | 2% | Auditable logs + retention + immutability + SIEM |

**Total weights: 100%.** Adjust by product type (B2C SaaS may weight Mobile + Commercial higher; B2B enterprise may weight Security + Compliance + Legal higher).

## Scoring rubric (0-5) per dimension

Standard inspired by CMMI / ISO 15504:

| Score | Name | Description |
|---|---|---|
| 0 | Absent | Dimension does not exist |
| 1 | Ad-hoc | Informal, dependent on individuals |
| 2 | Initial | Exists but inconsistent |
| 3 | Defined | Standardized and documented |
| 4 | Managed | Measured and continuously improved |
| 5 | Optimized | Market reference, automated |

Each dimension has a specific rubric (see details below).

## Calculation formula

```
maturity_pct = Σ (score_i / 5) × weight_i × 100

Where:
  score_i ∈ {0,1,2,3,4,5}
  weight_i ∈ [0,1], Σ weight_i = 1.0
```

**Contribution per row:** `contrib_i = (score_i / 5) × weight_i × 100`.

## Calculation worksheet

| # | Dimension | Score/5 | Weight | Contribution | Visual bar |
|---|---|---|---|---|---|
| D1 | Code quality | _ | 8% | _% | ░░░░░░░░░░ |
| D2 | Complexity | _ | 5% | _% | ░░░░░░░░░░ |
| D3 | Security | _ | 10% | _% | ░░░░░░░░░░ |
| D4 | Performance | _ | 6% | _% | ░░░░░░░░░░ |
| D5 | SRO | _ | 9% | _% | ░░░░░░░░░░ |
| D6 | Mobile | _ | 3% | _% | ░░░░░░░░░░ |
| D7 | Documentation | _ | 7% | _% | ░░░░░░░░░░ |
| D8 | Git hygiene | _ | 3% | _% | ░░░░░░░░░░ |
| D9 | Release process | _ | 3% | _% | ░░░░░░░░░░ |
| D10 | Community health | _ | 2% | _% | ░░░░░░░░░░ |
| D11 | Legal | _ | 5% | _% | ░░░░░░░░░░ |
| D12 | Commercial | _ | 4% | _% | ░░░░░░░░░░ |
| D13 | Operational | _ | 6% | _% | ░░░░░░░░░░ |
| D14 | Team readiness | _ | 3% | _% | ░░░░░░░░░░ |
| D15 | Product/UX | _ | 5% | _% | ░░░░░░░░░░ |
| D16 | Spec tracking | _ | 3% | _% | ░░░░░░░░░░ |
| D17 | Testing | _ | 5% | _% | ░░░░░░░░░░ |
| D18 | Audit trail | _ | 2% | _% | ░░░░░░░░░░ |
| | **Total** | | **100%** | **_%** | |

## Top 5 gaps (highest score impact)

Ranked by `(5 - score) × weight`:

1. _Dim X_: current score _Y_/5, weight _Z_%, potential gap _W_pp
2. ...

## Plan for next tier

**Current tier:** _X_. **Target tier:** _X+1_. **Delta needed:** _N_ percentage points.

Specific tasks to reach the next tier:

- [ ] _task_ (dim _X_, estimate _+Y_%)
- [ ] ...

## Comparison with baseline

| Date | Maturity | Tier | Delta |
|---|---|---|---|
| _previous_ | _YY_% | _tier_ | - |
| _current_ | _XX_% | _tier_ | _+-Z_pp |

Month-by-month evolution: see `history/metrics.jsonl`.

## 10 required questions

1. Does the executable README quickstart work on a clean clone?
2. Are there ADRs recording architectural decisions for the last 10 relevant changes?
3. Are CODEOWNERS + PR template + issue templates + SECURITY.md + branch protection active?
4. Is CHANGELOG up to date + keepachangelog format + last release <30 days?
5. Are Terms + Privacy + LGPD legal bases published and reviewed in the last 12 months?
6. Is billing in real production (not sandbox) + pricing page consistent with gateway price_ids?
7. Is on-call rotation defined + runbooks for top 5 alerts?
8. Is bus factor per domain >=2 + onboarding documented for <2 days ramp-up?
9. Do critical flows have systematic empty/loading/error states + WCAG AA a11y?
10. Do sensitive actions generate audit log (who/what/when) + retention policy defined?

**Any "I don't know" counts as score 0** until evidence to the contrary.

## Principles

- **Explainability is the primary feature.** Any stakeholder can understand the percentage.
- **Weights are declared and adjustable.** Not universal - adapt by product type.
- **Score is temporal, not a ranking.** Use only as a signal of evolution.
- **Evidence-based.** Each score has evidence in `02-evidence-catalog.md`.
- **Tier is not a medal.** It is a diagnosis to guide the next investment.
