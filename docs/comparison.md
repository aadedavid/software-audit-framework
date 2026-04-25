# Comparison: SAF and the audit ecosystem

The software audit ecosystem is not short of tools. SonarQube scans code quality and security hotspots. CodeQL traces data flows through an entire codebase. Snyk tracks vulnerable dependencies. Lighthouse measures frontend performance. OpenSSF Scorecard measures OSS health. DORA aggregates delivery velocity. Each of these tools does something genuinely well, and none of them should be replaced.

SAF occupies a different layer. Its input is the evidence those tools produce - plus artifacts, interviews, and repository data that no single scanner touches. Its output is a single explainable readiness score across 12 axes, a prioritized risk register ordered by ROI, and a tier label that an engineering leader or acquirer can act on. The framing matters: tools generate signals. SAF generates judgment.

---

## At-a-glance matrix

| Tool | Layer | Score scope | Evidence-first | AI-runnable | Cross-domain | License | Pairs with SAF as |
|---|---|---|---|---|---|---|---|
| SonarQube / SonarCloud | Code | Quality + security hotspots | Yes (file:line) | No | No | LGPL core; analyzers SSALv1 (Nov 2024) | Code quality + maintainability signal |
| CodeQL / GitHub Advanced Security | Code | Semantic SAST | Yes (query results) | No | No | GitHub-proprietary (paid org tier) | Deep SAST evidence for Security axis |
| Semgrep / Opengrep | Code | Custom SAST rules | Yes | Partial (CLI) | No | LGPL / MIT (Opengrep fork) | Targeted rule packs for Security axis |
| Snyk | Dependencies + containers | CVE + SBOM | Yes | No | No (SCA only) | Commercial (free tier limited) | Dependency vulnerability evidence |
| Mend / Checkmarx | Dependencies + SAST | CVE + code issues | Yes | No | No | Commercial | Enterprise SCA + SAST signal |
| CAST Highlight | Code portfolio | ISO 5055 + tech debt | Partial | No | Code-only | Commercial | Portfolio health baseline |
| Lighthouse / PageSpeed | Frontend | Core Web Vitals + a11y | Yes | Yes (CLI/API) | No (FE only) | Apache-2 | Performance axis, frontend slice |
| DORA / Four Keys | Delivery | 5 delivery metrics | Aggregate only | No | No (delivery only) | Apache-2 (Four Keys impl) | DevEx and delivery axis evidence |
| OpenSSF Scorecard | OSS posture | 19 OSS health checks | Yes | Yes (CLI) | No (OSS only) | Apache-2 | Legal + OSS axis evidence |
| SLSA framework | Supply chain | Provenance levels 1-4 | Yes (attestations) | Partial | No (supply chain) | Apache-2 | Supply chain evidence for Security axis |
| ISO/IEC 25010 | Standard | Quality model (8 characteristics) | N/A - standard | N/A | Yes (model only) | ISO (paid standard) | Quality axis rubric basis |
| IFPUG / COSMIC | Standard | Function Point sizing | N/A - standard | N/A | No (size only) | Paid certifications | Complexity axis sizing reference |
| **SAF** | **System (12 axes)** | **0-100 unified score** | **Yes (E-NNN catalog)** | **Yes (AI-native)** | **Yes** | **MIT** | **Orchestration + judgment layer** |

---

## Tool-by-tool

### SonarQube / SonarCloud

SonarQube is the de-facto standard for continuous code quality analysis on pull requests. It detects code smells, duplications, complexity violations, and security hotspots across a wide range of languages using static analysis. SonarCloud extends this to a hosted SaaS model with direct GitHub and GitLab integration. The tool is exceptionally good at catching issues early in the development cycle at the line-of-code level, and its quality gate mechanism integrates cleanly into CI pipelines. What it does not cover: delivery velocity, dependency vulnerabilities in depth, system architecture, operational readiness, frontend runtime performance, or anything that requires cross-domain judgment. It answers "are there problems in this file?" not "is this system ready?". Note on licensing: as of November 2024, the core remains LGPLv3 but bundled analyzers moved to the Sonar Source-Available License v1 (SSALv1), which restricts use in competing products.

**How SAF complements:** SAF ingests SonarQube quality gate reports as E-NNN evidence items for the Code Quality and Maintainability axis, contextualizes them against the project archetype, and cross-references them with complexity and test coverage findings from other axes.

---

### CodeQL / GitHub Advanced Security

CodeQL is a semantic code analysis engine developed by GitHub that treats code as queryable data. Rather than matching patterns syntactically, it builds a code database and allows researchers and automated pipelines to write dataflow queries - for example, to trace untrusted user input from an HTTP handler all the way to a SQL sink. This makes it significantly more powerful than pattern-based SAST for finding complex vulnerability classes like injection and path traversal. It is available natively in GitHub Actions for public repos, and via GitHub Advanced Security (paid) for private enterprise repos. It does not address dependency vulnerabilities, delivery metrics, operational readiness, or any non-code dimension of readiness.

