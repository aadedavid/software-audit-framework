# Contributing to SAF

Thanks for your interest. This guide describes how to contribute to the Software Audit Framework.

## Ways to contribute

### 1. Report a problem

Open an issue using the bug report template in `.github/ISSUE_TEMPLATE/`. Include:

- Clear title (e.g., "Template `security.md` line 47 inconsistent with ASVS 5.0")
- Context (what you were trying to do)
- Expected vs observed
- SAF version (commit hash or tag)

### 2. Suggest an improvement

Before opening a large PR, open a discussion issue first using the feature request template. Small fixes (typos, wording) can go directly to a PR.

### 3. Submit a PR

```bash
git clone https://github.com/aadedavid/software-audit-framework.git
cd software-audit-framework
git checkout -b feat/my-improvement
# ... edit ...
git commit -m "feat: clear description"
git push origin feat/my-improvement
# open PR against main
```

PRs must:
- Use conventional commits (`feat:`, `fix:`, `docs:`, `refactor:`, `chore:`)
- Reference an issue when applicable
- Update `CHANGELOG.md` under the `[Unreleased]` section
- Pass the redaction checklist if contributing case studies under `examples/`

## Areas where help is needed

### High priority

- Translation of templates to additional languages (Spanish, French, Mandarin, Hindi)
- Auto-collection scripts per language stack:
  - `scripts/collect-node.sh` (Next.js, Express, NestJS, Bun)
  - `scripts/collect-python.sh` (Django, FastAPI, Flask)
  - `scripts/collect-go.sh`, `scripts/collect-rust.sh`, `scripts/collect-java.sh`
- Case studies in additional stacks (Ruby on Rails, .NET, PHP, Elixir)
- Anonymized real audits as new entries in `examples/`
- Comparisons with similar frameworks (CMMI, COBIT, ITIL, NIST CSF)

### Medium priority

- Detailed rubrics per completeness sub-dimension
- Online Maturity Score calculator
- VS Code or JetBrains plugin
- CI integration (GitHub Action, GitLab CI, CircleCI)
- Reference adapters consuming output from external tools (Semgrep, OpenSSF Scorecard, Lighthouse, npm audit)

### Lower priority

- Web dashboard for `metrics.jsonl` history visualization
- Multi-format export (PDF, HTML standalone, slide deck)

## Writing style

### Technical documentation

- English (project default for v3.x onwards)
- Sentence case in titles: "How to measure performance" not "How To Measure Performance"
- No em-dashes (—) in prose. Use a comma or simple hyphen.
- No emojis in publishable technical content
- Foreign-borrowed concepts in italics on first use: *latency budget*, *circuit breaker*, *runbook*
- Hyphens for number ranges (0-100, not 0–100)

### Templates

- Evidence-based: every finding traces to evidence (`E-NNN` reference in `02-evidence-catalog.md`)
- Weights declared explicitly: if you change a weight, justify in the PR description
- Concrete rubrics: do not write "good documentation". Write "executable quickstart that works on a clean clone in under 5 minutes".

### Case studies (`examples/`)

When contributing a case study from your own audit, follow the redaction checklist in `examples/README.md`. Minimum:
- No file paths from the audited system
- No code snippets
- No vulnerability specifics (only aggregate counts by severity per axis)
- No credentials, API keys, or environment variable values
- No vendor service names that could enable targeted attacks
- System owner approval before publishing

## Release process

1. PRs merge to `main`
2. Tagged releases follow semver (`v3.1.0`, `v3.2.0`, etc.)
3. `CHANGELOG.md` updated in each PR under `[Unreleased]`
4. Maintainer cuts a release when a meaningful set of changes accumulates, or on roadmap milestones (H1, H2, H3)
5. GitHub Releases page populated from tag annotations

## Discussion forum

Use GitHub Discussions for:
- Open-ended questions about how to apply SAF to your project
- Sharing audit results (with redaction)
- Proposing new archetype profiles or weight overrides
- Coordinating around large changes before opening a PR

## Maintainers

- @aadedavid (creator)

## Code of conduct

All participation is governed by `CODE_OF_CONDUCT.md` (Contributor Covenant 2.1). Technical critique is welcome; personal attacks are not.

## License

Contributions are licensed under MIT (see `LICENSE`).
