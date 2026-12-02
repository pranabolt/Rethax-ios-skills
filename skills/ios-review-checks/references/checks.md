# Review checks

Rule IDs refer to `ios-status/references/app-review-rules.md`. Default severity is in brackets.

## 1. Account safety (T1–T12)
- Grep the code for remote switches that change features: `RemoteConfig`, `featureFlag`, `isEnabled` fetched from a server, JSON that decides which screens exist, `WKWebView` loading app features from a server, `JSContext`, `dlopen`, downloaded bundles. Any that changes what the app does after review [blocker T2, P12]. Server-driven content (articles, prices from StoreKit) is fine.
- Code reachable only by a secret gesture, a hidden URL scheme, a date check, or a region check that the reviewer cannot see [blocker T1].
- DEBUG-only code (`DebugScreen`, test menus) is inside `#if DEBUG` and absent from the Release build: search the Release binary strings: `strings <App>.app/<App> | grep -iE 'debugscreen|uitestreset|uitestseed'` must be empty [blocker T1].
- Obfuscation of features (string encryption, renamed classes to hide behavior) [blocker T1].
- Rating prompts: only `requestReview`/`SKStoreReviewController`; no reward, no gating, no custom "Do you love the app?" filter before the system prompt [blocker T4].
- No incentive in the app for reviews, ratings, or for downloading other apps [blocker T4, B12].
- Name, icon, screenshots not copied from another app; no other brand without permission [blocker T6, D1].
- One app per idea: the developer has no near-identical apps (ask) [risk T7].
- No false claims in the app ("#1", "used by millions") without proof [risk T9].

## 2. Payments (B1–B16)
- All digital unlocks through StoreKit 2; no external purchase links or buttons; no license key or code entry for digital content [blocker B1, B6].
- Restore Purchases visible on the paywall and in Settings, and works on a fresh install [blocker B2].
- Paywall screenshot (light, dark, large text, small iPhone) shows: what is included, each price from `displayPrice` with its period, the billed price as the most prominent price, trial length and price after, renewal line, Terms and Privacy links (working), close button visible from the start [blocker B8, B9].
- Button text says what happens ("Start 7-day free trial"), not only "Continue" [risk T3].
- No fake timers, fake discounts, guilt close text [blocker T3].
- All tiers in one subscription group [blocker B10].
- `Transaction.updates` listener starts at launch; `finish()` called after unlock; entitlements from `currentEntitlements`; revoked transactions lock [blocker S4].
- Product IDs in code = IDs in `brief.md` = App Store Connect (ask the user to confirm the status "Ready to Submit" and that each has a review screenshot) [blocker S4].
- Paid Apps agreement active (ask) [blocker S4].
- RevenueCat: `purchasesAreCompletedBy: .myApp`; no `Purchases.shared.purchase` calls; public key only (`appl_`); no Test Store key in Release [blocker].
- Free part of the app works without paying (if the brief says so) [risk B12].
- Consumables never expire [blocker B3]. Loot box odds shown [blocker B4].

## 3. Privacy manifest and label (M1–M6)
- `PrivacyInfo.xcprivacy` is in the built `.app` [blocker M1].
- Required-reason APIs: grep the code for `UserDefaults`, `@AppStorage`, `creationDate`, `modificationDate`, `attributesOfItem`, `contentModificationDate`, `systemUptime`, `mach_absolute_time`, `ProcessInfo.processInfo.systemUptime`, `volumeAvailableCapacity`, `statfs`, `activeInputModes`. Each category used has a reason code that fits [blocker M2]. Check codes at the Apple page.
- Third-party SDKs: each has its own privacy manifest in the `.app` frameworks, or the privacy report covers it [risk M3].
- Data types in the manifest = the data map of `compliance.md` = the privacy label the user will enter (step 16) [blocker M4, M6].
- RevenueCat rows present (Purchase History; User ID) [blocker M5].
- `NSPrivacyTracking` is false unless the app tracks, and then ATT is implemented and asked before tracking [blocker L11].

## 4. Permissions and data (L1–L15)
- Every `NS...UsageDescription` in the built `Info.plist` is specific (what, why) and matches a real use; no unused keys [blocker L2].
- Permission asked at the moment of use, after a pre-prompt; denied leads to a working fallback [risk L4].
- Pickers used instead of full Photos/Contacts access where possible [risk L3].
- Privacy policy URL loads (curl it), and names the data and the third parties (RevenueCat, any AI) [blocker L1, S2].
- Third-party AI: consent screen before the first send, naming the service and the data [blocker L10].
- No data sent before consent: check network calls at launch (URLSession usage in App init / onboarding) [blocker L10, L11].
- Push marketing only with opt-in [risk D6].

## 5. Accounts (L5–L7, D8, S3)
- Login required only if the account is core [blocker L5].
- Account creation → in-app Delete Account, easy to find, deletes data (not only deactivate), says how long, mentions the Apple subscription and offers Manage subscription [blocker L6].
- Third-party login → also Sign in with Apple (or an equivalent private option) [blocker D8].
- Sign in with Apple → token revocation on delete [risk L6].
- Demo account ready for review notes, works, backend on [blocker S3].

## 6. Content (C1–C7)
- User or AI-generated content shown to others → filter, report, block, contact [blocker C2].
- Medical or health claims have a basis and a "see a doctor" line [blocker C4].
- Support contact reachable in the app [risk C6].

## 7. Completeness (S1–S7)
- Launch on a fresh Simulator (erase content and settings): no crash, no blank screen, works offline at first launch or shows the error state [blocker S1].
- All unit and UI tests pass on the default iPhone (`sim.py test`); every rule in `functionality.md` has a passing test or is on the short manual list [blocker S1].
- Every screen of `flows.md` reachable; no placeholder text in the Release build (`strings` + grep "Lorem", "TODO", "TBD", "placeholder") [blocker S1].
- All links in the app open (curl each URL) [blocker S2].
- Built with Xcode 26+ / iOS 26+ SDK; deployment target ≥ iOS 13 (`xcodebuild -showBuildSettings`) [blocker S7].
- Version and build numbers set; build number higher than any uploaded build [blocker].
- Not a beta or demo (no "beta" in the name or UI) [blocker S6].

## 8. Technical
- Networking by hostname over HTTPS; no hard-coded IPv4; ATS exceptions justified [risk P14].
- Background modes in Info match real use [blocker P13].
- iPad: compatibility mode or iPad layout works (polish.md) [blocker P9].
- No private APIs (`valueForKey` on private UIKit paths, `_` selectors) [blocker P11].
- No code that changes the volume/silent behavior or blocks links [risk P15].
- Encryption export: `ITSAppUsesNonExemptEncryption` set (`NO` if only HTTPS / Apple crypto) to skip the question on each upload [polish].

## 9. Metadata and assets (P1–P8)
- Screenshots show the app in use, real features of this build, 4+ content, exact sizes, no alpha [blocker P2, P4].
- Name, subtitle, keywords: limits pass (`progress.py check-metadata appdev/aso-brief.md`), no competitor names, no "free"/"best"/prices [blocker P3].
- Icon: 1024, no alpha, not a copy [blocker].
- Age rating answers ready and honest [risk P8].
- Support URL with real contact info, privacy policy URL, Terms of Use (EULA) for subscriptions [blocker S2, B9].
