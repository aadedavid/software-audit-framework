# Mobile audit — {{ PROJECT }}

- **Date:** YYYY-MM-DD
- **Auditor:** name / agent
- **Standards:** Apple HIG 2024, Material Design 3, web.dev, PWA Checklist, OWASP MASVS 2.0, Mobile Top 10 2024
- **Scope:** chosen paradigm (web responsive / PWA / native / hybrid) + validation

## Executive summary

Paradigm: _responsive / PWA / native / hybrid_. Score **_N_/5**. _3 primary risks._

## 1. Paradigm decision

### Comparison matrix

| Criterion | Web responsive | PWA | Native | RN/Flutter | Capacitor |
|---|---|---|---|---|---|
| Time to market | 2-4 wk | 4-8 wk | 4-9 mo | 3-6 mo | 4-10 wk |
| Maintenance cost | 1 codebase | 1 codebase | 2 codebases | 1 + builds | 1 |
| UX ceiling | low | medium | maximum | high | medium |
| Deep sensors | - | limited | full | via plugins | via plugins |
| Biometrics | - | WebAuthn partial | Face ID / BiometricPrompt | via libs | via plugins |
| Distribution | URL | URL + A2HS | Store | Store | Store |
| Install friction | zero | 1-2 taps | download + account | same as native | same as native |
| Performance | browser-dep | same as web | maximum (60-120fps) | high (Hermes/Impeller) | limited WebView |
| Offline | limited | yes (SW) | full | full | yes |
| Push | no (except PWA iOS 16.4+ installed) | PWA iOS 16.4+ | native | yes | yes |
| Update | instant | SW | store review 1-7d | store + OTA | store + OTA |
| Revenue share | 0% | 0% | 15-30% | same as native | same as native |

### Decision matrix

- Content / SEO / casual use - **web responsive**
- Recurring engagement + offline + push + no deep sensors - **PWA**
- AR / HealthKit / NFC / 120fps / IAP - **native**
- Web-first team + 2 platforms + near-native UX - **React Native (Expo)**
- Highly custom consistent UI - **Flutter**
- B2B internal / tight deadline / small web team - **Capacitor**

## 2. Mobile web responsive

### 2.1 Viewport + safe area
- [ ] `<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">`
- [ ] `env(safe-area-inset-*)` on headers / footers / bottom sheets
- [ ] Tested on iPhone notch + Dynamic Island + Android punch hole

### 2.2 Touch targets
- [ ] Minimum 44x44pt iOS / 48x48dp Android
- [ ] Spacing >= 8dp between targets

### 2.3 Tap delay + gestures
- [ ] `touch-action: manipulation`
- [ ] Unified Pointer Events
- [ ] `prefers-reduced-motion` respected

### 2.4 Keyboard behavior
- [ ] Input `font-size >= 16px` (prevents iOS zoom)
- [ ] Appropriate `inputmode`
- [ ] Appropriate `enterkeyhint`
- [ ] WHATWG `autocomplete` tokens (incl. `one-time-code`)
- [ ] `visualViewport` to adjust for keyboard

### 2.5 Responsive images
- [ ] Correct `srcset` + `sizes`
- [ ] `<picture>` for art direction
- [ ] `next/image` with `sizes` defined
- [ ] `loading="lazy"` / `fetchpriority="high"` on LCP

### 2.6 Mobile performance
- [ ] Baseline: Slow 4G + 4x CPU slowdown
- [ ] Initial JS bundle < 200KB gzipped
- [ ] LCP/INP/CLS Good at p75 mobile
- [ ] No hydration blocking in RSC

### 2.7 Mobile navigation
- [ ] Bottom tab (3-5 items) when >2 critical sections
- [ ] System back button works

### 2.8 Mobile forms
- [ ] Full `autocomplete`
- [ ] `autocomplete="one-time-code"` for SMS OTP
- [ ] Submit button fixed above keyboard

## 3. PWA

### 3.1 Manifest
- [ ] `name`, `short_name`, `start_url`, `display: standalone`
- [ ] Icons 192 + 512 with `purpose: any maskable`
- [ ] `theme_color`, `background_color`, `scope`, `id`
- [ ] `shortcuts` + `screenshots`

### 3.2 Service Worker
Workbox strategies:
- Cache-first: immutable assets
- Network-first: HTML, critical APIs
- Stale-while-revalidate: images, tolerant APIs
- Offline fallback: `/offline.html`

- [ ] Version cache (`cache-v3`)
- [ ] Careful skip waiting

