"""
acceptance-gates.py
SAF template for executable acceptance criteria.

Pattern: model your acceptance criteria as data, not prose. A gate is a
dictionary with a metric name, an operator, a threshold, and metadata. The
evaluate() function returns a list of GateResult objects that downstream
pipelines and CI scripts can act on without rephrasing prose.

Why: prose acceptance criteria drift from code. Data acceptance criteria do
not. Changing a threshold is a one-line diff, not a documentation update
followed by a code update followed by a documentation update that gets
forgotten.

Usage:
  python acceptance-gates.py            # runs with built-in sample results
  python acceptance-gates.py --strict   # exit 1 if any WARN is present

Adapt the GATES list and the measured dict in __main__ to your system.
"""

import sys
import operator as op
from dataclasses import dataclass, field
from enum import Enum
from typing import Sequence


# ---------------------------------------------------------------------------
# 1. Gate definitions
#    Each gate is a plain dict so it is easy to serialize (JSON, YAML, etc.)
#    and to load from an external config file if needed.
#
#    Fields:
#      id          - unique identifier, used in CI output and alerts
#      metric      - key into the results dict produced by your measurement
#                    harness (test runner, benchmark script, monitoring query)
#      operator    - one of: "<=", ">=", "<", ">", "==", "!="
#      threshold   - numeric threshold (float or int)
#      type        - "abs" (compare metric directly) or
#                    "delta_vs_baseline" (compare metric - baseline)
#      severity    - "critical" (blocks deploy), "warning" (alerts only)
#      description - human-readable label shown in CI output
# ---------------------------------------------------------------------------

GATES: list[dict] = [
    # --- Absolute threshold gates ---
    {
        "id": "G-001",
        "metric": "error_rate_percent",
        "operator": "<=",
        "threshold": 1.0,
        "type": "abs",
        "severity": "critical",
        "description": "HTTP error rate (4xx + 5xx) must not exceed 1% of requests",
    },
    {
        "id": "G-002",
        "metric": "test_suite_pass_rate_percent",
        "operator": ">=",
        "threshold": 100.0,
        "type": "abs",
        "severity": "critical",
        "description": "All automated tests must pass (100% pass rate required)",
    },
    {
        "id": "G-003",
        "metric": "code_coverage_percent",
        "operator": ">=",
        "threshold": 80.0,
        "type": "abs",
        "severity": "warning",
        "description": "Line coverage must be at least 80%; below this is a warning",
    },
    # --- Percentile / latency gate ---
    {
        "id": "G-004",
        "metric": "api_latency_p95_ms",
        "operator": "<=",
        "threshold": 500.0,
        "type": "abs",
        "severity": "critical",
        "description": "p95 API response latency must not exceed 500ms",
    },
    # --- Delta vs baseline gate ---
    # For this gate, pass a 'baseline' key alongside 'metric' in your results.
    # The evaluate() function computes (results[metric] - results[baseline])
    # and compares against the threshold.
    # Example: model MAE must not regress by more than 5% vs the current prod model.
    {
        "id": "G-005",
        "metric": "model_mae",
        "operator": "<=",
        "threshold": 0.05,
        "type": "delta_vs_baseline",
        "baseline_metric": "model_mae_baseline",
        "severity": "critical",
        "description": "Model MAE must not regress by more than 0.05 vs baseline",
    },
    # --- Count threshold gate ---
    {
        "id": "G-006",
        "metric": "open_critical_vulnerabilities",
        "operator": "==",
        "threshold": 0,
        "type": "abs",
        "severity": "critical",
        "description": "Zero open critical-severity CVEs allowed at deploy time",
    },
]


# ---------------------------------------------------------------------------
# 2. Result types
# ---------------------------------------------------------------------------

class Verdict(Enum):
    PASS = "pass"
    FAIL = "fail"
    WARN = "warn"


@dataclass
class GateResult:
    gate_id: str
    verdict: Verdict
    actual: float
    threshold: float
    message: str
    severity: str = "critical"


# ---------------------------------------------------------------------------
# 3. Evaluation engine
# ---------------------------------------------------------------------------

