# Release notes (drafts for GitHub Releases UI)

These are pre-written release notes to paste into the GitHub Releases page when promoting a tag to a Release. Tags `v3.1.0` and `v3.2.0` already exist on origin; the Releases page is empty until the maintainer creates a release entry from each tag.

## Apply via UI

1. Go to https://github.com/aadedavid/software-audit-framework/releases/new
2. Choose the tag (e.g., `v3.1.0`)
3. Title: copy from the section below
4. Body: copy the markdown from the section below
5. Mark as latest if it is the most recent
6. Publish

## Or apply via CLI (requires admin scope on the token)

```bash
gh release create v3.1.0 --title "v3.1.0 initial public release" --notes-file <(cat docs/_internal/release-notes.md | sed -n '/^## v3.1.0/,/^## v/p' | head -n -1)
gh release create v3.2.0 --title "v3.2.0 first two public case studies" --notes-file <(cat docs/_internal/release-notes.md | sed -n '/^## v3.2.0/,/^## v/p')
```

---

## v3.1.0 release body

### What is in this release

The Software Audit Framework opens to the public.

- Tagline: **Scanners find issues. SAF explains readiness.**
- 7 audit skills: `audit-quality`, `audit-complexity`, `audit-security`, `audit-performance`, `audit-scalability`, `audit-mobile`, `audit-completeness`, plus master orchestrator `sw-quality-assessment`
- 11 templates and 3 framework documents in English
- `bootstrap/init-saf.sh` to scaffold SAF in any repo
- README documents the v4 vision: 12-axis SAF 360 Score, 6 archetype profiles, decision-support disclaimer, three co-equal outputs, SAF Lite plan
- Code of Conduct (Contributor Covenant 2.1) and responsible disclosure policy

### Roadmap

- v4.0 (H2, May to July 2026): formal 12-axis SAF 360 Score, 3 new audit skills (spec alignment, operational readiness, delivery devex), CLI `npx saf audit --profile`, Risk Register output, archetype weight tables, second public case study
- v4.1 to 4.2 (H3, July to October 2026): SAF Lite for indie founders, audit-oss-readiness, audit-ai-readiness, 3-4 reference adapters (Semgrep, OpenSSF Scorecard, Lighthouse, npm audit)

See `CHANGELOG.md` for the full roadmap.

### Quickstart

```bash
git clone https://github.com/aadedavid/software-audit-framework.git
cd software-audit-framework
bash bootstrap/init-saf.sh /path/to/your/project
```

Then invoke the master orchestrator from Claude Code: `/sw-quality-assessment`.

---

## v3.2.0 release body

### What is in this release

First two public case studies under `examples/`, demonstrating SAF audits on real AI-native systems. Both follow strict redaction policy: no file paths, no code, no vulnerability specifics, no vendor names, no credentials.

#### Case study 1: ai-builder-os (47 of 100, Beta tier)

Agentic system for idea-to-deploy automation. Highlights the production-hardened agent loop versus operational hygiene gap pattern. 27 findings across 6 axes (mobile excluded as not applicable).

[`examples/ai-builder-os-2026-04/`](https://github.com/aadedavid/software-audit-framework/tree/main/examples/ai-builder-os-2026-04)

#### Case study 2: atlas-nexus (38.6 of 100, Beta tier)

AI-native personal knowledge platform with multi-stage LLM processing (enrichment, ranking, synthesis, insights). Surfaces AI-specific risks (prompt injection, unbounded LLM cost) that traditional security frameworks do not cover. 25 findings.

[`examples/atlas-nexus-2026-04/`](https://github.com/aadedavid/software-audit-framework/tree/main/examples/atlas-nexus-2026-04)

### What each case study contains

7 deliverables per case study:
- `README.md`: project vision, tech stack, top-line score, method statement
- `executive-summary.md`: 2-page narrative with top 5 strengths and top 5 risks
- `per-axis-scores.md`: 6 to 7 axes with score, paraphrased rationale, confidence level
- `heatmap.md`: axis-by-severity matrix
- `findings-summary.md`: aggregate counts and top 5 finding categories
- `action-plan.md`: 3 horizons (0-4 weeks, 1-3 months, 3-12 months) in categories
- `audit-method.md`: framework version, date, redaction policy, limitations

### Why these case studies matter

They demonstrate dogfooding (SAF was used to audit two real systems by the framework author) and serve as the public hero examples for the framework launch. Future case studies, community-contributed or anonymized OSS audits, follow the same redaction policy documented in `examples/README.md`.

### What is next

v4.0 (H2, May to July 2026): formal 12-axis SAF 360 Score, 3 new audit skills, CLI, Risk Register output, archetype weight tables. See `CHANGELOG.md`.
