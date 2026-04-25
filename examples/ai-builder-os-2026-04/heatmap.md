# Findings heatmap

## Severity counts by axis

| Axis | Critical | High | Medium | Low | Score |
|---|---|---|---|---|---|
| Code quality | 0 | 1 | 2 | 1 | 3.0 |
| Complexity | 0 | 0 | 2 | 1 | 3.0 |
| Security | 0 | 3 | 2 | 1 | 2.0 |
| Performance | 0 | 0 | 3 | 1 | 2.5 |
| Scalability/Reliability | 1 | 2 | 2 | 0 | 2.0 |
| Completeness | 0 | 2 | 2 | 1 | 2.5 |
| **Total** | **1** | **8** | **13** | **5** | **2.5 avg** |

Note: Mobile axis not applicable to this product and excluded.

## Visual severity distribution

```
              Critical  High     Medium   Low
Code quality  .         #        ##       .
Complexity    .         .        ##       .
Security      .         ###      ##       .
Performance   .         .        ###      .
Scalability   #         ##       ##       .
Completeness  .         ##       ##       .
```

Legend: `.` = 0, `.` = 0-1 (low density), `#` = 1 finding, `##` = 2 findings, `###` = 3 findings

## Risk concentration

Security and Scalability/Reliability account for 7 of the 9 critical/high findings (78%), making them the highest-priority axes for remediation. The single critical finding (absent SLO and uptime monitoring) sits in Scalability/Reliability. Security's three high findings (dashboard access, missing rate limiting, absent prompt injection defense) collectively represent the largest attack surface.

## Score profile

```
Code quality     ████████████████████░░░░░░░░░░  3.0/5
Complexity       ████████████████████░░░░░░░░░░  3.0/5
Security         █████████████░░░░░░░░░░░░░░░░░  2.0/5
Performance      █████████████████░░░░░░░░░░░░░  2.5/5
Scalability/Rel  █████████████░░░░░░░░░░░░░░░░░  2.0/5
Completeness     █████████████████░░░░░░░░░░░░░  2.5/5
```
