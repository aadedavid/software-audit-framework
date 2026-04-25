<!--
  Recommended posting day/time: Tuesday or Wednesday, 9-10am ET
  Title (<=80 chars): Show HN: SAF, an open-source 360° software audit framework
  URL: https://github.com/aadedavid/software-audit-framework
-->

Engineering leaders and indie founders face the same question before approving launch, signing off on a sprint, or handing a system to a client: "is this actually production-ready?" Today there is no single defensible answer. SonarQube reports code smells, Snyk reports CVEs, Lighthouse reports Core Web Vitals, DORA dashboards report deploy cadence. None of these answer the strategic question in one place. The result is a multi-week gut-feel exercise that ends in a slide deck no one fully trusts.

SAF (Software Audit Framework) is a vendor-neutral, evidence-based framework - not another scanner. It reads code, delivery, product, and legal signals, then produces a 0-100 score across 12 weighted axes. Every axis score traces to numbered evidence in a catalog, so "why 47?" has a precise answer. The framework is runnable by AI agents: today via Claude Code skills, with a portable agent runtime planned. Every finding ships with `priority_score = impact × probability × (5 - effort)`, ordered by ROI, so the action backlog is already sorted when the audit finishes.

What is there today (v3.2): seven audit skills covering code quality (ISO/IEC 25010), complexity (McCabe + Cognitive Complexity + Function Points), security (OWASP ASVS 5.0 + STRIDE + LGPD/GDPR), performance (Core Web Vitals + latency budgets + query plans), scalability (DORA + SLO/error budget + chaos), mobile (OWASP MASVS across 4 paradigms), and completeness (meta-aggregator). Two dogfooding case studies on real AI-native systems are in the examples directory. The formal 12-axis SAF 360 Score, a `npx saf audit --profile` CLI, and a structured Risk Register output are v4 deliverables targeting H2 (May-July 2026). SAF Lite for indie founders and an AI-readiness skill land in H3 (July-October 2026).

I built this because I run software audits manually too often, and every existing tool covers only one slice. I wanted a vendor-neutral, evidence-based layer that consumes their outputs and produces explainable judgment - one artifact a CTO can present to a board and an indie founder can run solo in an afternoon. The standards SAF builds on are public (ISO/IEC 25010, OWASP ASVS 5.0, DORA 5 metrics, Google SRE, OpenSSF Scorecard, IFPUG/COSMIC, CISQ/ISO 5055), the weights are declared, and every weight is adjustable per archetype profile. MIT licensed.

Repo: https://github.com/aadedavid/software-audit-framework. Two case studies live: examples/ai-builder-os-2026-04 (47/100, Beta) and examples/atlas-nexus-2026-04 (38.6/100, Beta). Happy to discuss positioning vs SonarQube, CodeQL, Snyk, Lighthouse, or DORA tooling - and honest about what is not built yet.

---

## Notes: first comment template

"Thanks for the interest. A few things worth clarifying upfront:

License is MIT - no AGPL or commercial restrictions. The goal is wide adoption, not vendor lock-in.

SAF is not anti-Sonar, anti-Snyk, or anti-Lighthouse. Think of it as the judgment layer above those signals, not a replacement. SonarQube tells you your cyclomatic complexity is 32. SAF tells you whether a complexity of 32, combined with 0 integration tests and no runbook, makes this system Beta or Prototype tier - and in which direction to invest first. The scanners keep running; SAF synthesizes their outputs.

The score is explicitly labeled a decision-support index, not a certification. A 72 in a healthcare system carries more risk than a 55 in a content app. The per-axis breakdown and Risk Register are designed to carry that nuance."

---

## Anticipated questions

**Q: How is this different from SonarQube / CodeQL / Snyk?**

Those tools are scanners - they detect issues within their domain (static analysis, dependency vulnerabilities). SAF is not a scanner. It consumes the outputs of scanners and synthesizes them into a multi-axis judgment with explicit weights. SonarQube does not cover DORA metrics, compliance, or commercial readiness. SAF covers all 12 axes and produces a single defensible score with a prioritized Risk Register. The analogy: a blood panel vs a doctor's assessment.

**Q: Why 12 axes specifically?**

The 12 axes cover the categories that actually appear in pre-launch reviews, due-diligence processes, and post-incident retrospectives: functional completeness, specification alignment, code quality, complexity, security, performance, scalability, reliability/ops, testing, developer experience, product/commercial, and legal/OSS. Fewer and you are missing real failure modes. More and the model becomes too noisy to act on. The weights are declared and adjustable by archetype profile - a B2C SaaS product weights security and performance heavier than an OSS library, for example.

**Q: What does "AI-runnable" mean in practice?**

The seven audit skills are Claude Code slash commands. An agent can cold-start on an unfamiliar repo and run a full audit in roughly 4 hours with no manual intervention. The skills produce a structured evidence catalog and metrics line (`metrics.jsonl`) so successive audits show literal delta. The plan for v4 is a CLI (`npx saf audit --profile`) that wraps the skills in a portable agent runtime, making it runnable outside Claude Code.

**Q: Is this production ready itself?**

Honest answer: no, Beta. v3.2 covers seven audit dimensions and two dogfooded case studies. The formal 12-axis 360 Score (the complete model described in README) is a v4 deliverable targeting H2 2026. The current skills produce useful, evidence-backed outputs, but the aggregate scoring formula and the CLI are not yet shipped. The case studies are real audits on real AI-native systems, run with the current skill set.

**Q: What is the v4 timeline?**

v4 (H2, May-July 2026): formal 12-axis SAF 360 Score, archetype profiles with explicit weight tables, `npx saf audit --profile` CLI, structured Risk Register output, three new skills (spec alignment, operational readiness, delivery/DevEx).
v4.1-4.2 (H3, July-October 2026): SAF Lite for indie founders, AI-readiness skill (prompt injection, model cards, AI SBOM), reference adapters for external runners.

**Q: Why MIT and not AGPL?**

AGPL would create friction for any commercial team that wants to adopt SAF inside their toolchain - exactly the audience that needs it most. The goal is to make this the default audit vocabulary for engineering teams and auditors, which requires zero license risk. MIT achieves that. Sustainability will come from professional services, hosted scoring, or commercial archetype profiles if demand warrants it - not from restricting access to the framework itself.
