# I built an open-source 360° software audit framework. Here is why scanners are not enough.

---

## The board meeting no one is ready for

The CTO walks into the room carrying a three-month-old Notion document stitched together from four different dashboards and a gut feeling. The board asks the question every engineering leader dreads: "Is this system production-ready?" The room goes quiet for three seconds longer than it should.

I have been that CTO. And I have watched that pause happen a dozen times in other organizations - at fundraising due diligence, before a public launch, before signing an SLA with a first enterprise customer. The pause is not caused by incompetence. It is caused by a structural problem: the answer genuinely does not exist in a single, defensible place. So the answer becomes a multi-week exercise. Three engineers audit the codebase informally. A product manager assembles a launch checklist. Someone digs through Datadog and pastes screenshots into a slide deck. The result is a 40-slide presentation that the board nods at, that no one really trusts, and that will be impossible to compare to any future state of the system.

The slide deck is not a readiness assessment. It is a performance of a readiness assessment. These are different things.

The problem is not that engineering teams are lazy. It is that there is no shared, rerunnable language for "production readiness." There is no instrument that maps every signal to a single explainable number with evidence behind each point and a prioritized list of what to fix first. After hitting this gap on three consecutive projects, I started building one.

---

## The fragmentation problem

SonarQube is excellent at what it does. So is Snyk. So is Lighthouse, DORA, and OpenSSF Scorecard. The problem is not that these tools are wrong. The problem is that each of them answers a different question, and none of them answers the one the board is asking.

SonarQube reports code smells and CISQ/ISO 5055 maintainability issues at file-and-line precision. Snyk reports CVEs in your dependency tree. Lighthouse reports your Largest Contentful Paint and your accessibility score. Your DORA dashboard tells you your deployment frequency and change failure rate, and since 2025 it also tracks rework rate. OpenSSF Scorecard tells you whether your OSS project has branch protection and signed releases. Each of these is a slice of signal. None of them produces the composite answer.

Engineering teams respond to this fragmentation by building their own integration layer: a Notion dashboard that pulls from all five tools, a monthly spreadsheet ritual, a "tech health score" that lives in one person's head. The output of this informal integration is a number that cannot be audited, cannot be compared across systems, and resets to zero when that person leaves. It is measurement fatigue dressed as measurement. What I wanted was a framework with an explicit rubric, declared weights, numbered evidence, and a formula you could run again in six months and get a literal diff.

---

## What I built and why

The Software Audit Framework, SAF, is a vendor-neutral, evidence-based audit framework designed to run on AI agents and produce one explainable 0-100 score across 12 weighted axes. The tagline is short and intentional: "Scanners find issues. SAF explains readiness."

SAF is not a replacement for SonarQube, Snyk, or Lighthouse. It is the layer above them. It consumes the evidence those tools produce, adds the dimensions they do not cover (operational readiness, spec alignment, delivery culture, legal posture), applies declared weights per axis, and produces three co-equal outputs: an overall score, a per-axis breakdown showing exactly where the system bleeds, and a prioritized Risk Register ordered by `priority_score = impact × probability × (5 - effort)`. The framework is MIT-licensed, runnable cold by an AI agent in roughly four hours, and has no vendor lock-in by design. The weights are declared and adjustable. The evidence catalog is numbered. Every finding traces to a specific entry. There is no black box.

---

## The 12-axis model

The core of SAF is a set of 12 axes that together cover the full surface area of production readiness. The axes map to standards where standards exist: ISO/IEC 25010 for quality characteristics, OWASP ASVS 5.0 for security, DORA (five metrics including the 2025-added rework rate) for delivery, Google SRE for reliability, OpenSSF Scorecard for OSS health, IFPUG/COSMIC (ISO/IEC 19761) for functional size, and CISQ/ISO 5055 for automated source code quality.

The weights are not arbitrary. They reflect the relative business consequence of failure in each dimension, calibrated to a default profile. They shift per archetype (more on that shortly), but the default weights are:

| Axis | Weight | Primary skill (v4) |
|---|---|---|
| Functional completeness | 12% | `/audit-spec-alignment` |
| Specification alignment | 10% | `/audit-spec-alignment` |
| Code quality and maintainability | 10% | `/audit-quality` |
| Complexity and size | 8% | `/audit-complexity` |
| Security and privacy | 12% | `/audit-security` |
| Performance | 8% | `/audit-performance` |
| Scalability and architecture | 8% | `/audit-scalability` |
| Reliability and operations | 10% | `/audit-scalability` + `/audit-operational-readiness` |
| Testing and quality gates | 7% | `/audit-quality` (testability facet) |
| DevEx, Git and release | 5% | `/audit-delivery-devex` |
| Product and commercial readiness | 5% | `/audit-completeness` (refactored) |
| Legal, compliance and OSS | 5% | `/audit-oss-readiness` |

**Total: 100%.**

The formula is designed to be transparent and auditable:

> **`SAF_360_SCORE = Σ (axis_score_0_to_5 / 5 × axis_weight) × 100`**
>
> Each axis is scored 0-5 by the auditing agent against a rubric with numbered evidence references. The formula normalizes each axis to a 0-1 range, weights it, and sums to a 0-100 score.

