# Living documentation

Documentation becomes stale the moment it is written and no one verifies it against the running system. Living documentation is documentation that fights back against staleness by being mechanically linked to the tests that prove its claims. If the test passes, the claim is verified. If the test is deleted or disabled, the claim is automatically downgraded to unverified. The document and the test suite become a single artifact.

This template defines three interlocking layers: use cases (UC), acceptance criteria (CA), and guardrails (G). Each layer has a different scope and a different failure mode. Use cases describe intent. Acceptance criteria describe measurable outcomes. Guardrails describe invariants that must never be violated. Together they form a specification that a machine can partially check.

This template follows the SAF (Software Audit Framework) convention. Adapt the numbering scheme, the status taxonomy, and the linking pattern to fit your team's tooling.

---

## Core idea

Every claim in this document must reference an automated test that proves it. The test file must reciprocate: a comment in the test header cites the UC, CA, or G ID it covers. This bidirectional linking means that:

- When a developer breaks a behavior, the failing test points back to the spec item whose claim is now false.
- When a developer changes the spec, the linked test ID makes it trivial to find which test needs updating.
- When an auditor reviews the system, every claim can be traced to a green test run, not to a document no one has read in months.

If a spec item has no linked test, it is not living documentation - it is aspirational documentation. The status column makes this distinction explicit.

---

## Schema

### Use cases (UC-NNN)

| Column | Description |
|---|---|
| **ID** | UC-NNN, three-digit zero-padded number. |
| **Title** | Short imperative phrase describing what the actor does. |
| **Actor** | The role or system that initiates this use case. |
| **Precondition** | System state required before the use case begins. |
| **Main flow** | Numbered steps describing the happy path. |
| **Postcondition** | System state after the use case completes successfully. |
| **Alternative flow** | Edge cases, error paths, or non-happy variants. |
| **Test reference** | Path to the test file that verifies this use case. |
| **Status** | See status taxonomy below. |

### Acceptance criteria (CA-NNN)

| Column | Description |
|---|---|
| **ID** | CA-NNN, three-digit zero-padded number. |
| **Description** | What must be true when this criterion is met. Written as a declarative statement, not an imperative. |
| **Mechanism** | The technical approach used to satisfy this criterion. |
| **Verification** | The observable evidence that the criterion is met (metric, assertion, log, query result). |
| **Test reference** | Path to the test or script that produces this evidence. |
| **Status** | See status taxonomy below. |

### Guardrails (G-NNN)

| Column | Description |
|---|---|
| **ID** | G-NNN, three-digit zero-padded number. |
| **Description** | What invariant must never be violated. |
| **Protected invariant** | The specific property being protected (data integrity, security boundary, contractual obligation, regulatory requirement). |
| **Test reference** | Path to the test or script that enforces this guardrail. |
| **Status** | See status taxonomy below. |

---

## Example entries

### Use cases

---

**UC-001: User logs in with valid credentials**

- **Actor:** Registered user
- **Precondition:** User has a confirmed account with a known email and password. The authentication service is reachable.
- **Main flow:**
  1. User navigates to the login page.
  2. User enters their email and password.
  3. System validates the credentials against the credential store.
  4. System issues a session token and redirects the user to the dashboard.
- **Postcondition:** User has an active session. The audit log records a successful login event with timestamp and IP address.
- **Alternative flow:**
  - If credentials are invalid, the system returns a generic error ("invalid email or password") and increments the failed-attempt counter. After five consecutive failures, the account is temporarily locked and the user is notified by email.
  - If the account is unconfirmed, the user is prompted to check their inbox.
- **Test reference:** `tests/e2e/auth/login.spec.ts`
- **Status:** Implemented + Verified

---

**UC-002: Administrator bulk-imports users from a CSV file**

- **Actor:** Administrator
- **Precondition:** Administrator is authenticated. The CSV file conforms to the documented schema (columns: email, role, full_name). The system has available write capacity.
- **Main flow:**
  1. Administrator navigates to the user management section.
  2. Administrator uploads a CSV file using the import interface.
  3. System validates each row: checks email format, role is one of the allowed values, full_name is non-empty.
  4. System creates a user record for each valid row.
  5. System returns a summary report: rows processed, rows created, rows rejected with reasons.
- **Postcondition:** All valid rows result in new user records. Rejected rows are listed with their validation errors. No partial writes: a row is either fully created or fully rejected.
- **Alternative flow:**
  - If the file exceeds the maximum row limit (configurable), the upload is rejected before processing begins.
  - If the file is malformed (not valid CSV), the system returns a parse error immediately.
  - If a row contains an email that already exists, it is skipped and listed in the "skipped" section of the summary report (not rejected with an error).
- **Test reference:** `tests/features/admin/bulk-import.test.ts`
- **Status:** Implemented + Verified

---

### Acceptance criteria

---

**CA-001: Internal data model stays coherent after any write operation**

- **Description:** Every write operation (create, update, delete) must leave the database in a state that satisfies all defined foreign key constraints, non-null constraints, and domain-level invariants.
- **Mechanism:** Database-level constraints are enforced in migrations. Application-level invariants are enforced in service layer validators before any write is issued.
- **Verification:** Running the constraint-check query `SELECT * FROM constraint_violations_view` returns zero rows after any test suite execution. Integration tests that exercise write paths assert the result against this view.
- **Test reference:** `tests/db/coherence.test.ts`
- **Status:** Implemented + Verified

---

**CA-002: No data is lost during a bulk delete operation**