**How SAF complements:** CodeQL query results serve as high-confidence evidence for the Security and Privacy axis, particularly for data-flow vulnerabilities that surface-level scanners miss. SAF weighs these findings differently from style warnings, adjusting the axis score based on severity and confidence.

---

### Semgrep / Opengrep

Semgrep is a lightweight, fast SAST engine built around human-readable pattern rules. Its key strength is that security teams can write custom rules in minutes, targeting project-specific patterns - internal API misuse, framework-specific antipatterns, or policy violations not covered by generic rulesets. Opengrep is the community-driven fork of Semgrep created after Semgrep Inc. changed its OSS licensing terms in 2024; it preserves the original LGPL/MIT approach and is maintained by an independent foundation. Both tools shine in CI pipelines where speed matters and custom rules add value. They are not threat-modeling tools, they do not track dependencies, and their coverage depends entirely on what rules are enabled.

**How SAF complements:** Semgrep / Opengrep rule violations feed the Security axis as targeted evidence items. SAF's security audit maps each finding to the relevant OWASP ASVS 5.0 control and assigns a priority score based on impact, not just severity label.

---

### Snyk

Snyk is a commercial developer security platform focused primarily on software composition analysis (SCA) - identifying known vulnerabilities in open-source dependencies - plus container image scanning and some IaC policy checks. Its strength is developer experience: it integrates at the IDE, PR, and CI level with actionable fix advice and upgrade paths. It maintains its own vulnerability database that often has faster CVE coverage than NVD for popular ecosystems. The free tier is limited in scan frequency and project count for private repos. Snyk does not assess code quality, delivery velocity, system architecture, or operational maturity.

**How SAF complements:** Snyk SBOM and vulnerability reports contribute evidence for the Legal, Compliance and OSS axis and for the Security axis. SAF normalizes these findings against the archetype's risk tolerance and flags whether known-critical CVEs are in transitive or direct dependencies.

---

### Mend (formerly WhiteSource) and Checkmarx

Mend is an enterprise SCA platform with deep license compliance features, often chosen by organizations that need defensible license inventory alongside dependency vulnerability tracking. Checkmarx is an enterprise SAST and DAST platform with a long track record in regulated industries (finance, healthcare), offering proprietary rules engines and compliance report templates. Both are commercial, require licensing agreements, and are typically deployed by security teams rather than individual engineers. They do not address delivery metrics, frontend performance, or cross-domain readiness.

**Where SAF differs:** For teams that already use Mend or Checkmarx, SAF accepts their exported reports as evidence inputs rather than replacing them. SAF adds the cross-domain orchestration and scoring layer those tools do not provide.

---

### CAST Highlight

CAST Highlight is a portfolio-level code analysis tool used primarily by enterprises and system integrators to assess the quality of acquired or inherited software. It measures against ISO 5055 (structural software quality), estimates technical debt in financial terms, and identifies high-risk code patterns. Its primary use case is due diligence, migration scoping, and portfolio governance across many applications simultaneously. It does not run in developer CI pipelines, does not address delivery or operational metrics, and its commercial licensing makes it inaccessible to indie teams.

**How SAF complements:** CAST Highlight portfolio exports can serve as the code quality and complexity evidence baseline for large acquisitions. SAF consumes this as a starting signal and extends the assessment with the seven non-code axes CAST does not cover.

---

### Lighthouse / PageSpeed Insights

Lighthouse is Google's open-source automated tool for auditing web page quality across five dimensions: performance (Core Web Vitals), accessibility (a subset of WCAG), best practices, SEO, and progressive web app compliance. PageSpeed Insights runs Lighthouse against a URL and adds real-user CrX data from the Chrome User Experience Report (CrUX). Both are excellent, widely understood, and automatable in CI. They measure only the frontend - a single URL at a time - and have no visibility into backend latency, database query plans, API contract compliance, delivery cadence, or security beyond surface-level best practices.

**How SAF complements:** Lighthouse scores and Core Web Vitals field data are primary evidence for the Performance axis. SAF correlates them with backend latency budgets and database query plan findings to give a full-stack performance picture rather than a frontend-only score.

---

### DORA / Four Keys

DORA (DevOps Research and Assessment) is a research program that defines delivery performance metrics for software teams. The framework now tracks five metrics: deployment frequency, lead time for changes, change failure rate, failed deployment recovery time (formerly "mean time to restore"), and rework rate - the fifth metric, added in 2024, measures the proportion of deployments that address user-facing bugs rather than planned features. The open-source Four Keys project provides a data pipeline for computing these metrics from GitHub, GitLab, or Cloud Build event data. DORA metrics are aggregate delivery signals; they do not assess code quality, security posture, architecture, or product readiness.

