# Traceability matrix

A traceability matrix is a living document that maps every significant artifact in a software system - features, API endpoints, database objects, background jobs, use cases, and external integrations - to its specification, implementation, and test coverage. Its purpose is to make it impossible to ship an untested or unspecified change without the gap being visible. When maintained properly, it turns the question "does this code satisfy any documented requirement?" from a manual investigation into a one-second lookup.

This template follows the SAF (Software Audit Framework) convention: requirements flow downward (spec to code to test), and verification flows upward (test result confirms spec is satisfied). The matrix is the connective tissue between those layers.

---

## How to use this template

1. Copy this file into your project at `docs/traceability-matrix.md`.
2. Replace the example rows with real entries for your system.
3. Update the matrix every time a significant item is added, changed, or removed.
4. Optionally run the automation script (see below) to detect items present in code but absent from the matrix.

The goal is not bureaucratic completeness - it is traceability for the items that matter most: user-facing features, API contracts, critical database objects, and anything with compliance or security significance.

---

## Schema

Each row in the matrix has the following columns:

| Column | Description |
|---|---|
| **ID** | Unique identifier. Use a prefix that signals item type: `F-` for feature, `API-` for endpoint, `DB-` for database object, `JOB-` for background job, `UC-` for use case, `INT-` for external integration. |
| **Name** | Short human-readable label. |
| **Type** | One of: Feature, API endpoint, Database object, Background job, Use case, External integration. |
| **Spec link** | Link or path to the specification document, story, or ADR that defines this item. |
| **Code location** | File path(s) or module(s) that implement this item. Use relative paths from the project root. |
| **Test location** | File path(s) containing automated tests that verify this item. |
| **Status** | One of: Implemented + Verified, Implemented + Unverified, Planned, Deprecated. |
| **Last verified** | ISO date (YYYY-MM-DD) when a human last confirmed that spec, code, and test are in sync. |

---

## Example entries

| ID | Name | Type | Spec link | Code location | Test location | Status | Last verified |
|---|---|---|---|---|---|---|---|
| F-001 | User registration | Feature | docs/specs/auth.md#registration | src/features/auth/register.ts | tests/features/auth/register.test.ts | Implemented + Verified | 2025-11-01 |
| F-002 | Bulk import via CSV | Feature | docs/specs/import.md | src/features/import/csv-importer.ts | tests/features/import/csv-importer.test.ts | Implemented + Unverified | 2025-10-15 |
| API-001 | POST /users | API endpoint | docs/api/openapi.yaml#/paths/~1users | src/api/routes/users.ts | tests/api/users.test.ts | Implemented + Verified | 2025-11-03 |
| API-002 | GET /reports/:id | API endpoint | docs/api/openapi.yaml#/paths/~1reports | src/api/routes/reports.ts | tests/api/reports.test.ts | Implemented + Verified | 2025-11-03 |
| DB-001 | users table | Database object | docs/data-model.md#users | db/migrations/001_create_users.sql | tests/db/schema.test.ts | Implemented + Verified | 2025-11-01 |
| DB-002 | audit_log table | Database object | docs/data-model.md#audit-log | db/migrations/008_create_audit_log.sql | tests/db/audit-log.test.ts | Implemented + Verified | 2025-10-28 |
| DB-003 | reports_materialized_view | Database object | docs/data-model.md#reports-view | db/migrations/015_reports_view.sql | tests/db/reports-view.test.ts | Implemented + Unverified | 2025-09-12 |
| JOB-001 | Nightly report aggregation | Background job | docs/specs/reporting.md#aggregation | src/jobs/aggregate-reports.ts | tests/jobs/aggregate-reports.test.ts | Implemented + Verified | 2025-11-02 |
| JOB-002 | Email digest delivery | Background job | docs/specs/notifications.md#digest | src/jobs/email-digest.ts | - | Planned | - |
| UC-001 | Admin exports user list | Use case | docs/specs/admin.md#uc-001 | src/features/admin/export-users.ts | tests/features/admin/export-users.test.ts | Implemented + Verified | 2025-10-30 |
| UC-002 | Guest browses public catalog | Use case | docs/specs/catalog.md#guest | src/features/catalog/browse.ts | tests/e2e/catalog-guest.spec.ts | Implemented + Verified | 2025-11-01 |
| INT-001 | Stripe payment processing | External integration | docs/specs/payments.md | src/integrations/stripe/ | tests/integrations/stripe.test.ts | Implemented + Verified | 2025-10-20 |
| INT-002 | SendGrid transactional email | External integration | docs/specs/notifications.md | src/integrations/sendgrid/ | tests/integrations/sendgrid.test.ts | Implemented + Unverified | 2025-09-05 |

