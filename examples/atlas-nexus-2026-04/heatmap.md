# Findings heatmap — Atlas Nexus (April 2026)

Each cell shows the count of findings at that severity level for the given axis. A blank cell means zero findings at that severity.

| Axis | Critical | High | Medium | Low | Total |
|---|---|---|---|---|---|
| Code quality | — | 2 | 1 | — | 3 |
| Complexity | — | — | 2 | 1 | 3 |
| Security | 1 | 3 | 2 | — | 6 |
| Performance | — | 1 | 2 | 1 | 4 |
| Scalability / reliability / observability | — | 3 | 2 | — | 5 |
| Mobile | N/A | N/A | N/A | N/A | N/A |
| Completeness / maturity | — | — | 2 | 2 | 4 |
| **Totals** | **1** | **9** | **11** | **4** | **25** |

---

## Risk classification (per SAF meta-framework)

| Before fixes | Classification |
|---|---|
| Operational risk | High |
| Security maturity | Low-adequate |

The single Critical finding (absent authentication on all endpoints) elevates the operational risk to High regardless of the count of High findings. Once authentication is in place, the risk profile drops to Moderate.

---

## Severity distribution

```
Critical  ██ 1  (4%)
High      █████████████████████ 9  (36%)
Medium    ███████████████████████████ 11  (44%)
Low       ████████ 4  (16%)
```

The concentration in High and Medium findings is typical of a functional-but-not-hardened personal tool that has never been through an external audit. There are no systemic quality collapses (no "everything is broken" signals), but the High cluster is large enough to require a deliberate remediation plan before any user growth.
