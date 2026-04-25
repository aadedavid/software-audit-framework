# Changelog

All notable changes are documented here.

Format based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versioning follows [Semantic Versioning](https://semver.org/).

## [Unreleased]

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

[Unreleased]: https://github.com/aadedavid/software-audit-framework/compare/v3.2.0...HEAD
[3.2.0]: https://github.com/aadedavid/software-audit-framework/compare/v3.1.0...v3.2.0
[3.1.0]: https://github.com/aadedavid/software-audit-framework/compare/v3.0.0...v3.1.0
[3.0.0]: https://github.com/aadedavid/software-audit-framework/compare/v2.0.0...v3.0.0
[2.0.0]: https://github.com/aadedavid/software-audit-framework/compare/v1.0.0...v2.0.0
[1.0.0]: https://github.com/aadedavid/software-audit-framework/releases/tag/v1.0.0
