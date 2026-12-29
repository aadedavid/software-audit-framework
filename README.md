# software-audit-framework

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)
![GitHub Stars](https://img.shields.io/github/stars/aadedavid/software-audit-framework?style=social)

## Scanners find issues. SAF explains readiness.

The first evidence-based, AI-runnable audit framework that turns 12 axes of fragmented signals into one explainable risk and maturity report.

*Tools generate signals. SAF generates judgment.*

---

## Why SAF

**Problem.** Engineering leaders and indie founders cannot answer "is this system actually production-ready?" with a single defensible number. SonarQube reports code smells, Snyk reports CVEs, Lighthouse reports LCP, DORA reports deploy cadence. None of these answer the strategic question that gets asked before approving launch, payroll, an acquisition, or the first paying customer. The result is a multi-week gut-feel exercise that ends in a slide deck no one trusts.

**Approach.** SAF is a vendor-neutral, evidence-based audit framework run by AI agents that produces one explainable 0-100 score across 12 weighted axes. Every score traces to numbered evidence in a catalog. Every weight is declared and adjustable per archetype profile (B2C SaaS, B2B SaaS, OSS library, indie product, mobile-first, AI/LLM product). Every finding ships with `priority_score = impact × probability × (5 - effort)`, ordered by ROI.

**Outcome.** A CTO finishes a 4-hour run with a tier label (Prototype to Elite), a heatmap of where the system bleeds, an action backlog ordered by ROI, and a `metrics.jsonl` line that lets the next audit show literal progress. Indie founders run the same framework with a different archetype profile and get the same artifact at their scale. Acquirers run a pre-mortem in a day.

---

## What SAF audits

### Current audits (v3.5, available now)

| Skill | Focus | Typical stakeholder |
|---|---|---|
| `/audit-quality` | ISO/IEC 25010 (8 characteristics) + WCAG 2.2 AA + Core Web Vitals | Engineering manager, tech lead |
| `/audit-complexity` | 3 lenses (essential/accidental/absolute) + McCabe + Cognitive + Function Points | Architect, staff engineer |
| `/audit-security` | OWASP ASVS 5.0 + STRIDE + LGPD/GDPR + dependency scan | Security officer, DPO |
| `/audit-performance` | Core Web Vitals + latency budget + query plans (FE + BE + DB) | Performance engineer, SRE |
| `/audit-scalability` | SLO/SLI + error budget + chaos + three pillars + DORA | SRE, staff engineer |
| `/audit-mobile` | 4 paradigms (responsive/PWA/native/hybrid) + OWASP MASVS | Mobile engineer, PM |
| `/audit-completeness` | Maturity score 0-100% - currently the meta-aggregator for all axes | CTO, tech lead |

### Planned audits (v4, H2-H3 2026)

| Skill | Horizon | What it covers |
|---|---|---|
| `/audit-spec-alignment` [v4 H2] | H2 | Spec-vs-implementation gap, acceptance criteria coverage, orphaned requirements |
| `/audit-operational-readiness` [v4 H2] | H2 | Runbooks, on-call, SLO validation, statuspage, incident history |
| `/audit-delivery-devex` [v4 H2] | H2 | DORA 5 metrics (including 2025 rework rate) + SPACE framework |
| `/audit-oss-readiness` [v4 H3] | H3 | OpenSSF Scorecard, SBOM, license compliance, REUSE |
| `/audit-ai-readiness` [v4 H3] | H3 | Prompt injection, model cards, AI SBOM, repo health for AI-assisted workflows |

`/audit-mobile` acts as a conditional modifier in v4 - it runs only for the `mobile-first` archetype and contributes to the Performance and Product/Commercial axes rather than standing alone.

---

## SAF 360 score

SAF produces three co-equal outputs from every audit run:

1. **Overall score (0-100)** - single index for executive communication and trend tracking
2. **Per-axis scores** - 12-axis breakdown showing exactly where the system bleeds
3. **Prioritized Risk Register** - findings ordered by `priority_score = impact × probability × (5 − effort)` with business risk articulated for each

> **SAF Score is a decision-support index, not a certification.** A score of 72 in a healthcare system can carry more risk than a score of 55 in a content app. Always read the score together with per-axis breakdown and the Risk Register.

> The formal 12-axis SAF 360 Score lands in v4 (H2, targeting May-July 2026). The current v3.1 release covers the 7 existing audits with their own scoring rubrics and a maturity score computed inside `/audit-completeness`. The axis model below describes the v4 target so you can understand where the framework is heading.

### The 12 axes

| Axis | Weight | Primary skill |
|---|---|---|
| Functional completeness | 12% | `/audit-spec-alignment` (v4) |
| Specification alignment | 10% | `/audit-spec-alignment` (v4) |
| Code quality & maintainability | 10% | `/audit-quality` |
| Complexity & size | 8% | `/audit-complexity` |
| Security & privacy | 12% | `/audit-security` |
| Performance | 8% | `/audit-performance` |
| Scalability & architecture | 8% | `/audit-scalability` |
| Reliability & operations | 10% | `/audit-scalability` + `/audit-operational-readiness` (v4) |
| Testing & quality gates | 7% | `/audit-quality` (testability facet) |
| DevEx, Git & release | 5% | `/audit-delivery-devex` (v4) |
| Product/commercial readiness | 5% | `/audit-completeness` (refactored) |
| Legal, compliance & OSS | 5% | `/audit-oss-readiness` (v4) |

**Total: 100%.**

### Formula

```
SAF_360_SCORE = Σ (axis_score_0_to_5 / 5 × axis_weight) × 100
```

Each axis is scored 0-5 by the auditing agent against a rubric with numbered evidence references. The formula normalizes each axis to a 0-1 range, weights it, and sums to a 0-100 score.

### Tiers

| Score | Tier | What it means |
|---|---|---|
| 0-30 | Prototype | Proof of concept; not safe for paying customers |
| 31-50 | Beta | Happy paths work; security and reliability are immature |
| 51-70 | Initial production | Fit for paying customers with active supervision |
| 71-85 | Mature production | SLO defined, postmortem culture, SLA is defensible |
| 86-100 | Elite | DORA Elite performance, chaos engineering, mutation testing |

### Sample Risk Register output

| # | Finding | Axis | Severity | Confidence | Effort | Priority | Business risk |
|---|---|---|---|---|---|---|---|
| 1 | No rate limit on /login endpoint | Security | High | High | Low | P0 | Credential stuffing, account takeover |
| 2 | Database backup never tested in restore drill | Reliability | High | Medium | Medium | P0 | Data loss in incident, hours of downtime |
| 3 | Public route /api/users exposes email + role | Security | Critical | High | Low | P0 | PII leak, LGPD violation |
| 4 | No error monitoring (Sentry/Datadog/etc.) | Reliability | High | High | Low | P1 | Incidents discovered by users, not team |
| 5 | God component AppShell (>800 LOC, 12 responsibilities) | Code Quality | Medium | High | Medium | P2 | Slow onboarding, change risk |

---

## How SAF compares

| Tool | Layer | Score scope | Evidence-first | AI-runnable | Cross-domain | License |
|---|---|---|---|---|---|---|
| SonarQube / Cloud | Code | Code quality + security hotspots | Yes (file:line) | No | No | LGPL / Commercial |
| Semgrep / CodeQL | Code | SAST patterns | Yes | No | No | LGPL / proprietary |
| CAST Highlight | Code | ISO 5055 + tech debt | Partial | No | Code-only | Commercial |
| Lighthouse / PSI | Frontend perf | Web Vitals, accessibility | Yes | No | No (FE only) | Apache-2 |
| DORA reports | Delivery metrics | 5 metrics | Aggregate only | No | No (delivery only) | N/A |
| OpenSSF Scorecard | OSS posture | 18 OSS checks | Yes | Partial | No (OSS only) | Apache-2 |
| **SAF** | **System (12 axes)** | **0-100 unified** | **Yes (E-NNN catalog)** | **Yes (AI-native)** | **Yes** | **MIT** |

SAF is the only open-source framework that crosses code, delivery, product, legal, and AI-readiness in a single score with an explicit rubric, runnable cold by an AI agent in approximately 4 hours.

---

## Repo structure

Items marked `[v4 ...]` are planned and are not in the repo yet.

```
software-audit-framework/
├── README.md
├── AGENTS.md                            working rules for AI agents
├── LICENSE                              MIT
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md                   Contributor Covenant 2.1
├── SECURITY.md                          responsible disclosure
├── CHANGELOG.md                         keepachangelog format
├── docs/
│   ├── 00-meta-framework.md             scales, rubric, priority score formula
│   ├── 01-onboarding.md                 8-step checklist to run your first audit
│   ├── 02-evidence-catalog.md           evidence template (E-NNN format)
│   ├── 03-saf-360-score.md              [v4 H2] 12 axes, formula, axis-to-skill map
│   ├── 04-archetype-weights.md          [v4 H2] per-axis weights for 5 archetypes
│   ├── 05-confidence-model.md           [v4 H3] low/medium/high evidence confidence
│   └── standards/                       agentic readiness and other references
├── templates/
│   ├── code-quality.md                  ISO/IEC 25010
│   ├── complexity.md                    McCabe + Cognitive + Function Points
│   ├── security.md                      OWASP ASVS 5.0 + STRIDE + LGPD/GDPR
│   ├── performance.md                   FE + BE + DB
│   ├── scalability-reliability.md       SLO + chaos + three pillars
│   ├── mobile.md                        4 paradigms + OWASP MASVS
│   ├── spec-alignment.md                [v4 H2]
│   ├── operational-readiness.md         [v4 H2]
│   ├── delivery-devex.md                [v4 H2]
│   ├── oss-readiness.md                 [v4 H3]
│   ├── ai-readiness.md                  [v4 H3]
│   ├── executive-summary.md
│   ├── heatmap.md
│   ├── findings-matrix.csv
│   └── action-plan.md
├── bootstrap/
│   ├── init-saf.sh                      creates docs/auditorias/ scaffold in target repo
│   └── github-action-saf.yml            [v4 H3] continuous auditing on PRs
├── skills/
│   ├── saf/                             master orchestrator (renamed from sw-quality-assessment in v4)
│   ├── saf-lite/                        [v4 H3]
│   └── audit-*/                         one directory per audit skill
└── examples/
    ├── ai-builder-os-2026-04/           case study
    ├── atlas-nexus-2026-04/             case study
    ├── oss-library-mid-2026-06/         [v4 H2]
    └── indie-product-2026-09/           [v4 H3]
```

---

## Quickstart

```bash
git clone https://github.com/aadedavid/software-audit-framework.git
cd software-audit-framework
bash bootstrap/init-saf.sh /path/to/your/project
```

This creates a `docs/auditorias/` directory in your target repo with all templates, the meta-framework, and the evidence catalog scaffold.

### Run via Claude Code

If you use [Claude Code](https://claude.ai/code), copy the `skills/` directory to `~/.claude/skills/` and run the master orchestrator:

```
/sw-quality-assessment      # current master (v3.1): runs all 7 audits and consolidates
```

After v4 ships, the master orchestrator will be renamed to `/saf` and will emit the full 12-axis SAF 360 Score with archetype-aware weights.

Individual audits can be run standalone:

```
/audit-quality              # ISO/IEC 25010
/audit-complexity           # McCabe + Cognitive + Function Points
/audit-security             # OWASP ASVS 5.0 + STRIDE
/audit-performance          # FE + BE + DB
/audit-scalability          # SLO + chaos + three pillars
/audit-mobile               # web/PWA/native/hybrid
/audit-completeness         # maturity score 0-100%
```

### Manual workflow

1. Run `bash bootstrap/init-saf.sh /path/to/your/project` from this clone
2. Read `docs/auditorias/00-meta-framework.md` (scales, rubric, priority score formula)
3. Follow `docs/auditorias/01-onboarding.md` (8-step checklist)
4. Fill each template with numbered evidence references
5. Consolidate results in `docs/auditorias/resultados/YYYY-MM-DD/`

---

## Archetype profiles

SAF supports six archetype profiles that adjust axis weights to reflect what actually matters for your stage and market. The same rubric, the same evidence catalog format, and the same 0-5 axis scales apply across all profiles - only the weights shift to match your audience and risk profile.

| Archetype | Who uses it | Weights elevated | Weights reduced |
|---|---|---|---|
| `b2b-saas` | CTO at Series A+ | Security 14%, Reliability 12%, Legal 7% | Functional completeness 10%, Performance 6% |
| `b2c-saas` | Head of engineering at consumer app | Performance 12%, Functional completeness 14%, Reliability 10% | Legal 4%, DevEx 4% |
| `indie-product` | Solo founder, pre-revenue | Functional completeness 14%, Security 12%, Spec alignment 12% | Legal 3%, DevEx 3%, Operations 6% |
| `oss-library` | Open source maintainer | OSS readiness 12%, Code quality 14%, Spec alignment 12% | Commercial readiness 2%, Operations 6% |
| `mobile-first` | Native iOS/Android app | Performance 12%, Security 14%, Spec alignment 10% | OSS readiness 4%, DevEx 4% |
| `ai-product` | LLM or agent product | Security 14%, Spec alignment 12%, AI-readiness overlay strong | Performance 6%, Mobile 0% |

Detailed weight tables with per-axis breakdowns for all profiles ship in v4 H2 in `docs/04-archetype-weights.md`. Until then, use the default weights from the 12-axis table above and note any manual overrides in your evidence catalog.

The message that works for every archetype: "How production-ready is your system, measured by the same evidence, weighted by what matters for your stage?"

---

## SAF Lite (v4 H3)

For solo founders, indie builders, and product teams who want a 5-minute checkup before launch, not a 4-hour audit.

> SAF Lite does not certify your software. It prevents obvious launch disasters.

SAF Lite uses 6 plain-language questions that map to the same canonical 12-axis taxonomy as Full. A Lite run can be promoted to Full without re-collecting evidence.

| Lite question | Maps to (Full axes) |
|---|---|
| Does it deliver what it promises? | Functional Completeness + Specification Alignment |
| Do you notice when it breaks? | Reliability and Operations |
| Can you recover your data? | Reliability (backup/restore subset) |
| Are you exposing your users? | Security and Privacy |
| Will it survive 10x growth? | Scalability and Architecture |
| Can you change it without breaking everything? | Testing and Code Quality |

Output: score 0-100 plus tier (Prototype / Risky Beta / Launch Candidate / Solid Small Product / Strong Foundation), and the top 5 things to fix before launch.

Sample output:
```
SAF Lite Score: 46/100, Risky Beta
Top 5 fixes before launch:
1. No error monitoring set up
2. Database backup never tested in restore
3. Public route /api/users exposes PII
4. No rate limit on /login endpoint
5. No rollback process documented
```

---

## Roadmap

### H1 - Public release (April-May 2026)

Publishing what already exists: the 7 audit skills, master orchestrator, 11 templates, meta-framework docs (`00-meta-framework.md`, `01-onboarding.md`, `02-evidence-catalog.md`), and the first anonymized case study translated to English. `CODE_OF_CONDUCT.md` (Contributor Covenant 2.1) and `SECURITY.md` (responsible disclosure) added. `init-saf.sh` validated against a bare repo, a Next.js repo, and a Python repo. Tag v3.1.

The 12-axis score, new skills, and archetype weight tables are explicitly out of scope for H1. The goal is a clean, indexable, English-language repo that works out of the box today, so early adopters can run real audits before the v4 refactors land.

### H2 - v4 "compelling" release (May-July 2026)

The full 12-axis SAF 360 Score implemented and documented in `docs/03-saf-360-score.md`, including the formula, axis-to-skill mapping, and tier definitions. Three new skills shipped: `/audit-spec-alignment` (spec-vs-implementation gap; the highest-priority gap no competitor covers), `/audit-operational-readiness` (runbooks, on-call, SLO validation, incident history), and `/audit-delivery-devex` (DORA 5 metrics including the 2025 rework rate addition, plus SPACE framework).

The `/audit-completeness` skill is refactored into a pure meta-aggregator: it consumes JSON outputs from all other skills, computes the SAF 360 Score, and renders the executive summary, heatmap, and tier label. Its 12 unique dimensions are redistributed to the new skills where they fit. Archetype weight tables for five profiles published in `docs/04-archetype-weights.md`. A second public example added: an audit of a mid-sized OSS library. Master orchestrator renamed from `/sw-quality-assessment` to `/saf`. The CLI ships in v4: `npx saf audit --profile <archetype>` outputs `saf-report.md`, `saf-score.json`, and `saf-findings.csv`. Target: 100 GitHub stars within 30 days of launch.

### H3 - Ecosystem, Lite, and AI-readiness (July-October 2026)

Two remaining skills: `/audit-oss-readiness` (v4.1) covering OpenSSF Scorecard, SBOM in CycloneDX/SPDX format, license compliance via ScanCode/FOSSA, and REUSE compliance; `/audit-ai-readiness` promoted from cross-cutting overlay to standalone skill (v4.2) if v4 launch generates demand - covering prompt injection detection, model cards, AI SBOM, and repo health for AI-assisted workflows.

A `/saf-lite` mode ships: 6 plain-language questions, one 0-100 score, same evidence structure as Full. A Lite run can be promoted to Full without re-collecting evidence - they share the same catalog schema. Four reference adapters ship in `adapters/`: Semgrep, OpenSSF Scorecard, Lighthouse, and npm audit / osv-scanner. These demonstrate the evidence schema contract and give external contributors a working template for adding new signal sources. A GitHub Action template in `bootstrap/github-action-saf.yml` for continuous auditing on PRs. A confidence model for evidence (low/medium/high) in `docs/05-confidence-model.md` to prevent low-confidence grep hits from inflating scores.

---

## Design principles

**Evidence-based.** Every finding must trace to a numbered evidence entry in the catalog (`E-001`, `E-002`, ...). No score can be justified by gut feel or uncited reasoning. The catalog format requires at minimum: file:line reference or command output or screenshot URL.

**Rerunnable.** Finding IDs are stable across runs. Results are appended to `metrics.jsonl` so subsequent audits produce a literal diff - "axis 5 Security went from 3.0 to 4.5 between March and June." Drift is visible.

**Scores are independent.** The 12 axes score separately before combining. A perfect security score should not mask a failing reliability axis. The heatmap makes every axis visible alongside the unified score.

**Weights are declared, not hidden.** All axis weights are explicit, documented, and adjustable per archetype profile. There is no black box. A user who disagrees with a weight can fork the weight table and document the rationale.

**Priority score orders the backlog.** Every finding computes `priority_score = impact × probability × (5 - effort)`. The action plan sorts by this score, so the first item on the list is always the highest-ROI fix, not the most recent finding.

**Tier is a diagnosis, not a medal.** The tier label (Prototype, Beta, Initial Production, Mature Production, Elite) is a starting point for the next investment decision, not a certificate. A system can stay in Beta and be perfectly healthy for its stage.

---

## Standards SAF builds on

- **ISO/IEC 25010:2023** - System and software quality model; defines the 8 quality characteristics that anchor `/audit-quality`
- **OWASP ASVS 5.0** - Application Security Verification Standard; the primary rubric for `/audit-security`
- **DORA** - Delivery metrics (lead time, deployment frequency, change failure rate, recovery time, and the 2025-added rework rate); feeds `/audit-delivery-devex` and contributes to Reliability axis
- **Google SRE** - SLO, SLI, error budget, and postmortem culture; anchors the Reliability & Operations axis
- **OpenSSF Scorecard** - OSS health checks (branch protection, dependency updates, signed releases, etc.); primary input for `/audit-oss-readiness`
- **IFPUG Function Points / COSMIC (ISO/IEC 19761)** - Functional size measurement; used in `/audit-complexity` for absolute size benchmarking
- **CISQ / ISO 5055** - Automated source code quality (reliability, security, performance efficiency, maintainability at code level); referenced in code quality scoring
- **STRIDE** - Threat modeling methodology (Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege); structures the threat model section of `/audit-security`
- **WCAG 2.2 AA** - Web Content Accessibility Guidelines; covered in `/audit-quality` and for mobile-first archetypes in `/audit-mobile`
- **McCabe (1976) + Sonar Cognitive Complexity** - Cyclomatic and cognitive complexity metrics; core of `/audit-complexity`
- **12-factor app** - Cloud-native readiness checklist; referenced in scalability and operational readiness
- **OWASP MASVS 2.0** - Mobile Application Security Verification Standard; anchors `/audit-mobile`

---

## Contributing

SAF is designed to improve through community audits. If you run a SAF audit and find a rubric that doesn't map to your stack, or a weight that doesn't match your archetype's real risk profile, that is exactly the feedback that makes the framework better.

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines and the code of conduct pointer.

Pull requests are especially welcome for:

- Translations of templates (currently English only; Spanish and Portuguese are priorities)
- Stack-specific evidence collection scripts (Rails, Django, .NET, Go, Rust)
- Additional archetype profiles with validated weight rationales
- Comparisons with other assessment frameworks (CMMI, COBIT, AWS Well-Architected)

All contributors are expected to follow the [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) (Contributor Covenant 2.1).

---

## Security

To report a vulnerability in the SAF framework itself (e.g., a script in `bootstrap/` that could be exploited), see [SECURITY.md](SECURITY.md) for the responsible disclosure process.

---

## License

[MIT](LICENSE). Use freely, commercially or otherwise. Attribution appreciated but not required.
