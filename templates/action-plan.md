# Action plan — {{ PROJECT }} — YYYY-MM-DD

Derived from `findings-matrix.csv` sorted by `priority_score` desc.

## Prioritization criteria

```
priority_score = impact × probability × (5 - effort)
```

| Range | Label | SLA |
|---|---|---|
| 80-125 | P0 urgent | < 1 week |
| 40-79 | P1 | 1-4 weeks |
| 15-39 | P2 | 1-3 months |
| 1-14 | P3 | backlog |

## Short horizon (0-30 days) - P0 + urgent P1

| # | Action | Owner | Deadline | Priority | Depends on | Status |
|---|---|---|---|---|---|---|

## Medium horizon (1-3 months) - P1 + important P2

| # | Action | Owner | Deadline | Priority | Depends on | Status |
|---|---|---|---|---|---|---|

## Long horizon (3-12 months) - P2 + P3

| # | Action | Owner | Deadline | Priority | Depends on | Status |
|---|---|---|---|---|---|---|

## Milestones by quarter

### Current Q
-

### Q+1
-

### Q+2
-

## Typical owners

| Owner | Responsibility |
|---|---|
| Eng tech lead | CI, tests, god component refactoring |
| Architect | ADRs, data pipeline, repository layers |
| Security officer | Pentest, LGPD (Brazil's General Data Protection Law) compliance, threat modeling |
| DPO | Consent, DSAR, retention |
| SRE / DevOps | Observability, rate limiting, SLO/SLI |
| UX / PM | Accessibility, flows, UX research |
