# Installation guide

SAF (Software Audit Framework) is a Claude Code skill bundle. This guide installs the 10 audit skills to your local `~/.claude/skills/` and scaffolds the SAF directory structure inside your target project.

## Prerequisites

- [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) installed and authenticated
- A target project repository (any language; tested with Next.js, Python, Go)
- bash 4.0+ (macOS, Linux, WSL on Windows)
- git

## Quick install (recommended)

```bash
# 1. Clone the framework
git clone https://github.com/aadedavid/software-audit-framework.git
cd software-audit-framework

# 2. Install the 10 audit skills to ~/.claude/skills/
bash bootstrap/install-skills.sh

# 3. Verify installation
ls ~/.claude/skills | grep -E "audit-|sw-quality-assessment|saf-templates"

# 4. Initialize SAF structure in your target project
bash bootstrap/init-saf.sh /path/to/your/project
```

Then open your project in Claude Code and run:

```
/sw-quality-assessment
```

Or invoke any individual audit:

```
/audit-quality
/audit-security
/audit-traceability
```

## What gets installed

### The 10 skills (copied to `~/.claude/skills/`)

| Skill | Purpose | When to invoke |
|---|---|---|
| `sw-quality-assessment` | Master orchestrator - runs all 6-7 audits in parallel and consolidates | "audit my whole system" |
| `audit-quality` | ISO/IEC 25010 + WCAG 2.2 AA + Core Web Vitals + DORA + SPACE | "audit quality" |
| `audit-complexity` | McCabe + Cognitive + Function Points (IFPUG) + 3 lenses | "audit complexity" |
| `audit-security` | OWASP ASVS 5.0 + STRIDE + LGPD/GDPR + dep/secrets scan | "audit security" |
| `audit-performance` | Core Web Vitals + latency budget + query plans (FE + BE + DB) | "audit performance" |
| `audit-scalability` | SLO/SLI + error budget + chaos + three pillars + DORA | "audit scalability" |
| `audit-mobile` | 4 paradigms (responsive / PWA / native / hybrid) + OWASP MASVS | "audit mobile" |
| `audit-completeness` | Maturity score 0-100% explainable across 18 dimensions | "audit completeness" |
| `audit-traceability` | Spec recovery from code, FE to BE contract gap detection | "audit traceability" |
| `saf-templates` | Resource library (templates and meta-framework docs, not user-invocable) | (auto-loaded) |

### The SAF structure (created in your project)

`bootstrap/init-saf.sh` creates the following layout inside your target project:

```
your-project/
├── docs/auditorias/
│   ├── 00-meta-framework.md
│   ├── 01-onboarding.md
│   ├── 02-evidence-catalog.md
│   ├── templates/
│   │   ├── code-quality.md
│   │   └── ...
│   ├── consolidado/        (consolidated reports land here)
│   ├── adrs/               (architecture decision records)
│   ├── historico/
│   │   └── metrics.jsonl   (time-series of audit scores)
│   └── resultados/         (per-run audit outputs)
```

## Manual install (step by step)

If you prefer to install skills one at a time or inspect each manifest before copying:

```bash
# Clone the framework anywhere (does not need to live near your project)
git clone https://github.com/aadedavid/software-audit-framework.git ~/saf

# Create the target directory
mkdir -p ~/.claude/skills

# Copy each skill manifest you want
mkdir -p ~/.claude/skills/audit-quality
cp ~/saf/skills/audit-quality/SKILL.md ~/.claude/skills/audit-quality/

# Repeat for each skill:
# audit-complexity, audit-security, audit-performance,
# audit-scalability, audit-mobile, audit-completeness,
# audit-traceability, sw-quality-assessment, saf-templates

# Initialize SAF in your target project
bash ~/saf/bootstrap/init-saf.sh /path/to/your/project
```

## Verifying installation

In Claude Code, run `/help`. You should see the SAF skills listed. Also try:

```
/sw-quality-assessment
```

If Claude Code does not recognize the skill, check:

1. `ls ~/.claude/skills/sw-quality-assessment/SKILL.md` exists
2. The `SKILL.md` has valid YAML frontmatter (block opens and closes with `---`)
3. Restart Claude Code - some installations require a reload to pick up new skills

## Updating

To pull the latest skills:

```bash
cd software-audit-framework
git pull
bash bootstrap/install-skills.sh --force   # overwrites existing skill folders
```

The `--force` flag is required because the script will not overwrite existing skill folders by default.

## Uninstalling

```bash
# Remove the 10 SAF skills
for skill in audit-quality audit-complexity audit-security audit-performance \
             audit-scalability audit-mobile audit-completeness audit-traceability \
             sw-quality-assessment saf-templates; do
  rm -rf ~/.claude/skills/$skill
done

# Optionally remove SAF scaffolding from your project
rm -rf /path/to/your/project/docs/auditorias
```

## Troubleshooting

### "Skill not found" in Claude Code

- Run `ls ~/.claude/skills/sw-quality-assessment/SKILL.md`. If missing, re-run the install script.
- Check that the `SKILL.md` frontmatter starts with `---` and ends with `---`.
- Restart Claude Code.

### `bootstrap/init-saf.sh` reports "SAF already exists"

The script protects against overwriting an existing `docs/auditorias/` folder. If you want to refresh: back up the folder, delete it, then re-run the script.

### Permission denied on the scripts

```bash
chmod +x bootstrap/install-skills.sh bootstrap/init-saf.sh
```

### Skills work but findings are not saved

Audits write to `docs/auditorias/resultados/` and append to `docs/auditorias/historico/metrics.jsonl` inside your project. Check that these folders exist by re-running `init-saf.sh`.

### The `--force` flag has no effect

Make sure you are passing the flag after the script name:

```bash
bash bootstrap/install-skills.sh --force
```

Not before it.

## Next steps

- Read [docs/00-meta-framework.md](docs/00-meta-framework.md) for the rubric: 0-5 scale, `priority_score` formula, and evidence catalog format
- Read [docs/01-onboarding.md](docs/01-onboarding.md) for the 8-step audit workflow
- Browse [examples/](examples/) for two real case studies (ai-builder-os 47/100 Beta, atlas-nexus 38.6/100 Beta)
- See [CHANGELOG.md](CHANGELOG.md) for the v4 roadmap
