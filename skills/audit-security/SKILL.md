---
description: Specialized SECURITY audit following OWASP ASVS Level 1/2 + STRIDE threat model + LGPD/GDPR compliance + dependency scan + secrets scan. Produces a findings matrix with severity CRITICAL/HIGH/MEDIUM/LOW, threat model per critical component, and a remediation plan. Part of the SAF framework.
user_invocable: true
---

# /audit-security - Security audit

Produces a specialized security audit following the SAF framework.

## When to use

- User wants to "audit security", "security review", "initial pentest", "pre-launch check"
- Part of `/sw-quality-assessment`
- Post security incident
- Before connecting sensitive data (payment, health, national ID)
- Mandatory every 3 months in apps with personal data

## Prerequisites

- Template: `docs/auditorias/templates/seguranca.md`
- Meta-framework + access to code + configs + migrations

## Dimensions

### 1. STRIDE threat model per critical component

For each component (auth, session, payment, file upload, admin actions, sensitive data):
- **S**poofing - identity forgeable?
- **T**ampering - integrity guaranteed?
- **R**epudiation - audit log?
- **I**nformation disclosure - sensitive data protected?
- **D**oS - rate limiting?
- **E**levation of privilege - layered gates?

### 2. OWASP ASVS coverage

Level 1 mandatory. Level 2 if app has sensitive data. Priority sections:
- V2 Authentication
- V3 Session Management
- V4 Access Control
- V5 Validation & Sanitization
- V7 Error Handling & Logging
- V8 Data Protection
- V9 Communication
- V11 Business Logic
- V13 API
- V14 Configuration

### 3. Dep scan + secrets + SAST

Run:
- `npm audit --json` / `pip-audit` / `go list -m -u all`
- `trufflehog git file://.`
- `semgrep --config=auto src/`

### 4. LGPD (Brazil) / GDPR (EU where applicable) compliance

- [ ] Legal basis documented
- [ ] DPO designated
- [ ] DSAR implemented (access / correction / deletion)
- [ ] Retention policy defined
- [ ] Cookie consent
- [ ] Audit trail of personal data access

## Flow

1. Collect evidence (scan tools + code review of critical components).
2. STRIDE for each critical component.
3. ASVS checklist.
4. Findings matrix with CRITICAL / HIGH / MEDIUM / LOW.
5. Answer 5 mandatory questions:
   - Can it be attacked in <5 min by a web-savvy attacker?
   - Can admin be escalated without authorization?
   - Can a malicious link hijack an account?
   - Does an audit trail exist?
   - LGPD compliance OK?
6. Remediation plan (Tier 1 blockers / Tier 2 high priority / Tier 3 maturity).
7. Save to `resultados/YYYY-MM-DD/seguranca/auditoria-seguranca.md`.
8. Append findings to `matriz-achados.csv` with `audit_type=security`.

## Tools

- `semgrep` (SAST multi-lang)
- `trufflehog`, `gitleaks` (secrets)
- `npm audit`, `pip-audit`, `osv-scanner` (deps)
- OWASP ZAP, Burp Suite (DAST manual)
- MobSF (mobile)
- ASVS checklist: owasp.org/www-project-application-security-verification-standard

## Severity rubric

| Severity | Criteria | Fix SLA |
|---|---|---|
| CRITICAL | Trivial exploitation + massive impact (RCE, data breach, global privilege escalation) | < 24h |
| HIGH | Exploitation requires skill + severe impact on subset | < 1 week |
| MEDIUM | Complex exploitation OR partial impact | < 1 month |
| LOW | Defense-in-depth, hardening, best practice | backlog |

## Principles

- **Exploitable in <5 min is CRITICAL.** No negotiation.
- **Observed > theoretical.** If you can exploit it in devtools, it is CRITICAL; if it requires a complex scenario, downgrade.
- **Fix validated before closing finding.** Test whether the exploit still works.
