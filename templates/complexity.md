# Complexity audit — {{ PROJECT }}

- **Date:** YYYY-MM-DD
- **Auditor:** name / agent
- **Standards:** Fred Brooks (No Silver Bullet, 1986), McCabe (1976), Halstead, Sonar Cognitive Complexity, IFPUG Function Points, COSMIC (ISO/IEC 19761), Karner UCP

## 0. The 3 lenses of complexity

Complexity **is not one thing**. It must be assessed through 3 separate lenses (Fred Brooks, "No Silver Bullet"):

### Lens 1 - Essential complexity (of the problem)

What the system MUST do because of the domain. Cannot be eliminated without removing a feature.

Signals:
- Number of unique business rules
- Number of mandatory external integrations
- Number of distinct user profiles
- Number of legal jurisdictions (LGPD (Brazil's General Data Protection Law), GDPR, PCI, HIPAA)
- Supported languages / currencies / time zones
- Intrinsic mathematical complexity (ML, cryptography, physics, simulation)

### Lens 2 - Accidental complexity (of the solution)

Complexity the solution *added* unnecessarily. **Target for refactoring.**

Signals:
- Code with cyclomatic complexity > 20 without justification
- God components (1000+ LOC in one file)
- Premature abstractions (useless repository, empty layer)
- Duplicate libraries (3 ways to fetch)
- Exploded configuration (multiple env files)
- Microservices without justification

### Lens 3 - Absolute complexity (size)

**Comparable across systems** via Function Points / COSMIC / UCP.

| Tier | Approximate FP | Examples |
|---|---|---|
| Trivial | < 50 | Calculator, TODO app, landing page |
| Small | 50-200 | Simple blog, portfolio, initial MVP |
| Medium | 200-1,000 | Vertical niche SaaS, small e-commerce |
| Medium-large | 1,000-3,000 | Professional SaaS, mid-size e-commerce |
| Large | 3,000-10,000 | WordPress core, Notion, Airtable |
| Very large | 10,000-50,000 | Shopify, Stripe, GitHub |
| Enterprise | 50,000-200,000 | Excel 365, SAP ERP, Salesforce |
| Mega enterprise | 200,000-1M | Adobe Creative Cloud, Oracle suite |
| OS-scale | > 1M | Windows, macOS, Linux kernel, Android |

**Application examples:**
- iPhone Calculator: ~20 FP - Trivial - expected accidental complexity: minimal
- **Example SaaS (~420 FP)** - Medium-large - expected: moderate
- WordPress core: ~2,000 FP - Large - expected: moderate-high
- Excel 365: ~50,000 FP - Enterprise - expected: high (and inherently difficult)
- Windows 11: ~10,000,000 FP - OS-scale - high, by design

## Executive summary

| Lens | Classification | Primary evidence |
|---|---|---|
| Essential | low / medium / high / extreme | |
| Accidental | low / medium / high | |
| Absolute (size) | trivial / small / ... / OS-scale | ~_NNN_ FP |

## Measurable dimensions

### A. Code complexity (intra-project, relative)

| Metric | Value | Threshold | Status |
|---|---|---|---|
| Cyclomatic p95 | | < 20 | |
| Cyclomatic max | | < 50 | |
| Cognitive complexity p95 | | < 15 | |
| LOC per file p95 | | < 400 | |
| Hooks per component max | | < 7 | |
| Nesting depth max | | < 4 | |

Top 10 files by LOC:

| # | File | LOC | Cyclomatic | Status |
|---|---|---|---|---|

### B. Functional complexity (essential + absolute lens)

| Dimension | Count | Classification |
|---|---|---|
| Main user flows | | |
| Profiles / permissions (role x plan x flags) | | |
| Unique business rules | | |
| Main data entities (ILFs) | | |
| External integrations (EIFs) | | |
| Process variations / exceptions | | |
| Legal jurisdictions (LGPD, GDPR, PCI, ...) | | |
| Supported languages / currencies | | |

### C. Architectural complexity

| Aspect | State | Rationale |
|---|---|---|
| Topology (monolith / modular / services / sidecars) | | |
| Clear layers (UI - app - domain - infra) | Yes / Partial / No | |
| State management + cache | | |
| Data flow (Bronze/Silver/Gold? orchestrator?) | | |
| Jobs / crons / events | | |
| Multi-tenant | | |

### D. Functional size (IFPUG Function Points, simplified)

| Type | Average weight | Qty | UFP |
|---|---|---|---|
| EI (External Input) - forms, submits, updates | 4 | | |
| EO (External Output) - reports with logic | 5 | | |
| EQ (External Query) - simple reads | 4 | | |
| ILF (Internal Logical File) - tables/entities | 10 | | |
| EIF (External Interface File) - integrations | 7 | | |
| **Total UFP** | | | **_NNN_** |

**Absolute tier:** _trivial / small / medium / medium-large / large / ..._

### E. Temporal complexity (cadence)

| Metric | Value | Signal |
|---|---|---|
| Commits / week (4-wk average) | | |
| Commits / month (3-mo average) | | |
| Breaking changes last 90d | | |
| Migrations last 90d | | |
| Major refactors last 12m | | |

## Concrete hotspots (top 10)

| # | File | LOC | Cyclomatic | Cognitive | Problem | Fix |
|---|---|---|---|---|---|---|

## Reference comparison

**For context,** how this system compares (absolute lens):

| System | FP | Tier | Expected accidental complexity |
|---|---|---|---|
| iPhone Calculator | 20 | Trivial | Minimal |
| _CURRENT PROJECT_ | _NNN_ | _tier_ | _observed_ |
| WordPress core | 2,000 | Large | Moderate |
| Notion | 10,000 | Very large | High (expected) |

This table **is not a quality ranking**. It exists to assess whether the complexity level is proportional to the problem.

## 10 required questions

1. Essential complexity: low / medium / high / extreme? Why?
2. Accidental complexity: low / medium / high? Top 3 examples?
3. Absolute size (FP): which tier?
4. Is accidental complexity **proportional** to essential?
5. Top 3 concrete code hotspots (file:line)?
6. Does the system support 10x features without structural refactoring?
7. Adding 1 new business rule: does complexity double or add linearly?
8. Are there premature abstractions to remove?
9. Is there structural duplication (3 ways to do the same thing)?
10. Bus factor of complexity: who navigates 80% of the code?

## Simplification plan

### Tier 1 (quick wins, < 1 week)
- Remove duplication X, Y, Z
- Inline useless abstractions (repository with no logic, trivial wrapper)
- Split top 3 god components

### Tier 2 (1-4 weeks)
- Extract cohesive modules (DDD boundary where applicable)
- Consolidate duplicate libraries
- Extract custom hooks replacing N inline hooks

### Tier 3 (> 1 month)
- Re-architect layer X
- Migrate from N services to modular monolith (or vice versa, as evidence dictates)
- Data pipeline: consolidate views v2-v6 into canonical version

## Principles

- **Essential complexity is a given, not a defect.** Windows IS complex because an OS is complex.
- **Accidental complexity is the target.** Measure, report, address.
- **Size (FP) is comparable; quality is not.** Do not confuse a large system with a bad system.
- **Relativization is legitimate within a project.** "This module is the most complex in the project" is useful even without an absolute benchmark.
- **Evidence over opinion.** Hotspot = file:line + LOC + measured cyclomatic complexity.