- **Description:** When a resource is deleted, all associated child records must be either cascade-deleted (if they have no independent meaning) or promoted to an orphaned state with a nullable foreign key (if they retain meaning). No child record may silently lose its association without an audit trail.
- **Mechanism:** All delete paths use soft deletes (`deleted_at` timestamp) for top-level entities. Cascade behavior for children is explicit in migrations. The audit log records the deletion event and the count of affected child rows.
- **Verification:** A test deletes a parent entity and then queries both the entity table (expects soft-delete flag) and the audit log (expects one deletion event with correct row count).
- **Test reference:** `tests/features/delete/cascade-audit.test.ts`
- **Status:** Implemented + Verified

---

**CA-003: Read-after-write consistency for user profile updates**

- **Description:** A user who updates their profile and immediately fetches it must receive the updated values. The system must not return stale cached data within the same session.
- **Mechanism:** Profile writes bypass the read cache and invalidate the relevant cache key synchronously before returning a 200 response. The cache TTL is irrelevant for same-session reads.
- **Verification:** An integration test performs PUT /users/:id, then immediately issues GET /users/:id, and asserts the response body matches the written values.
- **Test reference:** `tests/api/users/read-after-write.test.ts`
- **Status:** Implemented + Verified

---

### Guardrails

---

**G-001: No personally identifiable information appears in application logs**

- **Description:** Log statements must never include user email addresses, passwords, authentication tokens, payment card numbers, national identification numbers, or any field classified as PII in the data model.
- **Protected invariant:** Regulatory compliance (data protection legislation) and the principle of minimal disclosure. Log aggregation systems often have broader access than the application database; PII in logs creates an uncontrolled secondary data store.
- **Test reference:** `tests/security/pii-in-logs.test.ts` - this test executes a representative set of user-facing operations and asserts that the captured log output matches zero entries from the PII pattern list.
- **Status:** Implemented + Verified

---

**G-002: One tenant cannot read or write data belonging to another tenant**

- **Description:** In a multi-tenant deployment, every database query must include a tenant_id filter that is derived from the authenticated session, never from user-supplied input. A request authenticated as tenant A must never return or modify records owned by tenant B.
- **Protected invariant:** Tenant data isolation. A breach here affects multiple customers and likely triggers contractual and regulatory consequences.
- **Test reference:** `tests/security/tenant-isolation.test.ts` - this test creates two tenants with overlapping data shapes, authenticates as tenant A, and asserts that all API endpoints return only tenant A records regardless of what IDs are passed in the request.
- **Status:** Implemented + Verified

---

## Bidirectional linking pattern

The link from this document to a test is the "spec references test" direction. For the link to be truly bidirectional, the test must also reference the spec.

**In this document:** the Test reference field contains the path to the test file.

**In the test file:** add a comment at the top of the describe block or test function:

```typescript
// Covers: UC-002 (Administrator bulk-imports users from a CSV file)
// See: docs/living-documentation.md#uc-002
describe("bulk import", () => {
  // ...
});
```

```python
# Covers: CA-003 (Read-after-write consistency for user profile updates)
# See: docs/living-documentation.md#ca-003
def test_read_after_write():
    ...
```

This convention means that a developer reading the test always has a path back to the rationale, and a developer reading the spec always has a path to the evidence. The cost is one comment line per test block. The benefit is that "what does this test prove?" becomes a 10-second lookup instead of a 10-minute reverse-engineering session.

For teams using a test management tool (TestRail, Xray, Zephyr, etc.), the UC/CA/G IDs in the comment can be mapped to test case IDs in the external tool. The comment pattern is intentionally format-agnostic.

---

## Status taxonomy

| Status | Meaning |
|---|---|
| **Implemented + Verified** | Code exists, tests exist, tests are passing in CI. The claim in this document is machine-verified. |
| **Implemented + Unverified** | Code exists, but tests are absent, disabled, or failing. The claim is unsubstantiated. This status is a debt marker. |
| **Planned** | No code exists yet. The entry describes an intended future behavior. Should not remain in this state past the sprint in which it is planned. |
| **Deprecated** | The behavior no longer exists or has been superseded. The entry is retained for historical traceability. Do not delete deprecated entries - they document intentional removals. |

Any item that is Implemented + Unverified for more than two sprint cycles should be escalated: either write the missing test and promote it to Verified, or acknowledge the gap explicitly in a risk register.

---

## Anti-patterns

1. **Spec written after implementation.** Writing the spec post-hoc to match existing code is not living documentation - it is archaeology. The spec should precede the code, or at minimum be co-authored with it. A post-hoc spec cannot catch design errors in the implementation it describes.

2. **Test reference points to a test file that was deleted.** When tests are deleted or renamed during refactoring, the links in this document break silently. Add a CI check that verifies every Test reference path exists on disk. A broken link is equivalent to no link.

3. **Use case main flow describes code, not behavior.** "Step 3: calls validateUser() in AuthService" is an implementation detail, not a use case step. Use cases describe observable behavior ("system validates the credentials"), not internal mechanics. Implementation details belong in code comments.

4. **One acceptance criterion covers ten things.** Acceptance criteria that bundle multiple assertions into a single item are untestable in isolation and fail to localize regression. Each CA should assert exactly one property. If the test for CA-007 fails, the failure should immediately identify what property is broken.

5. **Guardrails treated as suggestions.** G-NNN items exist because a violation has high consequences (security breach, data corruption, regulatory penalty). Any guardrail with status Implemented + Unverified should be treated as a P1 issue, not backlog. An unverified guardrail is a guardrail that does not exist.
