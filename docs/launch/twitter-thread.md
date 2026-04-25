# Twitter/X thread - SAF v3.2 launch

---

**1/** Scanners find issues. SAF explains readiness.

Just shipped v3.2 of SAF: an open-source 360 software audit framework. 12 weighted axes, evidence-backed, MIT-licensed, AI-runnable.

https://github.com/aadedavid/software-audit-framework

---

**2/** The problem: you have 4 dashboards.

SonarQube. Snyk. Lighthouse. A DORA board.

None of them answer the actual question: "is this production-ready?"

You end up in a room doing a gut-feel exercise that ends in a slide deck no one fully trusts.

---

**3/** SAF is not another scanner.

It is the judgment layer above your existing signals.

Feed it SonarQube output, CodeQL findings, Lighthouse scores, DORA metrics, OpenSSF Scorecard. SAF synthesizes them into one explainable score.

---

**4/** The 12 axes:

- Functional completeness
- Specification alignment
- Code quality & maintainability
- Complexity & size
- Security & privacy
- Performance
- Scalability & architecture
- Reliability & operations
- Testing & quality gates
- DevEx, Git & release
- Product/commercial readiness
- Legal, compliance & OSS

---

**5/** The formula (v4, landing H2 2026):

SAF 360 Score = sum of (axis_score / 5 * weight) * 100

Result maps to 5 tiers: Prototype, Alpha, Beta, Release Candidate, Elite.

Weights shift by archetype. A B2C SaaS product weights security differently than an OSS library.

---

**6/** Important: the score is a decision-support index, not a certification.

A 72 in a healthcare system can carry more risk than a 55 in a content app.

Always read the score with the per-axis breakdown and the Risk Register. Anti-comparison-trap built in.

---

**7/** Two case studies live in the repo (redacted, real systems):

- ai-builder-os: 47/100, Beta tier
- atlas-nexus: 38.6/100, Beta tier

Both are AI-native products. Both audited cold with the current v3.2 skill set.

examples/ai-builder-os-2026-04 and examples/atlas-nexus-2026-04

---

**8/** Where things stand:

v3.2 now: 7 audit skills (quality, complexity, security, performance, scalability, mobile, completeness) + 2 dogfooding case studies.

v4 H2 (May-July): formal 12-axis CLI, Risk Register output, 3 new skills.

v4.1 H3 (July-Oct): SAF Lite for indie founders + AI-readiness skill.

---

**9/** Same framework, two audiences.

A CTO runs it with a B2B SaaS archetype profile. Gets a tier label, a heatmap, an ROI-ordered action backlog.

An indie founder runs it with a Lite profile. Gets the same artifact calibrated to their stage and risk tolerance.

One vocabulary. Different weights.

---

**10/** Why now.

The AI coding era moved the bottleneck. Writing code is no longer the constraint. Knowing whether the code is actually ready is.

We are entering the reviewer/orchestrator era. SAF is infrastructure for that era.

---

**11/** The skills run inside Claude Code today.

An agent can cold-start on an unfamiliar repo and finish a full audit in ~4 hours with no manual intervention.

Portable to any agent runtime in v4. The skills are the spec; the CLI is the wrapper.

---

**12/** MIT licensed. Open to contributions.

Repo: https://github.com/aadedavid/software-audit-framework

Star it, try a skill on your own codebase, open an issue. v4 timeline is in CHANGELOG.

---

## Posting tips

- Best window: 8-10am ET on a weekday (Tuesday or Wednesday ideal)
- Attach an image to tweet 1 - the differentiation matrix (SAF vs SonarQube / Snyk / Lighthouse / DORA) or a case study heatmap (axes as rows, score as color) performs well visually
- If you quote-tweet a relevant conversation about "is this production ready?" or "how do you do pre-launch audits?", drop tweet 1 as the reply with the thread as a quote
- Pin the thread for the first 48 hours if you have an account with any following
