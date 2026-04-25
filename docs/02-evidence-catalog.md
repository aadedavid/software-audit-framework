# 02 - Evidence catalog

Log of evidence collected during audits. Each entry is numbered `E-NNN`. Findings in `findings-matrix.csv` reference these IDs.

## Format

```
E-NNN
Type: code | config | metric | log | interview | benchmark
Source: <file:line or URL or command>
Collected on: YYYY-MM-DD
Collector: name / agent
Description: 1-2 lines
Snapshot (optional): code block, screenshot, short output
```

## Sample entries (illustrative)

### E-001 (security)
- **Type:** code
- **Source:** `src/api/login/route.ts:42`
- **Description:** No rate limiting on the public login endpoint. An attacker can attempt unlimited credential combinations with no throttle or lockout.

### E-002 (quality)
- **Type:** metric
- **Source:** `src/lib/logger.ts` (absent)
- **Description:** No structured logging library present. All diagnostic output uses `console.log` scattered across 40+ files, with no log levels, correlation IDs, or machine-parseable format.

### E-003 (complexity)
- **Type:** metric
- **Source:** `src/components/Dashboard.tsx (1500+ LOC)`
- **Description:** Single component handles data fetching, routing logic, state management, and rendering for five distinct views. Cyclomatic complexity estimated at 60+. Classic god component - target for decomposition.

> Real project examples will ship in 'examples/' as separate, properly anonymized case studies in v4 H1-H2.