The result maps to five tiers, each with a specific operational meaning:

| Score | Tier | What it means |
|---|---|---|
| 0-30 | Prototype | Proof of concept; not safe for paying customers |
| 31-50 | Beta | Happy paths work; security and reliability are immature |
| 51-70 | Initial production | Fit for paying customers with active supervision |
| 71-85 | Mature production | SLO defined, postmortem culture, SLA is defensible |
| 86-100 | Elite | DORA Elite performance, chaos engineering, mutation testing |

The tier is a diagnosis, not a medal. A system can be correctly classified as Beta and be perfectly healthy for its stage. The tier tells you what the next investment decision should be about, not whether you should feel ashamed of your codebase.

---

## Three co-equal outputs and the certification trap

A single number is dangerous if you treat it as a certificate. A system scoring 72 in a healthcare context can carry more risk than a system scoring 55 in a content app, because the axes with failing scores are different, and the consequence of each failure is different. SAF produces three co-equal outputs specifically to prevent this trap.

The first output is the overall score: a single 0-100 index for executive communication and trend tracking. The second is the per-axis breakdown, which shows exactly where the system is strong and where it bleeds. A perfect security score should not mask a failing reliability axis. The third is the prioritized Risk Register, where every finding computes a priority score ordered by ROI, so the first item on the list is always the highest-consequence fix relative to its implementation cost, not the most recent finding or the one the most vocal engineer cares about. The Risk Register includes business risk language, not just technical descriptions, because the audience for the output includes people who cannot and should not have to read code.

> **SAF Score is a decision-support index, not a certification.** A score of 72 in a healthcare system can carry more risk than a score of 55 in a content app. Always read the score together with per-axis breakdown and the Risk Register.

---

## Case study: atlas-nexus at 38.6/100

The most useful thing I can show is a real audit. Atlas Nexus is an AI-native personal knowledge platform: it ingests content from six source types, processes each item through a four-stage LLM pipeline (scout, fetch, enrich, rank), stores embeddings for semantic retrieval, and surfaces daily digests and a personal LLM workspace that injects curated knowledge before every model response. It is genuinely ambitious software. The full case study is in `examples/atlas-nexus-2026-04/`.

The system scored 38.6/100, placing it firmly in Beta tier. Functional completeness scored 4/5 - the core loop is real and working, end-to-end. Centralized LLM routing, structured logging throughout, and typed schemas on both sides of the API boundary are genuine engineering strengths.

Where it bleeds is exactly where you would expect for a system built by one person for personal use. Security scored 2/5: there is no authentication on any API endpoint. Any process that can reach the backend port can read all personal knowledge content, invoke LLM calls, and trigger external data collection. OWASP ASVS 5.0 Level 1 minimum requires authentication on all endpoints - this is a critical finding. Reliability scored 2/5: no distributed traces, no alerting, no CI/CD pipeline. Background tasks can fail silently. The DORA tier is Low, not from negligence, but from building personal tooling rather than production infrastructure.

The score made the launch decision concrete. Ship for personal use - the functional completeness justifies it. Do not open to external users without addressing authentication, rate limiting on LLM-triggering endpoints, observability, and AI pipeline test coverage. Without the SAF run, that decision would have been a conversation. With it, it is a documented position with evidence references and a prioritized backlog.

The audit also surfaced something a scanner will never tell you: D16 (spec vs. implementation) scored 4/5 because every implemented feature maps to a PRD with explicit verification criteria. Strong documentation and architectural clarity are real strengths that affect maintainability, and they belong in a readiness assessment.

---

## The dual audience problem

The hardest design decision in SAF was not the formula. It was the dual audience. How do you serve a CTO managing a 50-person engineering team and a solo indie founder who shipped their first paying product last week, with the same framework, without producing something irrelevant to either?

The answer is *archetype profiles*. SAF supports six profiles that adjust axis weights to reflect what matters for your stage and market. The same rubric, the same evidence catalog format, and the same 0-5 axis scales apply across all profiles - only the weights shift. For B2B SaaS at Series A, security, reliability, and legal compliance are elevated because one breach can be existential. For an indie pre-revenue product, functional completeness and security are elevated, but legal and DevEx drop because the risk profile is different. For an OSS library, code quality and OSS readiness dominate. For an AI product, security and spec-alignment rise and the AI-readiness overlay applies hard.

SAF also supports a risk-appetite overlay. A product handling sensitive PII carries different consequence weight than a productivity tool. A B2B system with contractual SLAs faces different stakes on the reliability axis than a hobbyist tool. The overlay does not change the rubric - it changes how you read the tier. A Beta classification might be perfectly appropriate for a hobby project. It is not appropriate when an enterprise SLA is attached.

---

## Why now: the AI coding era

According to the Stack Overflow Developer Survey 2025, more than 84% of developers use or plan to use AI coding tools. The bottleneck is shifting. Writing code is no longer the constraint. Knowing whether code is ready is. The reviewer and orchestrator function - the person or process that evaluates AI-generated output and decides what ships - is becoming one of the most valuable roles in engineering. SAF is the assessment layer for that function.

