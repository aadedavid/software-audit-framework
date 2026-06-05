---
description: Specialized MOBILE audit covering 4 paradigms (responsive web + PWA + native iOS/Android + hybrid React Native/Flutter/Capacitor). Follows OWASP MASVS 2.0 + Mobile Top 10 2024 + Apple HIG + Material Design 3 + WCAG 2.2 AA adapted. Validates paradigm decision, cold start, crash-free rate, secure storage, deep linking, offline/sync, and a11y. Part of the SAF framework.
user_invocable: true
---

# /audit-mobile - Mobile audit

Produces a specialized mobile audit following the SAF framework. Covers all 4 paradigms (responsive web, PWA, native, hybrid).

## When to use

- Project is or has significant mobile experience
- User wants to "audit mobile", "prepare for app store", "optimize mobile web"
- Part of `/sw-quality-assessment` when scope includes mobile
- Before app store submission
- Pre-MVP mobile (validate paradigm decision)

## Prerequisites

- Template: `docs/auditorias/templates/mobile.md`
- Access to mobile code (responsive web / PWA / native / RN / Flutter)
- Crashlytics / MetricKit / Play Vitals if native/hybrid app
- Lighthouse mobile if web/PWA

## Flow

### Phase 1: Validate paradigm decision

1. Confirm current paradigm: responsive web / PWA / native / RN / Flutter / Capacitor.
2. Check decision matrix: does the chosen paradigm make sense for the actual requirements?
3. Identify mismatches (e.g. project chose native but doesn't use sensors; or responsive web when offline + push are needed).

### Phase 2: Audit the chosen paradigm

Depending on the paradigm, run the corresponding checklist:

**Responsive web:** viewport + safe-area + touch targets + tap delay + gestures + keyboard + responsive images + mobile performance + navigation + forms.

**PWA:** manifest + Service Worker + install prompt + push + background sync + iOS limitations + Lighthouse compliance.

**Native iOS/Android:** App Store / Play Store compliance + Privacy Manifest / Data Safety + biometrics + deep linking (Universal Links / App Links) + crash reporting with symbolication + updated target SDK.

**Hybrid:** RN New Architecture / Hermes / Expo EAS, Flutter Impeller, Capacitor plugins.

### Phase 3: Cross-cutting concerns

1. **Mobile security:** Keychain/Keystore, certificate pinning, deep link hijacking, OWASP MASVS L1 (minimum) + Mobile Top 10 2024.
2. **Mobile a11y:** VoiceOver / TalkBack, Dynamic Type, contrast, target size, gesture alternatives.
3. **Offline + sync:** local cache, outbox pattern, conflict resolution, UI feedback.
4. **Mobile performance:** cold start, frame rate, app size, battery, memory.

### Phase 4: Metrics

Collect 30+ measurable metrics (see template).

### Phase 5: Consolidate

- Score 0-5 per paradigm
- Top findings per tier
- Answer 10 mandatory questions
- Plan Tier 1 (blockers) / Tier 2 (high priority) / Tier 3 (continuous improvement)

Save to `resultados/YYYY-MM-DD/mobile/auditoria-mobile.md`.
Append findings to `matriz-achados.csv` with `audit_type=mobile`.

## Key benchmarks

| Metric | Target | Alert |
|---|---|---|
| Cold start iOS | <1.5s | >3s |
| Cold start Android | <2s | >3s |
| Crash-free users | >99.5% | <99% |
| ANR rate Android | <0.47% | >1% |
| Frame rate p95 | 60fps | <50fps |
| App size iOS | <100MB | >150MB |
| AAB Android | <100MB | >150MB |
| Initial JS bundle (web/PWA) | <200KB gz | >400KB |
| Touch target min | 44pt iOS / 48dp Android | smaller |
| Contrast ratio | 4.5:1 (AA) | <4.5 |

## Mandatory questions (10)

1. Chosen paradigm + evidence supporting it (actual requirements)?
2. Official baseline devices + CI validates on them?
3. Cold start p75 mid-tier < 2s + continuous measurement?
4. Crash-free users > 99.5% + symbolication?
5. Sensitive data in Keychain/Keystore + cert pinning?
6. Target SDK + deployment target within store window?
7. A11y: VoiceOver/TalkBack cover 100% critical flows + Dynamic Type 200%?
8. Offline + sync + conflict resolution strategy?
9. Privacy manifests / Data Safety reflect actual data collection?
10. Release cadence + hotfix strategy + SLA?

## Tools

- Lighthouse mobile, WebPageTest Mobile, Chrome DevTools Device Mode
- Xcode Instruments (iOS)
- Android Profiler + Perfetto + Macrobenchmark
- Crashlytics + Sentry Mobile
- MobSF (OWASP MASVS testing)
- axe DevTools Mobile
- Charles Proxy / Proxyman (network)

## References

- Apple Human Interface Guidelines (2024)
- Material Design 3 (2024)
- web.dev mobile best practices
- PWA Checklist (web.dev)
- OWASP MASVS 2.0 + MASTG
- OWASP Mobile Top 10 2024

## Principles

- **Baseline device != flagship.** Mid-tier real devices (budget/mid-range Android) define the floor.
- **Crash-free > feature complete.** A user who sees a crash once probably won't return.
- **Offline is a feature, not a nice-to-have in serious product apps.**
- **Store compliance is an external gate.** Review rejection = weeks lost.
