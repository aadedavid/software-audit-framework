# Consolidated heatmap — {{ PROJECT }} — YYYY-MM-DD

## Overview (ASCII)

```
                        Low   Medium  High  Very high
Quality (ISO 25010)      ·       ·      █         ·
Complexity (code)        ·       ·      ·         █
Complexity (arch)        ·       ·      █         ·
Security                 ·       █      ·         ·
Performance UX           ·       █      ·         ·
Accessibility            █       ·      ·         ·
Observability            █       ·      ·         ·
Automated tests          █       ·      ·         ·
```

`█` = primary concentration · `·` = secondary

## Heatmap by module / domain

| Module / domain | Quality | Complexity | Security risk | Notes |
|---|---|---|---|---|
| auth (`src/lib/auth/`) | good | medium | moderate | |
| access (`src/lib/access/`) | good | medium | moderate | |
| admin (`src/app/admin/`) | adequate | low | low | |
| analytics pages | low | high | low | example: dashboard, reports |
| ingestion/ML | adequate | high | low | Python sidecar |
| UI components | adequate | medium | low | |
| migrations | good | very high | N/A | 100+ migrations |

## Impact x effort prioritization

```
High impact                      |
                                 |
  [P0 urgent]        [desirable  |
   e.g. missing CI    backlog]   |
                                 |
  [P1 important]     [P2 and P3  |
   e.g. refactor      low ROI]   |
   oversized pages               |
                                 |
                                 |
Low impact───────────────────────┘
            Low effort  ▶  High effort
```

## Mermaid (if renderer supports it)

```mermaid
quadrantChart
    title Findings by Impact x Effort
    x-axis Low effort --> High effort
    y-axis Low impact --> High impact
    quadrant-1 Questionable ROI
    quadrant-2 P0 urgent
    quadrant-3 Backlog
    quadrant-4 Quick wins
    Missing CI: [0.15, 0.85]
    God components: [0.7, 0.8]
    Zero tests: [0.5, 0.75]
    Missing Sentry: [0.1, 0.75]
    Rate limit: [0.1, 0.6]
    Legacy ADMIN_TOKEN: [0.05, 0.4]
```