The AI coding era also creates a new failure mode. When a developer writes every line manually over six months, they develop implicit knowledge of what is missing. When a team ships a feature in an afternoon with an AI agent, that implicit knowledge does not form. The code may be syntactically correct and functionally complete - and still be missing authentication, observability, and operational documentation. SAF forces an explicit audit of the dimensions AI coding tools routinely skip, because they optimize for "does this work?" not "is this ready?" The AI-native design of SAF, runnable cold against any repo in about four hours, is the answer to a specific question: who runs the reviewer function when everyone is building faster than ever?

---

## What exists now and what is coming

I want to be specific about what is real today and what is on the roadmap, because conflating the two is a form of dishonesty I have seen damage trust in open-source projects.

**v3.2 today:** Seven audit skills are implemented and documented - quality (ISO/IEC 25010), complexity (McCabe + Cognitive + IFPUG Function Points), security (OWASP ASVS 5.0 + STRIDE + LGPD/GDPR), performance (Core Web Vitals + latency budget + query plans), scalability and reliability (SLO/SLI + error budget + DORA), mobile (four paradigms + OWASP MASVS), and completeness (the current meta-aggregator). Two case studies are documented. The framework is runnable in Claude Code today via the skill set in `~/.claude/skills/`. The evidence catalog format, meta-framework documentation, evidence template, and bootstrap script are all present and working. MIT license. Eleven output templates including heatmap, findings matrix, executive summary, and action plan. This is the version I am shipping now.

**v4 (H2, targeting May-July 2026):** The formal 12-axis SAF 360 Score lands here, documented in `docs/03-saf-360-score.md`. Three new skills ship: `/audit-spec-alignment` (spec-vs-implementation gap - the highest-priority dimension no competitor covers), `/audit-operational-readiness` (*runbooks*, on-call, SLO validation, incident history), and `/audit-delivery-devex` (DORA five metrics including the 2025 rework rate, plus SPACE framework). The CLI ships: `npx saf audit --profile <archetype>` outputs `saf-report.md`, `saf-score.json`, and `saf-findings.csv`. Archetype weight tables for all five profiles publish in `docs/04-archetype-weights.md`. A second public case study: a mid-sized OSS library. The master orchestrator renames to `/saf`.

**v4.1-4.2 (H3, July-October 2026):** Two remaining skills - `/audit-oss-readiness` (OpenSSF Scorecard, SBOM in CycloneDX/SPDX, license compliance via FOSSA/ScanCode, REUSE compliance) and `/audit-ai-readiness` (prompt injection detection, model cards, AI SBOM). SAF Lite ships: six plain-language questions, one 0-100 score, same evidence structure as Full, promotable to Full without re-collecting evidence. Four reference adapters (Semgrep, OpenSSF Scorecard, Lighthouse, npm audit/osv-scanner) demonstrate the evidence schema contract and give contributors a working template. A GitHub Action template for continuous auditing on PRs.

What is not built yet: the CLI, the per-archetype weight tables, the three v4 skills, the confidence model, and SAF Lite. I am being explicit about this because you deserve to know what you are getting when you clone the repo today.

---

## Try it, contribute, follow along

The quickest way to start is:

```bash
git clone https://github.com/aadedavid/software-audit-framework.git
cd software-audit-framework
bash bootstrap/init-saf.sh
```

This creates a `docs/audits/` scaffold in your repo with all templates, the meta-framework, and the evidence catalog format. If you use Claude Code, copy the `skills/` directory to `~/.claude/skills/` and run `/sw-quality-assessment` to start the full audit.

If you run an audit and find a rubric that does not map to your stack, or a weight that does not match your actual risk profile, that is the feedback that makes the framework better. `CONTRIBUTING.md` is in the repo. Good-first-issues are planned for v4. The repo is at [github.com/aadedavid/software-audit-framework](https://github.com/aadedavid/software-audit-framework). Watch for releases to follow v4.

---

*If you found this useful, the most valuable thing you can do is run an audit on your own system and share what did and did not match your intuitions. The framework only improves through real evidence from real systems.*

---

**Differentiation at a glance:**

```
                  | Code | Delivery | Product | Legal | AI-ready | Score  | AI-runnable
------------------+------+----------+---------+-------+----------+--------+------------
SonarQube/Cloud   |  X   |          |         |       |          | Partial|
Snyk / Semgrep    |  X   |          |         |       |          |        |
CAST Highlight    |  X   |          |         |       |          | Partial|
Lighthouse / PSI  |      |          |         |       |          |        |
DORA              |      |    X     |         |       |          |        |
OpenSSF Scorecard |      |          |         |  X    |          |        |
SAF               |  X   |    X     |    X    |  X    |    X     |  0-100 |     X
------------------+------+----------+---------+-------+----------+--------+------------
License           | LGPL | N/A      | -       | -     | -        |        |    MIT
```

SAF is the only open-source framework that crosses code, delivery, product, legal, and AI-readiness in a single score with an explicit rubric, runnable cold by an AI agent.
