# Changelog

All notable changes are documented here.

Format based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versioning follows [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Fixed
- `bootstrap/init-saf.sh` failed after `install-skills.sh` because it looked for templates in a skill folder that has none. It now copies them from the clone.
- The scaffold is created in `docs/auditorias/`, the path that the skills and `INSTALL.md` already use.
- Skills point to the template file names that exist in `templates/`.

### Added
- `AGENTS.md` with the working rules for AI agents.

### Changed
- Case studies in `examples/` now follow the redaction checklist in `examples/README.md`.

### Planned for v4 (H2, 2026-05 to 2026-07)
- 12-axis SAF 360 Score formally implemented across all skills
- 3 new audit skills: `audit-spec-alignment`, `audit-operational-readiness`, `audit-delivery-devex`
- Refactor of `audit-completeness` into a meta-aggregator that consumes outputs of all other skills
- Archetype weight tables in `docs/04-archetype-weights.md` (B2B SaaS, B2C SaaS, OSS library, indie product, mobile-first)
- Risk-appetite overlay (4-5 yes/no questions modulating archetype weights)
- Formal `evidence.json` schema with `confidence` field as first-class
- CLI: `npx saf audit --profile <archetype>` producing `saf-report.md`, `saf-score.json`, `saf-findings.csv`
- Second public case study (anonymized OSS library audit)

### Planned for v4.1-v4.2 (H3, 2026-07 to 2026-10)
- `audit-oss-readiness` (OpenSSF Scorecard, SBOM, SLSA, license compliance)
- `audit-ai-readiness` promoted from cross-cutting overlay to standalone skill (if v4 launch validates demand)
- Confidence model documented in `docs/05-confidence-model.md`
- `saf-lite` skill released with 6 plain-language axis aliases mapped to canonical taxonomy
- 3-4 reference adapters in `adapters/`: Semgrep, OpenSSF Scorecard, Lighthouse, npm audit / osv-scanner
- GitHub Action template at `bootstrap/github-action-saf.yml`

## [3.5.0] - 2026-04-25

### Added

This release makes SAF installable end-to-end. Previously the repo shipped templates and meta-framework docs but no Claude Code skill manifests; users had to write their own. Now the 10 skills ship as artifacts and a one-shot installer handles setup.

**10 Claude Code skill manifests in `skills/`** (translated to English from internal Portuguese versions; sanitized of project-specific references):

- `sw-quality-assessment` (master orchestrator, runs all 7 audits in parallel and consolidates)
- `audit-quality` (ISO/IEC 25010 + WCAG 2.2 AA + Core Web Vitals + DORA + SPACE)
- `audit-complexity` (McCabe + Cognitive + Function Points IFPUG + 3 lenses)
- `audit-security` (OWASP ASVS 5.0 + STRIDE + LGPD/GDPR + dependency + secrets scan)
- `audit-performance` (Core Web Vitals + latency budget + query plans across FE, BE, DB)
- `audit-scalability` (SLO/SLI + error budget + chaos + three pillars + DORA)
- `audit-mobile` (4 paradigms: responsive, PWA, native, hybrid + OWASP MASVS 2.0)
- `audit-completeness` (maturity score 0-100% across 18 dimensions)
- `audit-traceability` (specification recovery from code, FE↔BE contract gap detection, traceability matrix generation)
- `saf-templates` (resource library, not user-invocable; auto-loaded by the audit skills)

**`INSTALL.md`** in the repo root: 200+ line installation guide covering prerequisites (Claude Code installed), quickstart (4 commands), what gets installed, manual install path, verification, update, uninstall, and troubleshooting.

**`bootstrap/install-skills.sh`**: idempotent installer copying `skills/*` to `~/.claude/skills/`. Supports `--force` flag to overwrite existing. Validates Claude Code presence, prints summary (installed/skipped/errors), and points to `init-saf.sh` as next step.

### Notes

- `audit-traceability` exists as a real skill today and addresses the gap the v4 H2 plan attributed to a new `audit-spec-alignment`. The v4 H2 work will refine the existing `audit-traceability` (extend rubric, add v4 enrichments for auto-sync drift, executable gates, invariants) rather than create a parallel skill. The 12-axis SAF 360 Score mapping in the README still names "Specification Alignment" as the axis; `audit-traceability` is the implementing skill.
- The skill descriptions reference `docs/auditorias/` paths because that is where `bootstrap/init-saf.sh` places framework docs inside the user's target project. The path is project-relative, not repo-relative.

## [3.4.0] - 2026-04-25

### Added

Five new templates in `templates/` codifying methodology patterns observed in production repos:

- `traceability-matrix.md`: maps features, endpoints, database objects, and background jobs to spec, code, and test. Includes a Python automation snippet for auto-detecting drift between documented items and actual usage in the source tree
- `living-documentation.md`: defines Use Case (UC), Acceptance Criteria (CA), and Guardrail (G) schema with bidirectional test-linking pattern. Each UC, CA, and G references the test that proves it; tests reference back to the spec they enforce. Status taxonomy: Implemented + Verified, Implemented + Unverified, Planned, Deprecated
- `acceptance-gates.py`: runnable Python module showing how to model acceptance criteria as executable data structures (metric, operator, threshold, type). Includes 6 example gates covering absolute thresholds, delta vs baseline, p95 latency, boolean checks, and count thresholds. Ships with a CLI and `--strict` flag for CI usage
- `INDEX.md`: intent-based navigation table with 18 example rows. Reduces onboarding time by mapping common intents to canonical documents ("I need to do X" → "Go to file Y" → "Why this file")
- `ADR.md`: Michael Nygard ADR format template plus a complete filled example for "use PostgreSQL as primary datastore"

New standards documentation (`docs/standards/agentic-readiness.md`):

- 2-3 page executive summary of 7 external frameworks that the SAF v4 H3 release will absorb into the planned `/audit-ai-readiness` standalone skill (8 sub-dimensions): ARC Framework (capability risk taxonomy), AGENTSAFE (lifecycle governance Design to Audit), RAMPART (safety-as-code with statistical trial policies), DeepEval (pytest-style LLM evaluation), Stanford HELM (holistic model evaluation), Langfuse and Braintrust (LLM observability), Every Eval Ever (unified eval metadata). NIST AI RMF covered as governance umbrella

### Changed

`docs/comparison.md` expanded from 148 to 189 lines:

- 4 new tools added to the at-a-glance matrix: DeepEval, Langfuse, Braintrust, AgentDojo
- 4 new tool-by-tool sub-sections, each with a "Where SAF pairs with" line mapping to specific `/audit-ai-readiness` sub-dimensions
- 3 new scenarios in the "When to reach for each" decision table

### Notes

This release codifies methodology patterns and establishes the agentic readiness lineage that SAF v4 H3 will formalize. No new audit skill in v3.4; this is template and documentation scaffolding only.

### Roadmap update

The original v4 H3 plan placed `/audit-ai-readiness` as a cross-cutting overlay with promotion to standalone deferred to v5 conditional on demand. With this release the plan is firmed up: `/audit-ai-readiness` will ship as a formal standalone skill in v4 H3 (jul-out 2026) with 8 sub-dimensions covering capability risk taxonomy, lifecycle governance, safety-as-code, prompt injection robustness, eval observability, model cards and AI SBOM, cost and resource governance, decision audit trail.

## [3.3.0] - 2026-04-25

### Added
- `docs/comparison.md`: honest comparison of SAF against 12 tools and standards in the audit ecosystem (SonarQube, CodeQL, Semgrep / Opengrep, Snyk, Mend, Checkmarx, CAST Highlight, Lighthouse, DORA / Four Keys, OpenSSF Scorecard, SLSA, ISO/IEC 25010, IFPUG / COSMIC). Frames SAF as the orchestration and judgment layer above existing scanners, with a "Pairs with SAF as" column making the relationship concrete
- `docs/launch/show-hn.md`: Show HN submission draft with frontmatter (recommended day/time, title, URL), 4-paragraph body, and a Q and A section preparing answers for the most likely community pushback (SonarQube diff, 12-axis rationale, AI-runnable angle, Beta honesty, v4 timeline, MIT vs AGPL)
- `docs/launch/twitter-thread.md`: 12-tweet thread under 280 chars each, leading with the tagline and walking through problem, differentiation, 12 axes, scoring formula, anti-comparison disclaimer, case studies, version honesty, dual audience, reviewer era, AI-runnable angle, and a CTA. Includes posting tips
- `docs/launch/linkedin-post.md`: 350-word post for engineering leaders, opening with the strategic question framing
- `docs/launch/devto-article.md`: 1500-2500 word long-form launch article with hook, fragmentation problem, 12-axis walkthrough, atlas-nexus case study summary, dual audience framing, AI-native era argument, and roadmap. ASCII matrix included
- `.github/ISSUE_TEMPLATE/bug_report.md`, `.github/ISSUE_TEMPLATE/feature_request.md`, `.github/PULL_REQUEST_TEMPLATE.md`: community contribution templates aligned with the framework's redaction policy and standards alignment checklist
- `docs/_internal/repo-metadata.md`: operational note with the description, homepage, and 20 GitHub topics to apply manually via the UI or with an admin-scope token (the standard contents-only PAT cannot edit repo metadata)
- `docs/_internal/release-notes.md`: pre-written GitHub Releases page bodies for v3.1.0 and v3.2.0, ready to paste into the Releases UI when promoting tags

### Changed
- `CONTRIBUTING.md` fully rewritten in English (was Portuguese in initial public release). Updated repo URL, removed emojis from priority lists, added redaction checklist for case study contributions, added discussion forum guidance

### Notes
- Distribution and GTM material is now in the repo as transparent operational artifacts. The `docs/launch/` drafts are templates for the maintainer to use when publishing on Show HN, Twitter, LinkedIn, dev.to. Community contributors can reference them when proposing related coverage
- `docs/_internal/` contains notes that need to be applied manually via GitHub UI; once applied, the corresponding files can be moved to `docs/operations/` as historical record

## [3.2.0] - 2026-04-25

### Added
- First two public case studies in `examples/`, demonstrating SAF audits on real AI-native systems:
  - `examples/ai-builder-os-2026-04/`: agentic system for idea-to-deploy automation. Score: 47/100 (Beta tier). 27 findings across 6 axes (mobile excluded). Highlights production-hardened agent loop versus operational hygiene gap pattern
  - `examples/atlas-nexus-2026-04/`: AI-native personal knowledge platform with multi-stage LLM processing (enrichment, ranking, synthesis, insights). Score: 38.6/100 (Beta tier). 25 findings. Surfaces AI-specific risks (prompt injection, unbounded LLM cost exposure) that traditional security frameworks do not cover
- Both case studies follow strict redaction policy: no file paths, no code snippets, no specific vulnerabilities, no vendor service names, no credentials. Outputs include executive summary, per-axis scores with rationale, heatmap, findings summary, action plan, audit method statement
- `examples/README.md` documents the redaction checklist for future contributors

### Notes
- The case studies demonstrate dogfooding: SAF v3.1 was used to audit two real AI-native systems by the framework author. They serve as the public hero examples for the framework launch
- Future case studies (community-contributed or anonymized OSS audits) follow the same redaction policy

## [3.1.0] - 2026-04-25

### Added
- Public open-source release under MIT license
- `CODE_OF_CONDUCT.md` (Contributor Covenant 2.1)
- `SECURITY.md` (responsible disclosure policy)
- New tagline: "Scanners find issues. SAF explains readiness."
- 12-axis SAF 360 Score model documented in `README.md` (formal implementation lands in v4 H2)
- Decision-support disclaimer ("SAF Score is a decision-support index, not a certification") to prevent score-as-certification misuse
- Three co-equal output framing: overall score + per-axis scores + prioritized Risk Register
- 6 archetype profiles introduced: B2B SaaS, B2C SaaS, indie product, OSS library, mobile-first, AI/LLM product
- SAF Lite vision documented (planned for v4 H3) with 6 plain-language axis aliases mapping to the canonical taxonomy
- Sample Risk Register output format in README

### Changed
- All template filenames standardized in English: `qualidade.md` to `code-quality.md`, `complexidade.md` to `complexity.md`, `seguranca.md` to `security.md`, `escalabilidade-reliability-observabilidade.md` to `scalability-reliability.md`, `completude.md` to `completeness.md`, `sumario-executivo.md` to `executive-summary.md`, `matriz-achados.csv` to `findings-matrix.csv`, `plano-de-acao.md` to `action-plan.md`
- All meta-framework docs (`00-meta-framework.md`, `01-onboarding.md`, `02-evidence-catalog.md`) and the 11 templates translated to English for global audience
- `bootstrap/init-saf.sh` translated to English with corrected upstream URL reference
- Evidence catalog reformatted: format reference with 3 illustrative sample entries; real audit cycle data moved out of catalog and deferred to anonymized case studies in `examples/`

### Notes
- The 12-axis SAF 360 Score is documented as the v4 vision; this v3.1 release provides the existing 7 audit skills (1 master orchestrator, 6 specialized) with their own scoring rubrics. Users who run the audits today get a maturity assessment via the existing `audit-completeness` skill until the v4 refactor lands.

## [3.0.0] - 2026-04-24

### Added
- Maturity score 0-100% explainable via the new `audit-completeness` module
- 18 weighted dimensions with formula `score = Σ (axis_score / 5) × weight × 100`
- 5 maturity tiers: Prototype, Beta, Initial production, Mature production, Elite production
- 3 complexity lenses (essential, accidental, absolute) inspired by Fred Brooks
- Reference table of well-known systems (Calculator 20 FP up to Windows 10M FP)
- Initial structure for the public open-source repo
- `bootstrap/init-saf.sh` script to initialize SAF in any repo
- Full `README.md` plus `CONTRIBUTING.md` and `CHANGELOG.md`

### Changed
- Meta-framework now references 7 audits (was 6)
- Complexity template rewritten with the 3 lenses
- Framework README expanded with philosophy and references

## [2.0.0] - 2026-04-24

### Added
- 3 new specialized audits:
  - Performance (FE Core Web Vitals + BE latency budget + DB query plans)
  - Scalability + Reliability + Observability (SLO/SLI + chaos engineering + three pillars + DORA)
  - Mobile (4 paradigms: web responsive, PWA, native, hybrid + OWASP MASVS 2.0)

### Changed
- Meta-framework updated to 6 audits

## [1.0.0] - 2026-04-24

### Added
- 3 initial specialized audits:
  - Quality (ISO/IEC 25010 + WCAG + Core Web Vitals + DORA)
  - Complexity (McCabe + Cognitive + Function Points + architectural)
  - Security (OWASP ASVS + STRIDE + LGPD)
- Meta-framework with scales, 0-5 rubric, priority_score formula
- 8-step onboarding guide
- Evidence catalog (E-NNN)
- 4 consolidated deliverables (executive summary, heatmap, findings matrix CSV, action plan)
- Historical tracking in `metrics.jsonl` for time-based diffing

[Unreleased]: https://github.com/aadedavid/software-audit-framework/compare/v3.5.0...HEAD
[3.5.0]: https://github.com/aadedavid/software-audit-framework/compare/v3.4.0...v3.5.0
[3.4.0]: https://github.com/aadedavid/software-audit-framework/compare/v3.3.0...v3.4.0
[3.3.0]: https://github.com/aadedavid/software-audit-framework/compare/v3.2.0...v3.3.0
[3.2.0]: https://github.com/aadedavid/software-audit-framework/compare/v3.1.0...v3.2.0
[3.1.0]: https://github.com/aadedavid/software-audit-framework/compare/v3.0.0...v3.1.0
[3.0.0]: https://github.com/aadedavid/software-audit-framework/compare/v2.0.0...v3.0.0
[2.0.0]: https://github.com/aadedavid/software-audit-framework/compare/v1.0.0...v2.0.0
[1.0.0]: https://github.com/aadedavid/software-audit-framework/releases/tag/v1.0.0
