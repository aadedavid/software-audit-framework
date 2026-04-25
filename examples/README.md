# Examples

Real-world case studies demonstrating SAF audits on actual systems. Each case study includes an executive summary, per-axis scores, heatmap, and action plan, with all sensitive details (file paths, vulnerability specifics, credentials, internal routes) redacted.

## Coming in v3.2 / v4 H1

- One open-source case study (anonymized) showing a complete SAF audit run on a small to medium OSS project. Includes scoring rationale, top findings, and a multi-horizon action plan.

## Contributing a case study

If you ran SAF on your own system and want to publish an anonymized case study here, see `CONTRIBUTING.md`. The minimum redaction checklist:

- Replace all file paths with generic equivalents (`src/api/example/route.ts`)
- Strip specific vulnerability details (describe the class of issue, not the exploit)
- Remove all dependency versions, credentials, and internal route names
- Preserve scores, axis breakdowns, and high-level findings
- Get explicit approval from the system owner before publishing

The goal of `examples/` is to demonstrate how to interpret SAF outputs at executive and engineering levels, not to expose any specific system to risk.
