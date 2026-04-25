# Code quality audit — {{ PROJECT }}

- **Date:** YYYY-MM-DD
- **Auditor:** name / agent
- **Standards:** ISO/IEC 25010, WCAG 2.2 AA, Core Web Vitals, DORA
- **Scope:** description of what was audited

## Executive summary

**Overall score: _X_/5 — _label_.** _2 lines summarizing._

**3 strengths:**
1.
2.
3.

**3 weaknesses:**
1.
2.
3.

## ISO 25010 scoring

| # | Characteristic | Score (0-5) | Rationale (1 line) |
|---|---|---|---|
| 1 | Functional Suitability | | |
| 2 | Performance Efficiency | | |
| 3 | Compatibility | | |
| 4 | Usability | | |
| 5 | Reliability | | |
| 6 | Security (summary; details in security audit) | | |
| 7 | Maintainability | | |
| 8 | Portability | | |

**Average:** _X.XX_ / 5.

## Top N findings

| # | Category | Description | Evidence | Impact | Effort | Priority |
|---|---|---|---|---|---|---|
| Q1 | | | E-NNN | high/medium/low | h/d/wk | P0/P1/P2 |

## Detailed dimension (expand each characteristic)

### 1. Functional Suitability
- Completeness:
- Correctness:
- Appropriateness:
- Findings:

### 2. Performance Efficiency
- Time behavior (LCP, INP, TTFB):
- Resource utilization:
- Capacity:

### 3. Compatibility
- Coexistence:
- Interoperability:

### 4. Usability
- Appropriateness recognizability:
- Learnability:
- Operability:
- User error protection:
- **Accessibility (WCAG 2.2 AA):**
- Aesthetics:

### 5. Reliability
- Maturity:
- Availability:
- Fault tolerance:
- Recoverability:
- **SLO/SLI defined?**

### 6. Security (summary)
_Details in security.md._

### 7. Maintainability
- Modularity:
- Reusability:
- Analyzability:
- Modifiability:
- Testability:
- **Test coverage:**
- **Duplication:**

### 8. Portability
- Adaptability:
- Installability:
- Replaceability:
- **Config externalized?**
- **Reproducible deploy?**

## DevOps maturity (DORA)

| Metric | Current value | Elite benchmark | Tier |
|---|---|---|---|
| Deploy frequency | | multiple times/day | |
| Lead time for changes | | <1h | |
| MTTR | | <1h | |
| Change failure rate | | <5% | |

## Required answers

1. **Current overall quality:** _low / insufficient / adequate / good / excellent._ Justify.
2. **Primary quality bottleneck today:**
3. **Is the system ready to evolve without explosive cost?**
4. **Is the codebase sustainable?**
5. **Where to invest in the next 4 weeks?**

## Action plan

### Short term (< 1 week) — P0
-

### Medium term (1-4 weeks) — P1
-

### Long term (> 1 month) — P2
-
