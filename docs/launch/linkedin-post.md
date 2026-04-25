# LinkedIn post - SAF v3.2 launch

---

Before approving a launch, clearing a system for acquisition due diligence, or committing the next quarter's roadmap investment, there is one question that tends to stop a room: "is this software actually production-ready?" Most teams cannot answer it with a single defensible number.

The tools exist - SonarQube, Snyk, Lighthouse, DORA dashboards, OpenSSF Scorecard - but each answers a slice. Code quality is separate from security. Security is separate from delivery velocity. Delivery velocity is separate from commercial and legal readiness. The result is a multi-week synthesis exercise, usually spreadsheet-driven, that ends in a judgment that is hard to justify and impossible to track over time.

SAF (Software Audit Framework) is an open-source framework designed to close that gap. It is vendor-neutral and evidence-based: it reads signals from your existing tools and produces a single 0-100 score across 12 weighted axes (code quality, complexity, security, performance, scalability, reliability, testing, developer experience, specification alignment, completeness, commercial readiness, and legal/OSS compliance). Every axis score traces to numbered evidence in a catalog - "why 47?" has a precise answer. Every finding is ordered by a priority formula (impact times probability times inverse effort) so the action backlog is sorted by ROI before the meeting starts.

The framework is designed to run with AI agents. Today it runs as seven Claude Code audit skills, covering quality (ISO/IEC 25010), complexity (McCabe, Cognitive Complexity, Function Points), security (OWASP ASVS 5.0 + STRIDE + LGPD/GDPR), performance (Core Web Vitals, latency budgets, query plans), scalability (DORA 5 metrics, SLO/error budgets, chaos readiness), mobile (OWASP MASVS across four paradigms), and completeness. A formal CLI (`npx saf audit --profile`) and a structured Risk Register output are v4 deliverables targeting H2 2026 (May-July). SAF Lite - a lighter archetype profile for early-stage and indie products - and an AI-readiness skill land in H3 (July-October 2026). Both timelines are public in the CHANGELOG.

The framework is MIT-licensed and open for contribution. Two dogfooding case studies are live in the repository - real AI-native systems audited cold, with scores redacted to protect IP but methodology fully visible: examples/ai-builder-os-2026-04 (47/100, Beta) and examples/atlas-nexus-2026-04 (38.6/100, Beta). The repo is at https://github.com/aadedavid/software-audit-framework. v4 roadmap is in the README and CHANGELOG.

If you are carrying a backlog of audit ad-hoc spreadsheets, take a look. Feedback welcome.

---

## Posting tips

- Best window: Tuesday or Wednesday morning, 7-9am in your timezone (LinkedIn's algorithm favors early-week, early-morning posts for professional content)
- Tag relevant communities or accounts once, with substantive context: mention DORA when linking to the delivery/DevEx axis, OpenSSF when referencing the OSS compliance axis, OWASP when mentioning the security skill - not as a spray, but as a genuine signal that the content is relevant
- A short comment from yourself in the first 30 minutes (e.g., a one-line note on the hardest design decision - the 12-axis weight model) increases reach before the algorithm stabilizes the post
- Avoid posting during lunch or Friday afternoons; engagement drops sharply for technical content outside the Tuesday-Thursday morning window
