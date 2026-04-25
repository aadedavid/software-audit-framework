# 00 - Audit meta-framework (SAF)

Framework common to all audits in the suite. Read **once** by the auditor before running any specialized audit.

## 1. Principles

1. **Evidence-based.** Every finding references a numbered evidence entry (E-NNN) with a file:line or executed command. No guesswork.
2. **Separation of scales.** Size, complexity, quality, and risk are 4 independent axes. Never collapse them into a single score.
3. **Actionable.** Every finding ends with a concrete fix (not "improve architecture" - "extract hook useFilters from src/components/Dashboard.tsx:100-180").
4. **Rerunnable.** The same audit run 6 months later produces a structured diff in `metrics.jsonl`. Finding IDs are stable.
5. **Mathematical prioritization.** `priority_score = impact × probability × (5 - effort)`. Eliminates politics.

## 2. Six specialized audits, four consolidated deliverables

| Audit | Focus | Typical stakeholder |
|---|---|---|
| **Quality** (`quality/`) | ISO 25010 + UX + engineering (DORA/SPACE) | Eng manager, tech lead |
| **Complexity** (`complexity/`) | McCabe + Cognitive + Function Points + architectural | Architect, staff eng |
| **Security** (`security/`) | STRIDE + OWASP ASVS + LGPD (Brazil's data protection law) | Security officer, DPO |
| **Performance** (`performance/`) | FE (Core Web Vitals) + BE (latency budget, concurrency) + DB (query plans, index strategy) | Perf eng, SRE |
| **Scalability + Reliability + Observability** (`scalability/`) | SLO/SLI/error budget + chaos + three pillars + DORA | SRE, staff eng |
| **Mobile** (`mobile/`) | Web responsive + PWA + native + hybrid + OWASP MASVS | Mobile eng, PM |

**When to run each** (not every project needs all 6):

- Always: quality + complexity + security (base)
- Web app with real traffic: + performance
- Product past product-market fit: + scalability/reliability/observability
- Mobile project or PWA: + mobile

| Consolidated deliverable | Contents |
|---|---|
| **Executive summary** (`consolidated/executive-summary.md`) | 1-2 pages, C-level language |
| **Heatmap** (`consolidated/heatmap.md`) | Visual dimension x severity |
| **Findings matrix** (`consolidated/findings-matrix.csv`) | Single source of truth, filterable |
| **Action plan** (`consolidated/action-plan.md`) | Short/medium/long term with priority_score |

## 3. Standard scales (4 independent axes)

### Functional size

| Label | Function Points (IFPUG) | Alternative proxy |
|---|---|---|
| Small | <100 FP | <5 main entities, <3 integrations |
| Medium | 100-500 FP | 5-20 entities, 3-8 integrations |
| Large | 500-2000 FP | 20-50 entities, 8-15 integrations |
| Extra large | >2000 FP | >50 entities, >15 integrations |

### Technical complexity

| Label | Cyclomatic p95 | Cognitive p95 | Max LOC per file |
|---|---|---|---|
| Low | <10 | <10 | <400 |
| Medium | 10-20 | 10-20 | 400-800 |
| High | 20-50 | 20-50 | 800-1500 |
| Very high | >50 | >50 | >1500 |

### Quality (ISO 25010 average across 8 characteristics)

| Label | Average score | Description |
|---|---|---|
| Low | 0-1.5 / 5 | Many functional defects, no tests, no CI |
| Insufficient | 1.5-2.5 / 5 | Works but brittle; growing technical debt |
| Adequate | 2.5-3.5 / 5 | Functional, with documented gaps |
| Good | 3.5-4.5 / 5 | Tests, CI, observability established |
| Excellent | 4.5-5 / 5 | Best-in-class across all characteristics |

### Operational risk

| Label | Criterion |
|---|---|
| Low | Zero CRITICAL findings, <3 HIGH, no incident in the last 30d |
| Moderate | Zero CRITICAL, 3-10 HIGH, minor incident <30d |
| High | 1-2 open CRITICAL OR >10 HIGH OR severe incident <30d |
| Critical | >2 open CRITICAL OR >1 severe incident <30d OR compliance breach |

## 4. Scoring rubric 0-5 (applicable to any characteristic)

| Score | Description |
|---|---|
| 0 | Absent or broken. Blocks launch. |
| 1 | Present but with serious failures. Constant manual workarounds. |
| 2 | Works on the happy path. Edge-case failures not handled. |
| 3 | Adequate. Known edge cases handled. Minimal documentation. |
| 4 | Good. Tested, monitored, documented. |
| 5 | Excellent. Market benchmark. |

## 5. Evidence format

Every evidence entry contains:

```
Evidence ID: E-NNN
Type: code | config | metric | log | interview | benchmark
Source: <file:line> | <url> | <command>
Collected on: YYYY-MM-DD
Description: <1-2 lines>
```

Logged in `02-evidence-catalog.md`.

## 6. Finding format

Every row in `findings-matrix.csv`:

| Field | Description |
|---|---|
| `id` | F-NNN (stable across runs) |
| `audit_type` | quality / complexity / security |
| `dimension` | category within the audit (e.g., ISO 25010.Maintainability) |
| `title` | 1 short sentence |
| `evidence_ids` | E-001;E-002 (multiple allowed) |
| `severity` | critical / high / medium / low |
| `impact` | 1-5 (how much it hurts if left unfixed) |
| `effort` | 1-5 (cost to fix; 1=easy, 5=large) |
| `probability` | 1-5 (likelihood of being exploited or causing a bug) |
| `priority_score` | `impact × probability × (5 - effort)` - calculated |
| `fix_summary` | 1 sentence on how to resolve it |
| `owner` | empty until triage |
| `status` | open / in_progress / closed / wont_fix |
| `created_at` | YYYY-MM-DD |
| `closed_at` | YYYY-MM-DD (if closed) |
| `target_date` | YYYY-MM-DD (SLA) |

## 7. Impact x effort x probability matrix

Priority score ranges from 1 (very low) to 125 (critical and urgent).

| Range | Classification | Typical SLA |
|---|---|---|
| 80-125 | P0 urgent | < 1 week |
| 40-79 | P1 | 1-4 weeks |
| 15-39 | P2 | 1-3 months |
| 1-14 | P3 | backlog |

## 8. When to re-run

- **Full (3 axes):** every 6 months OR before a significant launch OR CTO onboarding/due diligence.
- **Security only:** every 3 months OR after a relevant architectural change OR post-incident.
- **Complexity only:** every 3 months if velocity is high; every 6 months when stable.
- **Quality only:** every 6 months or before growth phases.

## 9. Glossary

| Term | Meaning |
|---|---|
| ASVS | Application Security Verification Standard (OWASP) |
| CVSS | Common Vulnerability Scoring System |
| DORA | DevOps Research & Assessment - 4 DevOps performance metrics |
| FP | Function Points (IFPUG) |
| ILF / EIF | Internal / External Interface File |
| EI / EO / EQ | External Input / Output / inQuiry |
| LCP / INP / CLS | Largest Contentful Paint / Interaction to Next Paint / Cumulative Layout Shift |
| LGPD | Lei Geral de Proteção de Dados (Brazil's General Data Protection Law) |
| MTTR | Mean Time To Recovery |
| SLO / SLI | Service Level Objective / Indicator |
| SPACE | Satisfaction, Performance, Activity, Communication, Efficiency (Atlassian/GitHub) |
| STRIDE | Spoofing, Tampering, Repudiation, Info disclosure, DoS, Elevation of privilege |
| WCAG | Web Content Accessibility Guidelines |

## 10. What this audit is not

- Does not replace human testing with real users.
- Does not replace a professional penetration test (for serious compliance).
- Does not replace a continuous QA process (it is a snapshot, not a film).
- Does not make business decisions - it delivers evidence so decisions can be made.
