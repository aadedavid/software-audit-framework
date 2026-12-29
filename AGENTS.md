# Software Audit Framework: agent instructions

An open framework for auditing software with AI agents: skills, templates and a scoring rubric. Everything an agent needs is in this repo.

## Working rules (every task, session and subagent, any LLM)
1. **Context before action:** read this file and the docs it points to for the area you touch. Read schemas, contracts and numbers at the source, never from memory.
2. **Additive and reversible:** add instead of rewriting. Nothing destructive without an explicit request from the maintainer.
3. **Traceability:** before changing a template, skill or path, find who uses it (`git grep -n <name>`). A path change updates `skills/`, `bootstrap/`, `INSTALL.md` and `README.md` in the same commit.
4. **Model by tier:** work on a mid-tier model. Move up one tier after two failed attempts at the same problem, and say so. Never name a model version.
5. **Done means proven:** run the checks below and show the output. Without proof, write "NOT VERIFIED" and stop.
6. **Mistakes become practice:** a correction that repeats three times becomes a rule here, a test or a script.
7. **Fact or assumption:** mark [FACT] with its source, or [ASSUMPTION] with the check that is missing.
8. **Delegation inherits these rules:** every subagent brief points to this section and states the tier.

## Map
- `skills/`: one folder per audit, plus the orchestrator `sw-quality-assessment`.
- `templates/` and `docs/0*.md`: what `bootstrap/init-saf.sh` copies into `docs/auditorias/` of the audited project.
- `examples/`: case studies. Follow the redaction checklist in `examples/README.md`. Never publish an open vulnerability.

## Checks
```bash
bash -n bootstrap/init-saf.sh && bash -n bootstrap/install-skills.sh
T=$(mktemp -d) && bash bootstrap/init-saf.sh "$T" && test -f "$T/docs/auditorias/templates/security.md" && echo OK
```
