# 01 - Onboarding: how to run an audit from scratch

Practical guide for running the 3 specialized audits plus consolidated deliverables on a new project, or on the same project at a new date.

## Prerequisites

- Read access to the audited project's codebase (read-only is fine).
- Access to production metrics if available (Vercel/GCP/AWS console, DORA metrics).
- Access to Sentry/Datadog/New Relic if available.
- ~1 focused workday for a full cycle.

## Step 1: setup (30 min)

1. Copy `docs/audits/` to the target repo (if this is a new project).
2. Create folder `results/YYYY-MM-DD/{quality,complexity,security,consolidated}/` with today's date.
3. Open `02-evidence-catalog.md` and start logging evidence entries with IDs E-001, E-002, etc.

## Step 2: collect automatable evidence (1-2h)

Run the commands below and save output to `02-evidence-catalog.md`.

### Size + structure

```bash
# Total LOC
cloc --include-ext=ts,tsx,py,sql src/

# Top 20 files by LOC
find src -type f \( -name "*.ts" -o -name "*.tsx" \) | xargs wc -l | sort -rn | head -20

# Files with >800 LOC (refactor candidates)
find src -type f \( -name "*.ts" -o -name "*.tsx" \) -exec wc -l {} + | awk '$1 > 800' | sort -rn
```

### Cyclomatic + cognitive complexity

```bash
# JS/TS: use lizard or sonar-scanner
lizard src --CCN 10 -l javascript -l typescript

# Python (ML sidecar): radon
radon cc -a -s ml/scripts/

# Cognitive (TypeScript): eslint with sonarjs rule
npx eslint --ext .ts,.tsx --no-eslintrc --rulesdir scripts/eslint-rules src/
```

### Tech debt markers

```bash
grep -rE "any|@ts-ignore|@ts-expect-error|eslint-disable|TODO|FIXME|HACK|XXX" src/ | wc -l
grep -rE "console\.(log|error|warn)" src/ | wc -l
```

### Dependency / security scan

```bash
npm audit --json > audit-npm.json
npx trufflehog git file://. --no-update --max-depth=50
npx semgrep --config=auto src/ > semgrep.json
```

### DORA metrics

```bash
# Deploy frequency (last 30 days)
git log --oneline --since="30 days ago" --all --grep="Merge pull request" | wc -l

# Lead time (PR open to merge)
gh pr list --state=merged --limit=20 --json createdAt,mergedAt | \
  jq '.[] | (.mergedAt | fromdate) - (.createdAt | fromdate) | . / 3600' | \
  awk '{s+=$1;n++} END {print s/n " hours average"}'
```

### Tests + CI

```bash
# Test file count
find . -name "*.test.ts" -o -name "*.test.tsx" -o -name "*.spec.ts" | wc -l

# CI workflows
ls .github/workflows/
```

### Performance (Core Web Vitals)

```bash
npx @lhci/cli@latest autorun --collect.url=https://prod-url.com
# LCP p75 target: <2.5s ; INP p75 <200ms ; CLS p75 <0.1
```

## Step 3: quality audit (1-2h)

1. Open `templates/quality.md` and copy it to `results/YYYY-MM-DD/quality/quality-audit.md`.
2. Fill in each of the 8 ISO 25010 characteristics with:
   - Score 0-5
   - 3-5 evidence entries (E-NNN)
   - 2-3 findings with concrete fixes
3. Answer the mandatory questions (end of template).
4. Write findings to `consolidated/findings-matrix.csv` with `audit_type=quality`.
5. Write the action plan in its designated section.

## Step 4: complexity audit (1-2h)

1. Open `templates/complexity.md` and copy it to the day's folder.
2. List the top 10 files by LOC.
3. Count Function Points (simplified IFPUG: EI+EO+EQ+ILF+EIF with average weights 4/5/4/10/7).
4. Classify each dimension (code / functional / architectural / size / temporal) as low/medium/high/very high.
5. Top 3 concrete hotspots (file + reason).
6. Answers to the 5 mandatory questions.
7. Findings in `findings-matrix.csv` with `audit_type=complexity`.

## Step 5: security audit (2-3h)

The most time-consuming step because it requires manual threat modeling.

1. Open `templates/security.md`.
2. **STRIDE per critical component** (auth, session, payment, file upload, admin actions):
   - Spoofing: how is it prevented?
   - Tampering: is integrity guaranteed?
   - Repudiation: is there an audit log?
   - Info disclosure: is sensitive data protected?
   - DoS: is rate limiting in place?
   - Elevation of privilege: layered gates?
3. **OWASP ASVS Level 1 checklist** (minimum):
   - V2 Authentication
   - V3 Session Management
   - V7 Error Handling & Logging
   - V8 Data Protection
   - V9 Communication
   - V14 Configuration
4. **LGPD compliance** (Brazil's General Data Protection Law):
   - Legal basis documented?
   - DPO designated?
   - DSAR (right of access/deletion) implemented?
   - Data retention defined?
5. **Dep scan + secrets scan** already run in Step 2.
6. Findings with severity (CRITICAL/HIGH/MEDIUM/LOW) + optional CVSS in `findings-matrix.csv` with `audit_type=security`.

## Step 6: consolidation (1h)

1. Open `consolidated/findings-matrix.csv` - it should already have findings from the previous 3 steps.
2. Calculate `priority_score` for each row (formula in `00-meta-framework.md`).
3. Fill in `consolidated/executive-summary.md` (C-level, 1-2 pages).
4. Generate `consolidated/heatmap.md` (mermaid or ASCII).
5. Fill in `consolidated/action-plan.md` divided into short/medium/long term based on priority_score.
6. Immutable snapshot: copy everything from `consolidated/` to `results/YYYY-MM-DD/consolidated/`.

## Step 7: presentation (30 min)

1. Open the executive summary in a meeting with stakeholders.
2. Highlight top 5 risks + top 5 immediate actions.
3. Agree on owners and SLA for P0 items.
4. Create issues in the tracker (Jira/Linear/GitHub) pointing to findings in the matrix.

## Step 8: temporal tracking (5 min)

1. Log key metrics to `history/metrics.jsonl` (one JSON line per run).
2. On the next audit, run a diff against the previous line - metrics can only stabilize or improve.

## Final checklist

Before closing an audit, confirm:

- [ ] `02-evidence-catalog.md` has all referenced evidence entries
- [ ] Each finding references at least 1 evidence entry
- [ ] `findings-matrix.csv` has priority_score calculated for all rows
- [ ] No finding is missing a `fix_summary`
- [ ] `executive-summary.md` is 2 pages or fewer
- [ ] Snapshot in `results/YYYY-MM-DD/` is identical to `consolidated/` at that moment
- [ ] New line added to `history/metrics.jsonl`
- [ ] Issues created in the tracker for the top 10

## Recommended tools

| Area | Open source | Paid/SaaS |
|---|---|---|
| Code complexity | `lizard`, `radon` (py), SonarQube Community | SonarCloud |
| Cognitive complexity | `eslint-plugin-sonarjs` | SonarCloud |
| Dep scan | `npm audit`, `pip-audit`, OSV | Snyk, Dependabot |
| Secrets | `trufflehog`, `gitleaks` | GitGuardian |
| SAST | `semgrep` | Checkmarx, Veracode |
| DAST | OWASP ZAP | Burp Suite |
| UX performance | Lighthouse CI | WebPageTest, Speedcurve |
| A11y | axe-core, pa11y | Deque |
| DORA | `git log` manual | DX, LinearB, Swarmia |
| Observability | OpenTelemetry + Grafana | Datadog, New Relic, Sentry |