**How SAF complements:** DORA metrics contribute evidence for the DevEx, Git and Release axis (5% of SAF 360 score in v4). SAF contextualizes them: an elite-tier DORA score in a system with a Critical security finding does not translate to overall readiness.

---

### OpenSSF Scorecard

OpenSSF Scorecard is an automated tool that measures the security health of open-source repositories across 19 checks (as of v5, with a v6 roadmap targeting expanded probes aligned to the OSPS Baseline in 2026). Checks cover topics such as branch protection, code review enforcement, CI test enforcement, dependency pinning, vulnerability disclosure policy, and binary artifact prevention. Each check scores 0-10. The tool is excellent for OSS maintainers and for enterprises evaluating OSS dependencies before adopting them. It is OSS-focused by design and does not address internal proprietary software, delivery velocity, frontend performance, or business readiness.

**How SAF complements:** Scorecard JSON output feeds the Legal, Compliance and OSS axis directly. For projects that distribute as open source, SAF maps each failing check to a priority finding in the risk register.

---

### SLSA framework

SLSA (Supply-chain Levels for Software Artifacts, pronounced "salsa") is an OpenSSF security framework that defines four provenance levels for build and release pipelines. Level 1 requires a signed build provenance statement; Level 4 requires hermetic, reproducible builds with two-party review of all changes. SLSA is implemented through attestations - signed metadata that consumers can verify. It directly addresses the software supply chain attack surface exposed by incidents like SolarWinds and XZ Utils. SLSA does not measure code quality, performance, or operational maturity; it is narrowly focused on build and release integrity.

**How SAF complements:** SLSA attestation presence and level contribute to the Security and Privacy axis and the Legal, Compliance and OSS axis. SAF checks SLSA level against the archetype profile - a public OSS library at SLSA Level 0 is a higher risk flag than a private internal tool at the same level.

---

### ISO/IEC 25010 (quality model)

ISO/IEC 25010 is not a tool - it is the international standard quality model for software product quality. The 2023 edition defines eight quality characteristics: functional suitability, performance efficiency, compatibility, interaction capability, reliability, security, maintainability, and flexibility. Each characteristic breaks into sub-characteristics. It does not scan code or produce scores; it provides the vocabulary and taxonomy that audit frameworks and tools reference when making quality claims. SAF's `/audit-quality` skill maps its rubric directly to ISO/IEC 25010 characteristics.

**How SAF differs:** SAF operationalizes ISO/IEC 25010 into a runnable rubric with AI-checkable questions per characteristic. The standard defines what quality means; SAF measures whether a specific system has it.

---

### IFPUG / COSMIC function points (sizing standards)

IFPUG Function Point Analysis and COSMIC Function Points are ISO-standardized methods for measuring software size independently of implementation technology or language. They count functional user requirements in terms of data movements or logical files. Certification and formal measurement require trained practitioners and paid certification bodies. These standards are used in contract management, outsourcing governance, and productivity benchmarking. They are not automated tools and do not assess quality, security, or operational readiness.

**How SAF differs:** SAF's complexity audit incorporates a lightweight function point estimate as one input to the Complexity and Size axis, without requiring certified practitioners. It is used for sizing context, not as a billing or contract metric.

---

## When to reach for each

| Scenario | Best fit |
|---|---|
| Continuous code quality gates on every PR | SonarQube / SonarCloud |
| Deep semantic vulnerability analysis (data-flow, injection) | CodeQL / GitHub Advanced Security |
| Custom SAST rules for in-house frameworks or policies | Semgrep or Opengrep |
| Dependency and container vulnerability scanning | Snyk, or OSV-Scanner for a free alternative |
| OSS health and supply chain posture for a public repo | OpenSSF Scorecard + SLSA attestations |
| Frontend performance in production with real-user data | Lighthouse + Core Web Vitals RUM (CrUX) |
| Delivery velocity and engineering throughput | DORA / Four Keys |
| Portfolio-level due diligence across many codebases | CAST Highlight |
| Full system readiness before launch, acquisition, or first paying customer | SAF |
| Regulatory compliance audit with documented evidence chain | SAF, consuming ASVS 5.0 controls and Snyk/CodeQL exports |

---

## Closing

SAF does not replace any of the tools described above. It is the orchestration and judgment layer that sits above them. A mature engineering team running SonarQube, Snyk, and Lighthouse in CI gets significantly more value from SAF by feeding those outputs into the 12-axis evidence catalog rather than reading three separate dashboards. A team running nothing yet gets the same value by letting SAF's AI-runnable audits gather evidence from the repository, configuration files, and interviews directly.

The goal is a single defensible answer to the question "is this system ready?" - with every score traced to numbered evidence, every weight declared, and every finding ordered by the ROI of fixing it. No single scanner answers that question. SAF does.