---

## Inventory automation (optional)

As a codebase grows, maintaining the matrix by hand becomes error-prone. The pattern below uses a short script to grep the source tree for detectable item patterns and diff the results against the manually maintained matrix. The script is a *suggestion, not a mandate* - adapt it to your stack, conventions, and build tooling.

The script detects items in code (by searching for characteristic patterns like database table references, route registrations, and import statements), then compares the detected set against the IDs already present in the matrix. Any item detected in code but absent from the matrix is flagged as a gap.

```python
"""
scripts/sync_traceability.py

Scan source tree for detectable items and diff against the traceability matrix.
Run with: python scripts/sync_traceability.py

Adapt PATTERNS to match your project's conventions.
"""
import re
import subprocess
from pathlib import Path

# Patterns to search for in source code.
# Each entry is (label, grep_pattern, id_prefix).
# Extend or replace these to match your stack.
PATTERNS = [
    ("Database table", r"\.from\(['\"](\w+)['\"]", "DB-"),
    ("API route", r"router\.(get|post|put|delete|patch)\(['\"]([/\w:]+)['\"]", "API-"),
    ("Integration import", r"from ['\"]@integrations/(\w+)['\"]", "INT-"),
]

MATRIX_FILE = Path("docs/traceability-matrix.md")
SRC_DIR = Path("src")


def extract_matrix_ids(matrix_path: Path) -> set[str]:
    """Read all IDs from the matrix table (first column)."""
    ids = set()
    for line in matrix_path.read_text().splitlines():
        # Table rows start with | ID |
        match = re.match(r"\|\s*([A-Z]+-\d+)\s*\|", line)
        if match:
            ids.add(match.group(1))
    return ids


def grep_source(pattern: str) -> list[str]:
    """Return all unique matches of a regex in the source tree."""
    result = subprocess.run(
        ["grep", "-rh", "--include=*.ts", "--include=*.py", "-Eo", pattern, str(SRC_DIR)],
        capture_output=True, text=True,
    )
    return list(set(result.stdout.strip().splitlines()))


if __name__ == "__main__":
    matrix_ids = extract_matrix_ids(MATRIX_FILE)
    print(f"Matrix has {len(matrix_ids)} tracked items.\n")

    for label, pattern, prefix in PATTERNS:
        detected = grep_source(pattern)
        missing = [d for d in detected if not any(
            row for row in matrix_ids if row.startswith(prefix)
        )]
        print(f"[{label}] Detected {len(detected)} items in source.")
        if missing:
            print(f"  WARNING: {len(missing)} may not be tracked in the matrix:")
            for m in missing[:10]:  # show first 10 to avoid noise
                print(f"    {m}")
        else:
            print("  All detected items appear to be tracked.")
```

Run this script in CI as a soft warning (non-blocking) so gaps are visible without halting the pipeline. Promote it to a hard gate once the matrix reaches a stable baseline.

---

## Update cadence

| Trigger | Action |
|---|---|
| New feature or endpoint shipped | Add row manually before merging the PR |
| Database migration applied | Add or update DB-NNN row on the same day |
| Item removed or deprecated | Update Status to Deprecated; do not delete the row |
| Sprint boundary | Run the automation script; triage any new gaps |
| Major version release | Full manual review; update all Last verified dates |
| Quarterly (at minimum) | Verify that every Implemented + Verified row still has a passing test |

---

## Anti-patterns to avoid

1. **Stale matrix (matrix has 15 rows, code has 80 objects).** A matrix that covers only a fraction of the system gives false confidence. Either scope it explicitly (e.g., "this matrix covers only public API endpoints") or expand coverage. A misleadingly small matrix is worse than no matrix.

2. **Code location column pointing to deleted files.** After a refactor, paths drift. The Last verified date and the automation script exist to catch this. Treat a missing file reference as a critical gap.

3. **Test location left blank for Implemented + Verified items.** If a row claims Verified but has no test reference, that claim is unsubstantiated. Downgrade the status to Implemented + Unverified until a test path is added.

4. **One mega-row per subsystem.** Rows like "entire auth module - src/auth/ - tests/auth/" defeat the purpose. Each independently verifiable item should have its own row so that a single broken test does not invalidate an entire subsystem.

5. **Matrix maintained by one person.** If traceability depends on a single contributor remembering to update it, it will fall behind. The update cadence table above should be part of the team's Definition of Done, not an individual's habit.
