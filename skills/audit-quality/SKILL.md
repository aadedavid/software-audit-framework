---
description: Specialized SOFTWARE QUALITY audit following ISO/IEC 25010 (8 characteristics) + WCAG 2.2 AA + Core Web Vitals + DORA + SPACE. Produces 0-5 scoring per characteristic, top 15 prioritized findings, and a 3-horizon action plan. Part of the SAF framework.
user_invocable: true
---

# /audit-quality - Quality audit (ISO 25010)

Produces a specialized quality audit following the SAF framework.

## When to use

- User wants to "audit quality", "ISO 25010", "quality health check"
- Part of a `/sw-quality-assessment` (invoked by the orchestrator)
- Pre-engagement of an external team (quality due diligence)
- Post-review after a rapid growth phase

## Prerequisites

- Read `docs/auditorias/00-meta-framework.md` (scales + rubric)
- Template: `docs/auditorias/templates/code-quality.md`
- Access to code, CI/CD workflows, prod metrics if available

## Flow

1. **Collect evidence** (30 min):
   - Total LOC + top files by size
   - Test coverage (`find . -name "*.test.*" | wc -l` + ratio)
   - CI workflows (`.github/workflows/`)
   - Console.log count (`grep -r "console\." src/`)
   - `any/@ts-ignore/eslint-disable` count
   - DORA (deploy frequency, lead time, MTTR, CFR)
   - Core Web Vitals if available (Lighthouse, CrUX)
   - A11y (axe-core / pa11y output)
   - Record in `02-evidence-catalog.md`

2. **ISO 25010 scoring** - 8 characteristics, score 0-5 each:
   - Functional Suitability (completeness + correctness + appropriateness)
   - Performance Efficiency (time behavior + resource + capacity)
   - Compatibility (coexistence + interoperability)
   - Usability (recognizability + learnability + operability + **WCAG 2.2 AA** + aesthetics + user error protection)
   - Reliability (maturity + availability + fault tolerance + recoverability)
   - Security (summary - details in `/audit-security`)
   - Maintainability (modularity + reusability + analyzability + modifiability + testability)
   - Portability (adaptability + installability + replaceability)

3. **DORA table** (Elite / High / Medium / Low tier):
   - Deploy frequency
   - Lead time for changes
   - MTTR
   - Change failure rate

4. **Top 15 findings** in format:
   `| # | Category | Description | Evidence (file:line) | Impact | Effort | Priority |`

5. **Answer 5 mandatory questions** (in template):
   - Overall quality: low / insufficient / adequate / good / excellent?
   - Main bottleneck?
   - Ready to evolve without explosive cost?
   - Sustainable foundation?
   - Where to invest in the next 4 weeks?

6. **3-horizon action plan** (short < 1 week / medium 1-4 weeks / long > 1 month).

7. **Save** to `docs/auditorias/resultados/YYYY-MM-DD/qualidade/auditoria-qualidade.md`.

8. **Append findings** to `resultados/YYYY-MM-DD/consolidado/matriz-achados.csv` with `audit_type=quality`.

## Output

- Full file at `resultados/.../qualidade/auditoria-qualidade.md`
- In chat: executive summary (5 lines) + 8-characteristic scoring table + top 5 findings + link to full report

## Principles

- **Evidence-based.** Zero guesswork. Each finding references `E-NNN` with file:line.
- **Strict 0-5 rubric** per meta-framework.
- **Score is not an arithmetic average across different dimensions.** Each one stands on its own.

## References

- ISO/IEC 25010:2023 - System and software quality models
- Google Core Web Vitals (CrUX 2024-2025)
- WCAG 2.2 AA
- DORA State of DevOps Report 2024
- Atlassian SPACE Framework