_OPERATORS = {
    "<=": op.le,
    ">=": op.ge,
    "<": op.lt,
    ">": op.gt,
    "==": op.eq,
    "!=": op.ne,
}


def evaluate(gates: Sequence[dict], results: dict[str, float]) -> list[GateResult]:
    """
    Run every gate against actual measured results.

    Args:
        gates:   List of gate definition dicts (see GATES above).
        results: Dict mapping metric names to measured float values.
                 For delta_vs_baseline gates, include both the metric key
                 and the baseline_metric key.

    Returns:
        List of GateResult, one per gate, in the same order as gates.
        Gates whose metric is missing from results are reported as FAIL.
    """
    gate_results: list[GateResult] = []

    for gate in gates:
        gate_id = gate["id"]
        metric = gate["metric"]
        threshold = gate["threshold"]
        severity = gate.get("severity", "critical")
        description = gate.get("description", "")
        compare = _OPERATORS[gate["operator"]]

        # Metric not present in results - treat as FAIL
        if metric not in results:
            gate_results.append(GateResult(
                gate_id=gate_id,
                verdict=Verdict.FAIL,
                actual=float("nan"),
                threshold=threshold,
                message=f"Metric '{metric}' not found in results. Gate cannot be evaluated.",
                severity=severity,
            ))
            continue

        # Compute actual value
        if gate.get("type") == "delta_vs_baseline":
            baseline_metric = gate.get("baseline_metric", metric + "_baseline")
            if baseline_metric not in results:
                gate_results.append(GateResult(
                    gate_id=gate_id,
                    verdict=Verdict.FAIL,
                    actual=float("nan"),
                    threshold=threshold,
                    message=f"Baseline metric '{baseline_metric}' not found in results.",
                    severity=severity,
                ))
                continue
            actual = results[metric] - results[baseline_metric]
        else:
            actual = results[metric]

        # Evaluate the gate
        passed = compare(actual, threshold)
        if passed:
            verdict = Verdict.PASS
            message = f"{description} | actual={actual:.4f} {gate['operator']} threshold={threshold:.4f} [PASS]"
        elif severity == "warning":
            verdict = Verdict.WARN
            message = f"{description} | actual={actual:.4f} not {gate['operator']} threshold={threshold:.4f} [WARN]"
        else:
            verdict = Verdict.FAIL
            message = f"{description} | actual={actual:.4f} not {gate['operator']} threshold={threshold:.4f} [FAIL]"

        gate_results.append(GateResult(
            gate_id=gate_id,
            verdict=verdict,
            actual=actual,
            threshold=threshold,
            message=message,
            severity=severity,
        ))

    return gate_results


# ---------------------------------------------------------------------------
# 4. CLI entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    # Replace this dict with values from your measurement harness.
    # In practice, load from JSON: json.load(open("results.json"))
    measured: dict[str, float] = {
        "error_rate_percent": 0.4,
        "test_suite_pass_rate_percent": 100.0,
        "code_coverage_percent": 83.2,
        "api_latency_p95_ms": 312.0,
        "model_mae": 0.812,
        "model_mae_baseline": 0.800,    # delta = 0.012, threshold = 0.05 -> PASS
        "open_critical_vulnerabilities": 0,
    }

    strict = "--strict" in sys.argv
    outcomes = evaluate(GATES, measured)

    print("\nAcceptance gates evaluation")
    print("=" * 60)
    for result in outcomes:
        print(f"[{result.verdict.value.upper():4s}] {result.gate_id}: {result.message}")
    print("=" * 60)

    fails = [r for r in outcomes if r.verdict == Verdict.FAIL]
    warns = [r for r in outcomes if r.verdict == Verdict.WARN]

    print(f"\nSummary: {len(outcomes)} gates, "
          f"{len(outcomes) - len(fails) - len(warns)} passed, "
          f"{len(warns)} warnings, {len(fails)} failures.")

    if fails:
        print(f"\nFAIL: {len(fails)} critical gate(s) did not pass. Blocking deploy.")
        sys.exit(1)
    elif warns and strict:
        print(f"\nWARN (strict mode): {len(warns)} warning gate(s) did not pass.")
        sys.exit(1)
    else:
        print("\nAll critical gates passed.")
        sys.exit(0)
