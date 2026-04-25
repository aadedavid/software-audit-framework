# Security policy

## Reporting a vulnerability

If you discover a security vulnerability in the Software Audit Framework (SAF), please report it through one of two channels:

1. **Email** - Send a message to aadedavid@gmail.com with the subject line starting with "SAF Security:". Include a description of the issue, affected files or components, and steps to reproduce if applicable.

2. **Private security advisory** - Open a private advisory at https://github.com/aadedavid/software-audit-framework/security/advisories. This is the preferred channel for issues that should not be discussed publicly before a fix is released.

Please do not open a public GitHub issue for security vulnerabilities.

## Disclosure timeline

The standard disclosure timeline is 90 days from the date we acknowledge your report. Within that window we will:

- Confirm receipt within 5 business days.
- Triage and assess severity within 10 business days.
- Develop and release a fix, or document a mitigation path.
- Coordinate public disclosure with the reporter.

The timeline is negotiable for vulnerabilities that require complex fixes or coordination with dependent projects. We will communicate any extension and the reason for it.

## Scope

The following are considered in scope for SAF security reports:

- **Framework conceptual files** - Logic errors or misleading guidance in audit checklists, scoring rubrics, or methodology documents that could cause auditors to systematically miss or misclassify findings.
- **Templates that produce false positives or false negatives** - Report templates or finding templates that, by design or defect, cause users to report issues that do not exist, or to omit issues that do exist, in a way that could mislead an audit consumer.
- **Scripts in `bootstrap/`** - Any command injection, path traversal, or privilege escalation vulnerability in shell scripts such as `init-saf.sh` or any other executable in that directory.
- **Sample reports that leak PII** - Sample or example audit reports that contain real personal data (names, emails, IP addresses, or other identifiers) that was not intended to be public.
- **Skill definitions that exfiltrate evidence improperly** - Skill or agent definitions that send audit evidence (code, logs, configs) to unintended external destinations without user consent.

## Out of scope

SAF is an audit framework. It orchestrates and interprets outputs from third-party analysis tools but does not host user data and is not a runtime service.

Vulnerabilities in tools that SAF references or whose outputs SAF processes should be reported directly to those projects:

- SonarQube - https://community.sonarsource.com/
- Semgrep - https://semgrep.dev/docs/reporting-issues/
- CodeQL - https://github.com/github/codeql/security/advisories
- OpenSSF Scorecard - https://github.com/ossf/scorecard/security/advisories

Also out of scope: general security hardening suggestions, theoretical risks without a concrete exploit path, and issues in operating systems or infrastructure where SAF is deployed.

## Acknowledgment

Contributors who report valid, in-scope vulnerabilities will be credited by name (or handle) in CHANGELOG.md under the relevant release, unless they request anonymity.

SAF does not operate a bug bounty program. We appreciate responsible disclosure and treat it as a meaningful contribution to the project.
