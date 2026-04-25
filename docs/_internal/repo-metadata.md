# Repo metadata to apply manually

The personal access token used by automation does not have `admin:repo` scope, so topics and description must be set via the GitHub UI or with an elevated token. Apply once.

## Description

Open-source 360° software audit framework. Scanners find issues. SAF explains readiness. 12 axes, evidence-based, AI-runnable. MIT.

## Homepage

https://github.com/aadedavid/software-audit-framework

## Topics (paste into Settings, About, Topics)

```
audit
audit-framework
code-quality
software-quality
security
devsecops
code-review
production-readiness
maturity-model
claude-code
ai-coding-tools
mcp
code-analysis
owasp
iso-25010
dora-metrics
developer-tools
open-source-tools
technical-debt
software-architecture
```

## Apply via CLI (if token has admin scope)

```bash
gh repo edit aadedavid/software-audit-framework \
  --description "Open-source 360° software audit framework. Scanners find issues. SAF explains readiness. 12 axes, evidence-based, AI-runnable. MIT." \
  --homepage "https://github.com/aadedavid/software-audit-framework" \
  --add-topic audit \
  --add-topic audit-framework \
  --add-topic code-quality \
  --add-topic software-quality \
  --add-topic security \
  --add-topic devsecops \
  --add-topic code-review \
  --add-topic production-readiness \
  --add-topic maturity-model \
  --add-topic claude-code \
  --add-topic ai-coding-tools \
  --add-topic mcp \
  --add-topic code-analysis \
  --add-topic owasp \
  --add-topic iso-25010 \
  --add-topic dora-metrics \
  --add-topic developer-tools \
  --add-topic open-source-tools \
  --add-topic technical-debt \
  --add-topic software-architecture
```

## Apply via UI (no admin token needed)

1. Go to https://github.com/aadedavid/software-audit-framework
2. Click the gear icon next to "About" on the right sidebar
3. Paste the description and homepage above
4. Add the 20 topics one by one (or paste the comma-separated list)
5. Save

## Why these specific topics

- `audit`, `audit-framework`, `code-quality`, `software-quality`: high-volume general search
- `security`, `devsecops`, `owasp`: security audience
- `code-review`, `production-readiness`, `maturity-model`: engineering leadership audience
- `claude-code`, `ai-coding-tools`, `mcp`: AI-native dev tooling search
- `code-analysis`, `iso-25010`, `dora-metrics`: standards-grounded audience
- `developer-tools`, `open-source-tools`, `technical-debt`, `software-architecture`: broad reach

GitHub allows up to 20 topics per repo. This list uses all 20 slots.

## Other settings to enable manually

- Discussions: enable for community Q and A
- Security policy: already at `SECURITY.md`, link will appear automatically
- Code of Conduct: already at `CODE_OF_CONDUCT.md`, link will appear automatically
- Releases: tag v3.1.0 and v3.2.0 already exist, write a Release note for each via GitHub UI to populate the Releases tab
- Discussions categories: General, Ideas, Q and A, Show and tell

## When this is applied

Delete this file or move to `docs/operations/` as historical record.