### 3.3 Install prompt
- [ ] `beforeinstallprompt` deferred + contextual CTA
- [ ] iOS Safari: manual instructions (share - home)

### 3.4 Push notifications
- [ ] VAPID keys
- [ ] iOS 16.4+ (PWA installed via A2HS)
- [ ] Permission at contextual moment (not on load)

### 3.5 Background sync
- [ ] `sync` for offline queue
- [ ] Fallback retry with exponential backoff

### 3.6 Compliance
- [ ] Valid manifest with no errors
- [ ] SW registered
- [ ] Works offline with network disabled
- [ ] Lighthouse installable = yes

## 4. Native iOS + Android

### iOS
- [ ] Stack: Swift 5.10+ SwiftUI (UIKit where critical)
- [ ] TestFlight configured (<= 10k testers, 90d/build)
- [ ] App size <= 200MB cellular download
- [ ] Privacy Nutrition Labels
- [ ] PrivacyInfo.xcprivacy (Privacy Manifest, May 2024)
- [ ] ATT for cross-app tracking
- [ ] Universal Links with `apple-app-site-association`
- [ ] Face ID / Touch ID with `NSFaceIDUsageDescription`
- [ ] 60fps baseline / 120fps ProMotion
- [ ] Instruments: Time Profiler + Allocations + Energy Log

### Android
- [ ] Stack: Kotlin + Jetpack Compose + Material 3 + AGP 8.x
- [ ] Play Console tracks configured (internal / closed / open / production)
- [ ] AAB mandatory
- [ ] Target SDK current (API 34+ in 2025)
- [ ] App Links with `assetlinks.json` + `autoVerify="true"`
- [ ] BiometricPrompt with `BIOMETRIC_STRONG`
- [ ] Tested on baseline devices (Moto G Power / Samsung A / Pixel a)

### Cross-platform
- [ ] Crash reporting with symbolication (dSYM / mapping)
- [ ] Analytics respecting ATT / consent
- [ ] Release cadence + hotfix strategy

## 5. Hybrid

### React Native (2024-2026)
- [ ] New Architecture (Fabric + TurboModules + JSI) - default 0.76+
- [ ] Hermes engine
- [ ] Expo managed + EAS (Build / Submit / Update)
- [ ] React Native DevTools (Flipper deprecated)

### Flutter
- [ ] Dart 3 + Material 3 + Cupertino
- [ ] Impeller renderer (iOS 2023+, Android 2024+)
- [ ] Release bundle 15-25MB

### Capacitor
- [ ] WebView + native bridge
- [ ] Plugins (camera / geolocation / filesystem / push)

## 6. Mobile security (OWASP MASVS 2.0 + Mobile Top 10 2024)

- [ ] Secure storage: iOS Keychain (`kSecAttrAccessibleWhenUnlockedThisDeviceOnly`), Android EncryptedSharedPreferences / DataStore + Keystore
- [ ] NEVER AsyncStorage / SharedPreferences cleartext for tokens
- [ ] Certificate pinning with rotation plan
- [ ] Root / jailbreak detection (RootBeer / IOSSecuritySuite) - signal, do not block
- [ ] Obfuscation: R8 full mode (Android), symbol stripping (iOS)
- [ ] Deep link hijacking: Universal Links + App Links verified
- [ ] Biometrics unlock key in Keychain / Keystore; backend requires valid session (JWT + device binding)

**OWASP Mobile Top 10 2024:**
- M1 Improper credential usage
- M2 Supply chain
- M3 Auth/authz
- M4 I/O validation
- M5 Insecure communication
- M6 Privacy controls
- M7 Binary protections
- M8 Misconfiguration
- M9 Insecure data storage
- M10 Cryptography

## 7. Mobile accessibility

### iOS
- [ ] `accessibilityLabel`, `accessibilityHint`, `accessibilityTraits`
- [ ] Dynamic Type up to 200% (`Font.preferredFont`)
- [ ] `prefers-reduced-motion`

### Android
- [ ] `contentDescription`
- [ ] TalkBack tested
- [ ] Font scaling up to 200%
- [ ] Logical focus order

### WCAG 2.2 AA adapted
- [ ] Contrast 4.5:1 (normal text) / 3:1 (large)
- [ ] Target size 24x24 CSS (AA) / 44x44 (AAA)
- [ ] Gestures with single-tap alternative
- [ ] Dark mode with correct contrast (not mechanical color inversion)

