# Examples

Real-world case studies demonstrating SAF audits on actual systems. Each case study includes an executive summary, per-axis scores, heatmap, and action plan, with all sensitive details (file paths, vulnerability specifics, credentials, internal routes) redacted.

## Case studies

- [AI Builder OS (April 2026)](ai-builder-os-2026-04/README.md): 47/100, Beta tier.
- [Atlas Nexus (April 2026)](atlas-nexus-2026-04/README.md): 38.6/100, Beta tier.

## Contributing a case study

If you ran SAF on your own system and want to publish an anonymized case study here, see `CONTRIBUTING.md`. The minimum redaction checklist:

- Replace all file paths with generic equivalents (`src/api/example/route.ts`)
- Strip specific vulnerability details (describe the class of issue, not the exploit)
- Remove all dependency versions, credentials, and internal route names
- Preserve scores, axis breakdowns, and high-level findings
- Get explicit approval from the system owner before publishing

The goal of `examples/` is to demonstrate how to interpret SAF outputs at executive and engineering levels, not to expose any specific system to risk.
