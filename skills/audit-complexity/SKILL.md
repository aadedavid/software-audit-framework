---
description: Specialized SOFTWARE COMPLEXITY audit. Measures cyclomatic complexity (McCabe), cognitive complexity (Sonar), functional size (Function Points IFPUG), architectural complexity, and temporal complexity. Produces top 10 concrete hotspots and a 3-horizon simplification plan. Part of the SAF framework.
user_invocable: true
---

# /audit-complexity - Complexity audit

Produces a specialized complexity audit following the SAF framework.

## When to use

- User wants to "measure complexity", "identify critical code", "what to refactor first"
- Part of `/sw-quality-assessment`
- Before large-scale onboarding of new developers (calibrate difficulty)
- When delivery velocity has dropped without apparent reason

## Prerequisites

- Template: `docs/auditorias/templates/complexidade.md`
- Source code accessible for inspection
- Meta-framework: `docs/auditorias/00-meta-framework.md`

## Dimensions to evaluate

### A. Code complexity
- Top 10 files by LOC (`find + wc -l | sort -rn`)
- Cyclomatic (lizard / radon) - threshold 10 OK / 20 attention / 50+ refactor
- Cognitive Complexity (eslint-plugin-sonarjs) - threshold 15/function
- `any / @ts-ignore / eslint-disable` count + hotspots
- Hooks count in large components (indicator of state sprawl)

### B. Functional complexity
- Main flows (list them)
- Profiles / permissions (count + matrix)
- Dense business rules (canAccess chains, scoring, etc.)
- Main entities
- External integrations + criticality

### C. Architectural complexity
- Topology (monolith / sidecars / services)
- Layers (pages -> lib -> DB well separated?)
- State / cache management (multiple sources? conflicts?)
- Data flow (Bronze/Silver/Gold? orchestrator?)
- Jobs / crons / events

### D. Functional size (simplified Function Points)
| Type | Avg weight | What counts |
|---|---|---|
| EI (External Input) | 4 | Forms, submits, updates |
| EO (External Output) | 5 | Reports with logic |
| EQ (External inQuery) | 4 | Simple reads |
| ILF (Internal Logical File) | 10 | Tables/entities |
| EIF (External Interface File) | 7 | External integrations |

Total UFP -> classification S / M / L.

### E. Temporal complexity
- Commits / week / month (cadence indicator)
- Recent migrations
- Breaking changes

## Flow

1. Collect evidence per dimension.
2. Fill in summary table (low/moderate/high/very high per dimension).
3. Answer 5 mandatory questions:
   - Technically simple/medium/complex?
   - Functionally simple/medium/complex?
   - Top 3 hotspots?
   - Supports 10x traffic without major refactor?
   - Adding flow X doubles complexity?
4. 3-horizon simplification plan.
5. Save to `resultados/YYYY-MM-DD/complexidade/auditoria-complexidade.md`.
6. Append findings to `matriz-achados.csv` with `audit_type=complexity`.

## Recommended tools

- `lizard` (multi-lang cyclomatic)
- `radon` (Python)
- `eslint-plugin-sonarjs` (JS/TS cognitive)
- `cloc` (LOC counting)

## Principles

- Concrete hotspot with file:line + LOC + hooks count.
- FP is an estimate, not exact. Keep it conservative.
- Complexity != bad. High complexity + low maintainability = danger.
