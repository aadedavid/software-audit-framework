---
description: Reusable template library for the SAF (Software Audit Framework). Not directly invocable - it is a resource dependency for the audit skills (/audit-quality, /audit-complexity, /audit-security, /audit-performance, /audit-scalability, /audit-mobile, /sw-quality-assessment). Contains the meta-framework, onboarding guide, evidence catalog, and 7 templates (quality, complexity, security, performance, scalability, mobile, executive summary, heatmap, findings matrix, action plan) used globally across all projects.
user_invocable: false
---

# saf-templates - SAF global library

Shared resource among all `/audit-*` skills and `/sw-quality-assessment`.

## Contents

```
~/.claude/skills/saf-templates/
+-- README.md                    # Framework introduction
+-- 00-meta-framework.md         # Scope, principles, scales, common rubric
+-- 01-onboarding.md             # 8 steps to run from scratch
+-- 02-evidence-catalog.md       # Evidence catalog template
+-- templates/
    +-- qualidade.md             # ISO 25010
    +-- complexidade.md          # McCabe + Cognitive + FP
    +-- seguranca.md             # STRIDE + ASVS + LGPD
    +-- performance.md           # FE + BE + DB
    +-- escalabilidade-reliability-observabilidade.md
    +-- mobile.md                # Web/PWA/native/hybrid
    +-- sumario-executivo.md     # C-level consolidated
    +-- heatmap.md               # Visual dimension x severity
    +-- matriz-achados.csv       # Single filterable source
    +-- plano-de-acao.md         # Short/medium/long action plan
```

## How the skills use this

When a `/audit-*` skill is invoked in a project:

1. **If `docs/auditorias/` does not exist in the project:** copies this library there (bootstrap).
2. **If it already exists:** uses the local templates (they allow per-project customization).
3. Results always go to `<project>/docs/auditorias/resultados/YYYY-MM-DD/`.
4. `historico/metrics.jsonl` stays inside the project for temporal tracking.

## Bootstrap script (used by the skills)

```bash
# Bootstrap: creates docs/auditorias/ in the current project if it does not exist
PROJETO_DIR="$(pwd)"
TARGET="$PROJETO_DIR/docs/auditorias"

if [ ! -d "$TARGET" ]; then
  echo "Bootstrapping SAF at $TARGET..."
  mkdir -p "$TARGET"/{templates,consolidado,adrs,historico,resultados}
  cp -r ~/.claude/skills/saf-templates/*.md "$TARGET/"
  cp -r ~/.claude/skills/saf-templates/templates/* "$TARGET/templates/"

  # ADRs README
  cat > "$TARGET/adrs/README.md" <<'EOF'
# Architecture Decision Records
Chronological log of architectural decisions. See https://adr.github.io for the standard.
EOF

  # History
  touch "$TARGET/historico/metrics.jsonl"

  echo "SAF ready at $TARGET"
else
  echo "SAF already exists at $TARGET"
fi
```

## Updates

When the master template improves (e.g. new ISO 25010 version, new DORA benchmark), update here in `~/.claude/skills/saf-templates/`. Projects that already have `docs/auditorias/` are not affected automatically (project-controlled versioning).

To update an existing project, run:

```bash
# Diff between global template and project
diff -r ~/.claude/skills/saf-templates/templates/ docs/auditorias/templates/

# Copy specific updates with confirmation
cp -i ~/.claude/skills/saf-templates/templates/<file>.md docs/auditorias/templates/
```

## Versioning

- **v1.0 (2026-04-24):** 3 audits (quality + complexity + security)
- **v2.0 (2026-04-24):** +3 audits (performance + scalability/reliability/observability + mobile). Expanded meta-framework.
