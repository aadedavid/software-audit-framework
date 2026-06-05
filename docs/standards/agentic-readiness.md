# Agentic readiness standards

## Purpose

SAF v4 H3 will ship `/audit-ai-readiness` as a standalone skill with 8 sub-dimensions, extending the existing 6-audit framework to cover agentic and LLM-based systems. This document maps the external frameworks that inform each sub-dimension, so contributors and users understand the lineage and can trace every SAF checkpoint back to a primary source. It is not a replacement for those frameworks - it is a navigation aid. Each section below summarizes one framework, highlights its unique contribution, and names which SAF sub-dimension it most directly informs.

---

## External framework summaries

### ARC Framework (Agentic Risk and Capability)

The ARC Framework (https://govtech-responsibleai.github.io/agentic-risk-capability-framework/) is a capability-centric risk taxonomy developed by GovTech Singapore. It organizes 46 identified risks across three capability categories - cognitive, interaction, and operational - and maps them to 88 technical controls via an interactive risk register. An AI assistant called ARCvisor helps practitioners navigate the register. Its unique contribution to the field is structuring risk by the kind of capability an agent possesses rather than by the task it performs: a tool-use risk is classified differently from a memory-persistence risk, even if both manifest in the same workflow. SAF AI-1 (capability risk taxonomy) draws directly from this structure.

### AGENTSAFE

AGENTSAFE (https://arxiv.org/pdf/2512.03180, December 2025) is an academic governance pipeline covering the full lifecycle of agentic systems: Design, Runtime, and Audit phases. It introduces cryptographic provenance for agent actions, semantic telemetry for reasoning traces, dynamic authorization tied to context, anomaly detection during execution, and scenario banks for pre-deployment testing. A defining requirement is replay-from-logs: any agent run must be reproducible from its emitted telemetry. There is no canonical reference implementation yet, but the conceptual architecture is detailed enough to inform tooling. SAF AI-2 (lifecycle governance) and AI-8 (decision audit trail) are both grounded in AGENTSAFE's design, and SAF adds implementation guidance to translate the paper's concepts into actionable checkpoints.

### RAMPART

RAMPART (https://github.com/microsoft/RAMPART) is a pytest-style safety testing framework for AI and agentic systems, released by Microsoft in May 2026 under an open-source license. It supports adversarial test scenarios including prompt injection and tool manipulation, and introduces statistical trial policies: rather than requiring a single safe outcome, RAMPART allows teams to specify that a behavior must be safe in at least N percent of runs across a defined trial budget. This handles the probabilistic nature of LLM outputs honestly rather than pretending a single passing run proves safety. The framework is CI/CD-native, meaning safety becomes a first-class test gate rather than a post-deployment survey. SAF AI-3 (safety-as-code with statistical trials) is directly derived from this model.

### DeepEval

DeepEval (https://github.com/confident-ai/deepeval) is an open-source evaluation framework released under Apache 2.0 by Confident AI. It provides over 50 metrics for LLM and agent outputs, including faithfulness, hallucination rate, contextual relevance, bias, and toxicity. It includes RAG-specific evaluation pipelines, agent execution tracing, and integrations with more than 20 platforms. Like RAMPART, it surfaces as pytest-compatible test cases, so evaluation results appear in the same CI reports as unit tests. The key contribution is pass/fail signals integrated into the developer workflow rather than isolated evaluation surveys produced outside the shipping cycle. SAF AI-5 (eval observability) references DeepEval's metric taxonomy, though the SAF recommendation remains vendor-neutral.

### Stanford HELM (Holistic Evaluation of Language Models)

Stanford HELM (https://github.com/stanford-crfm/helm) is a model-level benchmark covering 7 evaluation dimensions: accuracy, calibration, robustness, fairness, bias, toxicity, and efficiency. It runs across 16 core scenarios and produces a transparent web leaderboard that makes trade-offs explicit rather than collapsing everything to a single score. Multimodal extensions exist as VHELM (vision) and HEIM (images). HELM's unique contribution is the holistic framing: accuracy alone is insufficient, and the framework forces practitioners to confront which dimensions they are sacrificing for which others. SAF uses HELM's dimensional structure as reference vocabulary for AI-4 (prompt injection and adversarial robustness) and AI-6 (model cards and provenance), particularly where calibration and robustness overlap.

### Langfuse and Braintrust (LLM observability)

Langfuse (https://langfuse.com/) and Braintrust (https://www.braintrust.dev/) are the two leading open platforms for production observability of LLM and agent systems. Both provide full trace capture of LLM calls, prompt versioning, and cost tracking at the per-request level. Braintrust adds a one-click workflow to convert a production trace into an evaluation dataset, creating a direct path from observed failure to regression test. Langfuse is fully open-source and self-hostable; Braintrust is a commercial platform with open evaluation primitives. Their shared contribution is semantic observability, capturing what the model reasoned and decided rather than only the infrastructure metrics a conventional APM tool would surface. SAF AI-5 (eval observability, trace to dataset) recommends this pattern without prescribing either vendor.

### Every Eval Ever

Every Eval Ever (https://evalevalai.com/projects/every-eval-ever/) is a project by the EvalEval Coalition that provides a unified evaluation metadata schema and interchange format. It includes converters from HELM, Inspect, and lm-eval-harness, allowing cross-framework comparison on a common baseline. Its unique contribution is solving the apples-to-apples problem: published evaluation results from different frameworks use incompatible schemas, making comparison misleading. SAF references the Every Eval Ever interchange format as the recommended output structure when an audit produces model-level evaluation artifacts, keeping findings portable across toolchains.

### NIST AI Risk Management Framework (governance umbrella)

NIST AI RMF (https://www.nist.gov/itl/ai-risk-management-framework) provides the governance policy layer that SAF aligns with at the organizational level. Its four functions - Govern, Map, Measure, Manage - frame how institutions should structure AI risk programs. SAF does not duplicate NIST AI RMF controls; instead, SAF AI-6 (model cards, AI SBOM, provenance) maps its evidence requirements to the RMF's Measure and Manage functions, and SAF AI-2 lifecycle governance acknowledges the RMF's Govern function as the upstream organizational context in which a SAF audit operates.

---

## Mapping to `/audit-ai-readiness` sub-dimensions

| `/audit-ai-readiness` dimension | Primary framework reference | What SAF adds beyond the reference |
|---|---|---|
| AI-1 Capability risk taxonomy | ARC Framework | Cross-references with SAF security axis to avoid duplication with existing STRIDE controls |
| AI-2 Lifecycle governance Design to Audit | AGENTSAFE | Concrete implementation guidance and evidence requirements, not just paper-level concepts |
| AI-3 Safety-as-code with statistical trials | RAMPART | Integrated as one sub-dimension within a broader system audit rather than a standalone test harness |
| AI-4 Prompt injection and adversarial robustness | OWASP LLM Top 10 + AgentDojo | Treated as part of agent posture and cross-referenced with SAF security axis, not a standalone checklist |
| AI-5 Eval observability, trace to dataset | Langfuse, Braintrust, DeepEval | Vendor-neutral pattern recommendation with minimum evidence requirements, avoiding lock-in |
| AI-6 Model cards, AI SBOM, provenance | NIST AI RMF + HELM calibration | Integrated with OSS readiness axis where software supply chain controls overlap |
| AI-7 Cost and resource governance | (SAF original, no external framework covers this) | LLM unit economics, token budget governance, and cost-per-decision tracking are original SAF axes |
| AI-8 Decision audit trail | AGENTSAFE provenance pattern | Practical replay-from-logs requirement with E-NNN evidence catalog entries for traceability |

---

## What SAF adds that no individual framework covers

- **Unified 12-axis rubric.** Individual frameworks cover one domain each. SAF crosses AI readiness with security, performance, scalability, quality, complexity, and mobile dimensions in a single structured audit, surfacing interactions that per-domain tools miss (for example, a telemetry gap that is simultaneously an observability finding and a security finding).
- **AI-runnable end-to-end.** The `/audit-ai-readiness` skill is designed to be executed by a Claude agent or any capable LLM, with structured evidence collection and machine-readable output. None of the referenced frameworks are designed for agent execution.
- **Evidence-based with stable identifiers.** Every SAF finding references a numbered evidence entry (E-NNN) with a file path and line number or an executed command. This makes findings reproducible and diffable across audit runs.
- **Archetype-aware weighting.** SAF adjusts sub-dimension weights based on the system archetype (chatbot, autonomous agent, retrieval-augmented system, pipeline orchestrator). A weight appropriate for a customer-facing chatbot may be wrong for a background batch agent.
- **MIT open-source, no lock-in.** SAF carries no vendor, government, or institutional dependency. The ARC Framework is GovTech Singapore IP, RAMPART is Microsoft, and NIST AI RMF is a US government document. SAF synthesizes from all of them without inheriting any of their governance constraints.

---

## Reading order for contributors

Contributors implementing a new checkpoint or extending an existing sub-dimension should read the source frameworks in this order:

1. **ARC Framework** - start here to establish the capability risk vocabulary. The 46-risk taxonomy and 88-control register provide the classification language used throughout AI-1 through AI-4.
2. **RAMPART** - second, to understand what safety-as-code looks like in practice. The statistical trial policy model is the clearest existing answer to "how do you test an LLM deterministically?"
3. **AGENTSAFE** - third, for the full lifecycle picture and the replay-from-logs requirement that anchors AI-2 and AI-8.
4. **DeepEval** - fourth, to see how evaluation metrics surface in a CI workflow. Use it alongside the Every Eval Ever schema to understand the output format SAF targets.
5. **HELM + NIST AI RMF** - last, as the standards-level anchors for model card requirements (AI-6) and the organizational governance context (AI-2 upstream).

For questions about implementation of a specific sub-dimension, consult the SAF evidence catalog (`docs/02-evidence-catalog.md`) first - the E-NNN entries for AI dimensions will reference the applicable framework sections directly.