## 8. Offline + sync

- [ ] Local cache with TTL per type (SQLite / Room / Core Data / WatermelonDB / MMKV)
- [ ] Outbox pattern with idempotency key
- [ ] Conflict resolution (LWW / CRDT / manual merge with UI)
- [ ] Visual indicator: online / offline / syncing / error + retry
- [ ] Incremental sync with cursor / ETag

## 9. Mobile performance

| Dimension | Target | Baseline | Tool |
|---|---|---|---|
| Cold start iOS | <1.5s | iPhone 12 | Instruments App Launch |
| Cold start Android | <2s | Pixel 6a / Moto G Power | Macrobenchmark, Perfetto |
| Frame rate | 60fps (120 ProMotion) | mid-tier | Xcode FPS / Android GPU Profiler |
| App size iOS | <100MB cellular | thinning | App Store Connect |
| App size Android | <150MB AAB | split ABI | Play Console |
| Battery drain | <2%/h active | | Energy Log / Battery Historian |
| Memory steady state | <200MB | | Instruments / Android Profiler |

Best practices:
- Lazy load images
- Intelligent prefetch
- Respect Data Saver
- Avoid aggressive wake locks + background tasks

## 10. Measurable metrics (32)

See `results/YYYY-MM-DD/mobile/metrics.csv` for the full table with Elite/Acceptable/Alert targets per metric.

## 11. Scoring rubric (0-5) by paradigm

| Score | Criteria |
|---|---|
| 0 | Absent or broken on baseline device |
| 1 | Works on flagship, fails on mid-tier |
| 2 | Basics ok; no offline, no consistent a11y, poor metrics |
| 3 | Partial WCAG AA, CWV/frame rate p50 ok but fails p75 |
| 4 | CWV/frame rate ok at p75, full a11y, MASVS L1, active telemetry |
| 5 | State of the art: p95 ok, MASVS L2, resilient offline, full observability, weekly release, feature flags, A/B |

## 12. Ten required questions

1. Which paradigm was chosen and what evidence supports it (real requirements)?
2. What are the official QA baseline devices and how does CI validate on them?
3. Cold start p75 on mid-tier <2s and how is it measured continuously?
4. Crash-free users >99.5% with correct symbolication?
5. Sensitive data in Keychain / Keystore + certificate pinning with rotation plan?
6. Android target SDK + iOS deployment target within the store acceptance window?
7. A11y: VoiceOver / TalkBack cover 100% of critical flows + Dynamic Type 200%?
8. Offline strategy: what works without network + sync queue + conflict resolution?
9. Privacy manifests (iOS) + Play Data Safety (Android) reflect actual data collection?
10. Release cadence + hotfix strategy (expedited review / staged rollout / OTA) + SLA?

## 13. Remediation plan

### Tier 1 (blockers, 0-2 weeks)
- Crash-free <99% or ANR >1%
- Sensitive data in insecure storage
- Target SDK outdated (blocking store updates)
- Deep links without verification
- Cold start >5s on mid-tier
- Crash reporting without symbolication

### Tier 2 (high priority, 2-8 weeks)
- Cold start 2-5s (lazy init, defer modules)
- A11y coverage <80%
- No certificate pinning
- PWA without offline fallback
- Push opt-in <20% (revisit timing + context)
- Web initial JS bundle >400KB
- No RUM / MetricKit / Play Vitals

### Tier 3 (continuous improvement, 2-6 months)
- Migrate RN to New Architecture
- Impeller (Flutter) / Compose (Android) where applicable
- OTA (EAS Update / CodePush) with ring rollout
- CRDT for offline collaboration
- Full MASVS L2 + annual external pentest
- Server-driven A/B with feature flags

## 14. Final decision matrix

| Dominant requirement | Recommendation |
|---|---|
| Maximum reach / SEO / casual use | web responsive |
| Engagement + offline + push (no deep sensor) | PWA |
| Advanced camera / AR / HealthKit / NFC / 120fps | native |
| Web-first team / 2 platforms / near-native UX | RN (Expo) |
| Highly custom consistent UI | Flutter |
| B2B internal / tight deadline | Capacitor |
| Mandatory IAP | native or hybrid (stores) |
| Deep LGPD / HIPAA compliance | native (full control) |
| Fast MVP validation | PWA or Capacitor |
| Games / custom render | native or Flutter/Unity |

**Fallback rule:** start with the lightest paradigm that meets the real requirements; promote only when product evidence justifies the incremental cost.
