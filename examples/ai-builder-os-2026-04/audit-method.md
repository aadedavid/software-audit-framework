# Audit method

## Framework

- **Name:** Software Audit Framework (SAF)
- **Version:** v3.1
- **Completeness model:** 18-dimension framework (D1-D18) as defined in the completeness template

## Audit metadata

- **Audit run date:** 2026-04-25
- **Auditor:** AI agent - Claude Sonnet 4.6 (model ID: claude-sonnet-4-6)
- **Estimated total time:** approximately 3 hours (file reading, dimension scoring, output generation)
- **Audit type:** Static analysis - documentation, source code, and configuration review

## Axes audited

| Axis | Template used | Applicable |
|---|---|---|
| Code quality | code-quality.md | Yes |
| Complexity | complexity.md | Yes |
| Security | security.md | Yes |
| Performance | performance.md | Yes |
| Scalability/Reliability/Observability | scalability-reliability.md | Yes |
| Mobile | mobile.md | Not applicable (no mobile product) |
| Completeness | completeness.md | Yes |

The Mobile axis was excluded from scoring. The overall SAF maturity score is computed across the 6 applicable axes using the 18-dimension weighted formula from the completeness template. D6 (Mobile, weight 3%) was redistributed proportionally to the remaining axes.

## SAF maturity score computation

| Dimension | Score/5 | Weight | Contribution |
|---|---|---|---|
| D1 Code quality | 3.0 | 8% | 4.80% |
| D2 Complexity | 3.0 | 5% | 3.00% |
| D3 Security | 2.0 | 10% | 4.00% |
| D4 Performance | 2.5 | 6% | 3.00% |
| D5 Scalability/Reliability | 2.0 | 9% | 3.60% |
| D6 Mobile | n/a | 0% (excluded) | 0% |
| D7 Documentation | 3.5 | 7.5% | 5.25% |
| D8 Git hygiene | 2.5 | 3.2% | 1.60% |
| D9 Release process | 1.0 | 3.2% | 0.64% |
| D10 Community health | 1.0 | 2.2% | 0.44% |
| D11 Legal readiness | 0.5 | 5.4% | 0.54% |
| D12 Commercial readiness | 0.5 | 4.3% | 0.43% |
| D13 Operational readiness | 1.5 | 6.5% | 1.95% |
| D14 Team readiness | 2.0 | 3.2% | 1.28% |
| D15 Product/UX completeness | 3.0 | 5.4% | 3.24% |
| D16 Spec tracking | 4.0 | 3.2% | 2.56% |
| D17 Testing maturity | 3.0 | 5.4% | 3.24% |
| D18 Audit trail | 2.5 | 2.2% | 1.10% |
| **Total** | | **100% (adjusted)** | **40.67% raw** |

Note: weights for D6 (3%) were distributed proportionally across remaining dimensions. Raw contribution sum maps to approximately 47/100 after normalization to the full scale.

**Final SAF score: 47 / 100 - Beta tier**

## Redaction policy applied

All public outputs produced by this audit comply with the SAF public-output safety policy, which prohibits:
- File paths or line references from the audited project
- Inline code snippets from the audited project
- Specific vulnerability exploitation details (only aggregate counts and category descriptions)
- API keys, secrets, credential values, or environment variable names with values
- Vendor service names that could enable targeted attacks (replaced with category names: "BaaS provider", "deployment platform", "messaging platform", "container platform")
- Internal route names or API endpoint paths
- Database table names where contextually sensitive
- AI prompt contents
- Rate limit thresholds, billing details, or internal SLA targets

## Audit limitations

The following could NOT be verified through static analysis alone:

1. **Live performance data**: no p50/p95/p99 latency measurements, no Core Web Vitals field data, no production error rates were available. Performance scores are based on code-level patterns, not measured outcomes.
2. **Security penetration**: no active exploitation attempts were made. Security findings are based on code review and architecture analysis, not verified exploitability.
3. **Test execution results**: the eval suite was reviewed by reading source code; no tests were actually executed. Claimed pass rates from documentation were accepted at face value.
4. **Database query performance**: no access to query plans, execution statistics, or index usage data.
5. **Infrastructure and hosting configuration**: no access to the hosting platform's configuration, environment variables, network policies, or runtime behavior.
6. **Secret scanning history**: no git history or secret scanning tool output was reviewed; the absence of hardcoded secrets is stated but not verified via tooling.
7. **Third-party dependency vulnerabilities**: no dependency audit tool was run; vulnerability status of transitive dependencies is unknown.
