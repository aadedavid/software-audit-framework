# Security audit — {{ PROJECT }}

- **Date:** YYYY-MM-DD
- **Auditor:** name / agent
- **Standards:** OWASP ASVS L1/L2, STRIDE threat model, LGPD (Brazil's General Data Protection Law) / GDPR (EU)
- **Scope:** which components + which flows

## Executive summary

_5-line overview: number of CRITICAL/HIGH/MEDIUM findings, primary attack vector, risk classification._

## Operational risk classification

| Axis | Classification |
|---|---|
| Before fixes | |
| After fixes | |
| Security maturity | low / adequate / good / excellent |

## Findings matrix

| # | Severity | Category | Description | Status | Fix |
|---|---|---|---|---|---|
| S1 | CRITICAL | Auth | | | |
| S2 | HIGH | | | | |
| S3 | MEDIUM | | | | |

## STRIDE threat model per critical component

### Component 1: Authentication

| Threat | Vulnerable? | Vector | Mitigation |
|---|---|---|---|
| Spoofing (identity) | | | |
| Tampering (integrity) | | | |
| Repudiation | | | |
| Information disclosure | | | |
| Denial of service | | | |
| Elevation of privilege | | | |

### Component 2: Session management
(same structure as above)

### Component 3: Admin actions / privileged ops
(same structure as above)

### Component 4: Payment / file upload / sensitive data
(when applicable)

## OWASP ASVS coverage (Level 1 required; Level 2 if app handles sensitive data)

| ASVS section | Coverage | Notes |
|---|---|---|
| V1 Architecture | | |
| V2 Authentication | | |
| V3 Session Management | | |
| V4 Access Control | | |
| V5 Validation & Sanitization | | |
| V7 Error Handling & Logging | | |
| V8 Data Protection | | |
| V9 Communication | | |
| V10 Malicious Code | | |
| V11 Business Logic | | |
| V12 Files | | |
| V13 API | | |
| V14 Configuration | | |

## Dep scan / secrets / SAST

- `npm audit`: _N_ high, _M_ critical
- Secrets in git history (`trufflehog`):
- SAST (`semgrep`):

## LGPD (Brazil's General Data Protection Law) compliance

| Requirement | Status | Evidence |
|---|---|---|
| Legal basis documented | | |
| DPO designated | | |
| DSAR (access, correction, deletion) | | |
| Data retention policy defined | | |
| Cookie consent | | |
| Audit trail for personal data access | | |

## Remediation completed (if applicable)

_Commits, PRs, and manual tests that validated fixes._

## Remaining technical debt

1.
2.

## Confirmed secure

-

## Questions answered

1. **Can the system be attacked in <5 min by a web-savvy attacker?**
2. **Can admin privileges be escalated without authorization?**
3. **Can a malicious link hijack an account?**
4. **Does an audit trail exist for critical changes?**
5. **Are personal data protected in accordance with LGPD?**
