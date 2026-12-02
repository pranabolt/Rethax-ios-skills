# App Review rules for an iOS app

A working checklist from the App Store Review Guidelines (https://developer.apple.com/app-store/review/guidelines/, last updated 2026-10-16, read 2026-12-02), Apple's account-deletion page, the App Privacy Details page and the upcoming-requirements page. It paraphrases; the guidelines page is the source. Fetch it again before step 15 (see "Fresh facts" in conventions.md).

Each rule has an ID, the rule, and **Step**: the step that must get it right first.

---

## A. What gets a developer account terminated

These are not ordinary rejections. Apple names them as reasons to remove the app **and** expel the developer.

| ID | Rule | Step |
|---|---|---|
| T1 | Hidden, dormant or undocumented features; obfuscating code to hide a feature (2.5.19, 2.3.1). | 11, 15 |
| T2 | Bait-and-switch: the app changes its nature after review (remote config that turns on gambling, a different app, unreviewed purchases). | 11, 15 |
| T3 | Tricking users into a subscription, false pretenses, scams (3.1.2(a)). | 7, 12 |
| T4 | Manipulating ratings or reviews: fake reviews, paid reviews, reviews by the developer or friends, incentives for reviews, review swaps (5.6.1, 3.2.2(x), intro to section 3). | 16, 17 |
| T5 | Discovery fraud: fake downloads, ranking manipulation, click farms (5.6.3). | 17 |
| T6 | Copying another app or impersonating a brand or developer (4.1(b)). | 3, 10 |
| T7 | Spam: many bundle IDs of the same app, repeated low-value submissions (4.3). | 3 |
| T8 | Sharing user data without consent, secret profiles, collecting data for a hidden purpose (5.1.2). | 4 |
| T9 | Misleading marketing or false pricing, in or out of the store (2.3.1(a), 2.3.1(b)). | 6, 16 |
| T10 | Developer identity: false or misleading information about yourself, or acting for someone else's account (5.6.2). | Setup |
| T11 | App quality: a pattern of complaints, many refund requests, or manipulative practices hurts the account (5.6.4). | 14, 17 |
| T12 | Failing to remove violating user content after notice, for an app with user content (1.2). | 4, 11 |

## B. Before you submit (2.1, intro)

| ID | Rule | Step |
|---|---|---|
| S1 | The build is final: no crashes, no placeholder text, no "coming soon", no empty screens, no broken links. Test on a real device. | 14, 15 |
| S2 | All URLs work: privacy policy, support (with real contact info), terms. | 4, 16 |
| S3 | If the app has a login, give App Review a working demo account (or an approved demo mode) and keep the backend on during review. | 15, 16 |
| S4 | Every in-app purchase is complete, visible to the reviewer and working. Submit the IAP products with the build. Explain any that cannot be found in the review notes (2.1(b)). | 12, 16 |
| S5 | Review notes explain non-obvious features and purchases, specifically. Generic notes are rejected (2.3.1(a)). | 16 |
| S6 | No betas, demos or trial builds on the store. Use TestFlight (2.2). | 15 |
| S7 | Built with Xcode 26+ and the iOS 26 SDK or later (since 2026-04-28). Minimum deployment target iOS 13+ (since 2026-09-09). | Setup, 15 |

## C. Safety (1.x)

| ID | Rule | Step |
|---|---|---|
| C1 | No offensive, discriminatory, violent, sexual or exploitative content. No false or trick features (a fake tracker, a fake scanner). "For entertainment only" does not help (1.1.6). | 1, 7 |
| C2 | **User-generated content**, including AI-generated content: filter before posting, report button, block user, published contact info, and act on reports quickly (1.2). Creator content follows 1.2.1. | 4, 7, 11 |
| C3 | Kids Category: no third-party analytics or ads, no outbound links or purchases without a parental gate, follow children's privacy laws (1.3). | 4 |
| C4 | Health and medical: claims need data and method; no measuring blood pressure, oxygen, glucose, temperature or x-ray with phone sensors alone; remind users to see a doctor (1.4.1). | 4, 7 |
| C5 | No encouraging risky activities, drugs, drunk driving (1.4.3 to 1.4.5). | 1 |
| C6 | Developer contact info is easy to find in the app and at the support URL (1.5). | 7, 16 |
| C7 | Keep user data secure (1.6). | 8, 11 |

## D. Performance (2.x)

| ID | Rule | Step |
|---|---|---|
| P1 | Metadata (name, subtitle, description, screenshots, previews, privacy info) shows the real core experience and stays current (2.3). | 6, 13, 16 |
| P2 | Screenshots show the app in use, not only a title card, login or splash. Text overlays are fine (2.3.3). Previews are screen captures of the app (2.3.4). | 13 |
| P3 | Name ≤ 30 characters and unique. No prices, competitor names, trademarks or irrelevant terms in the name, subtitle or keywords. Subtitle: no references to other apps, no unverifiable claims ("#1", "best") (2.3.7). | 6, 16 |
| P4 | Icon, screenshots and previews are suitable for all ages (4+), even if the app is rated higher. "For Kids" is reserved for the Kids Category (2.3.8). | 13 |
| P5 | You own the rights to everything in the icon and screenshots. Use made-up account data, never real people's data (2.3.9). | 13 |
| P6 | No other mobile platforms' names or icons in the metadata (2.3.10). | 16 |
| P7 | "What's New" names the real changes (2.3.12). | Extend |
| P8 | Answer the age-rating questions honestly. Current ratings: 4+, 9+, 13+, 16+, 18+ (2.3.6). | 16 |
| P9 | iPhone apps should run on iPad. App Review may test the iPhone app on an iPad, in compatibility mode. It must not break there (2.4.1). | 14 |
| P10 | No battery drain, heat, or unrelated background work; never ask the user to restart or change unrelated settings (2.4.2, 2.4.4). | 14 |
| P11 | Public APIs only, on the current iOS. Use each framework for its purpose and say so in the description (2.5.1). | 11 |
| P12 | No downloading or running code that adds or changes features (2.5.2). | 11 |
| P13 | Background modes only for their intended use (audio, location, VoIP...) (2.5.4). | 8, 11 |
| P14 | Works on IPv6-only networks (2.5.5). Use URLSession and hostnames, never hard-coded IPv4. | 8, 11 |
| P15 | Do not change the volume or silent switch behavior or block links to other apps (2.5.9). | 11 |
| P16 | Recording camera, microphone or screen: explicit consent and a visible or audible indicator (2.5.14). | 11 |
| P17 | Widgets, extensions and notifications relate to the app (2.5.16). | Extend |
| P18 | Ads: only in the main app, fit the age rating, clearly labeled, easy close button, a way to report an ad (2.5.18). | 4 |

## E. Business and payments (3.x)

| ID | Rule | Step |
|---|---|---|
| B1 | Unlocking features, content, levels, currency, subscriptions or "pro" **must** use in-app purchase. No license keys, QR codes, crypto or own payment for digital goods (3.1.1). | 1, 12 |
| B2 | Restorable purchases (non-consumables, subscriptions) need a visible **Restore Purchases** button (3.1.1). | 12 |
| B3 | Currency or credits bought with IAP never expire (3.1.1). | 12 |
| B4 | Loot boxes and random items: show the odds before purchase (3.1.1). | 12 |
| B5 | Free trial of a non-subscription app: a non-consumable IAP at price 0 named "XX-day Trial", and before it starts say how long, what stops and what it will cost (3.1.1). | 12 |
| B6 | No buttons, links or calls to action to buy outside the app, except where an entitlement or the US storefront rules allow it (3.1.1(a), 3.1.3). Keep it simple: no external purchase links. | 7, 12 |
| B7 | Subscriptions give ongoing value, last at least 7 days, and work on all the user's devices (3.1.2(a)). | 1, 12 |
| B8 | **Before asking someone to subscribe, describe clearly what they get for the price** (3.1.2(c)). The paywall shows: the title of the subscription, its length, the price and the price per period, what is included, and, for a trial, its length and what is charged after. The billed amount is the most prominent price. A per-week or per-day breakdown may not be larger than the real price. | 7, 12 |
| B9 | The paywall and the App Store description link to the **Terms of Use (EULA)** and the **Privacy Policy**. Use Apple's standard EULA or your own (set in App Store Connect). | 12, 16 |
| B10 | Upgrades and downgrades are seamless, and a user cannot subscribe to two versions of the same thing by accident (3.1.2(b)). Put all tiers in one subscription group. | 12 |
| B11 | Moving a paid app to subscriptions must not take away what existing buyers paid for (3.1.2(a)). | Extend |
| B12 | Never force a rating, review, other app download, sharing, contacts upload or notification permission to unlock content or what a subscription pays for (3.1.2(a), 3.2.2(x), 5.1.2(i)). | 7 |
| B13 | No apps made mainly to show ads; no fake ad clicks (3.2.2(iii)). | 1 |
| B14 | Pricing is the developer's choice, but rip-off prices are rejected (intro to section 3). | 1 |
| B15 | Do not monetize built-in capabilities: charging for push notifications, camera or iCloud storage is not allowed (4.10). | 1 |
| B16 | Apple Pay / recurring payments in the app for physical goods: state renewal, what is provided, charges, how to cancel (4.9). | 12 |

## F. Design (4.x)

| ID | Rule | Step |
|---|---|---|
| D1 | Original idea and design. No copy of a popular app with a new name or small UI changes. No other developer's icon, brand or product name in the icon or name without permission (4.1). | 3, 10 |
| D2 | **Minimum functionality**: more than a repackaged website, useful, "app-like", with lasting value. Not mainly marketing, ads, web clippings or link lists (4.2, 4.2.2). | 1, 3 |
| D3 | Works on its own, without installing another app. A large first download is disclosed with its size and needs a tap first (4.2.3). | 11 |
| D4 | Saturated categories (flashlight, simple timers, wallpapers, sound boards, fortune telling, dating) need a clearly better or different experience (4.3(b)). | 3 |
| D5 | Extensions include some functionality and no ads or IAP inside the extension (4.4). | Extend |
| D6 | Push notifications are not required for the app to work, never carry sensitive data, and are used for marketing only after an explicit opt-in in the app's UI, with an opt-out (4.5.4). | 7, 8, 11 |
| D7 | Apple emoji only as Unicode text, never as images (4.5.6). | 10 |
| D8 | **Login services:** if the main account can be made with a third-party login (Google, Facebook...), also offer an equivalent login that limits data to name and email, lets users hide their email and does not track for ads without consent. Sign in with Apple meets this (4.8). | 4, 11 |
| D9 | Chatbots, mini apps and plug-ins not in the binary: privacy rules, filter/report/block, IAP for digital goods (4.7). | 4 |

## G. Legal and privacy (5.x)

| ID | Rule | Step |
|---|---|---|
| L1 | **Privacy policy**: a link in App Store Connect and inside the app, easy to find. It says what is collected, how, all uses, which third parties receive data (RevenueCat included), how long it is kept, and how to delete it (5.1.1(i)). | 4, 7, 16 |
| L2 | **Consent and permissions**: ask before collecting data. Purpose strings (`NS...UsageDescription`) say clearly why, in the app's language. Paid features never depend on granting access to data. Users can withdraw consent (5.1.1(ii)). | 4, 11 |
| L3 | **Minimize**: ask only for what the core needs. Use the Photos picker (`PhotosPicker`) and the Contacts picker instead of full access where possible (5.1.1(iii)). | 4, 11 |
| L4 | Respect a "no": the app keeps working, with a fallback (for example, typing an address when Location is denied). Never ask for an unrelated permission (5.1.1(iv)). | 11 |
| L5 | **Login only if needed**: let people use the app without an account unless the account is core. Never ask for personal data the core does not need (5.1.1(v)). | 1, 7 |
| L6 | **Account deletion**: an app that creates accounts lets people start deleting the account **inside the app**, easy to find (usually account settings). It deletes the account and its personal data, not just deactivates. No phone call or email needed. If a website must finish it, link straight to that page. Say how long it takes. Tell subscribers that billing continues through Apple, and offer `showManageSubscriptions`. With Sign in with Apple, revoke the token through the REST API (5.1.1(v)). | 4, 7, 8, 11 |
| L7 | Social login tokens stay on the device; give a way to disconnect (5.1.1(v)). | 11 |
| L8 | Regulated fields (banking, health care, gambling, crypto, air travel, legal cannabis) must be submitted by the company that provides the service, not by an individual (5.1.1(ix)). | Setup, 4 |
| L9 | Name and email may be asked only as optional, unless the core needs them (5.1.1(x)). | 7 |
| L10 | **Sharing**: disclose each third party that receives data, **including third-party AI services**, and get explicit permission before sending personal data to them (5.1.2(i)). | 4, 7 |
| L11 | **Tracking** (linking data with other companies' data for ads, or sharing with a data broker) needs App Tracking Transparency permission first. Never require tracking, notifications or location to unlock features or rewards (5.1.2(i)). | 4 |
| L12 | Data collected for one purpose is not reused for another without new consent; no secret profiles (5.1.2(ii), (iii)). | 4 |
| L13 | No contact databases from Contacts or Photos; no list of installed apps for analytics or ads (5.1.2(iv)). | 4 |
| L14 | HealthKit and other health data: never for ads or data mining, never stored in iCloud, only to improve health (5.1.3). | 4 |
| L15 | Location: only when relevant, explain why, and do not make the app useless without it (5.1.5). | 4 |
| L16 | Intellectual property: no third-party trademarks, copyrighted images, music or fonts without a license; do not suggest Apple endorses the app (5.2). | 10, 13 |
| L17 | Gambling, VPN, device management: need special licenses or an organization account (5.3, 5.4, 5.5). | 1 |

## H. Privacy manifest and privacy label (upload requirements)

| ID | Rule | Step |
|---|---|---|
| M1 | The app has a `PrivacyInfo.xcprivacy` file (Xcode: File > New > File > App Privacy) in the app target. Keys: `NSPrivacyTracking` (bool), `NSPrivacyTrackingDomains` (array), `NSPrivacyCollectedDataTypes` (array), `NSPrivacyAccessedAPITypes` (array). | 11, 15 |
| M2 | Each "required reason" API that the app's code uses is declared with an approved reason, or the upload is rejected (since 2024-05-01). The common ones: | 15 |
| | `NSPrivacyAccessedAPICategoryUserDefaults`: **CA92.1** (the app reads and writes its own defaults). Any `@AppStorage` or `UserDefaults` needs it. `1C8F.1` for an App Group shared with extensions. | |
| | `NSPrivacyAccessedAPICategoryFileTimestamp`: **C617.1** (files in the app's container), DDA9.1 (show the time to the user), 3B52.1 (files the user picked). | |
| | `NSPrivacyAccessedAPICategorySystemBootTime`: **35F9.1** (measure time between events in the app). | |
| | `NSPrivacyAccessedAPICategoryDiskSpace`: **E174.1** (check there is space before writing), 85F4.1 (show it to the user). | |
| | `NSPrivacyAccessedAPICategoryActiveKeyboards`: 3EC4.1 (custom keyboard app), 54BD.1 (adapt the UI). | |
| | Check the codes against https://developer.apple.com/documentation/bundleresources/describing-use-of-required-reason-api before submitting. | |
| M3 | Third-party SDKs bring their own privacy manifests. Check with Xcode: Product > Archive > Organizer > right-click the archive > **Generate Privacy Report**. The report must list every data type of the privacy label. | 15 |
| M4 | **Privacy label** (App Store Connect > App Privacy): declare all data that the app **or any SDK** sends off the device, by category (Contact Info, Health & Fitness, Financial Info, Location, Sensitive Info, Contacts, User Content, Browsing History, Search History, Identifiers, Purchases, Usage Data, Diagnostics, Surroundings, Body, Other) and purpose (Third-Party Advertising, Developer's Advertising or Marketing, Analytics, Product Personalization, App Functionality, Other), linked to identity or not, used for tracking or not. | 4, 16 |
| M5 | **RevenueCat as a tracker** collects purchase history. Declare at least **Purchases > Purchase History** for **Analytics** and **App Functionality**. With a custom app user ID (a random UUID), also **Identifiers > User ID**. Linked to identity: No, unless the ID connects to an email or account. Tracking: No (RevenueCat does not track across apps by itself). Check https://www.revenuecat.com/docs/platform-resources/apple-platform-resources/apple-app-privacy before submitting. | 12, 16 |
| M6 | The privacy label, the privacy manifest and the privacy policy say the same thing. | 15 |

## I. The most common rejections for an indie subscription app

Check these again in step 15. They are the usual reasons for a first rejection.

1. Paywall without the price per period, the renewal terms, Terms of Use and Privacy links, or with a per-week price larger than the billed price (B8, B9).
2. No Restore Purchases button (B2).
3. IAP products not submitted with the build, or "Missing Metadata" in App Store Connect, so the reviewer cannot buy (S4).
4. Account creation without in-app account deletion (L6).
5. A login wall for an app that does not need one, or no demo account in the review notes (L5, S3).
6. Purpose strings that say only "This app needs access to your camera" (L2).
7. Screenshots of the paywall, a splash screen, or features not in the build (P2, P1).
8. The iPhone app breaks on iPad (P9).
9. Crashes or a blank screen on launch, often because the reviewer's network or region differs (S1).
10. Minimum functionality: a thin wrapper of a website or a single trivial feature (D2, D4).
11. Keywords or subtitle with competitor names, "free", or "best" (P3).
12. Sign-in with Google but no equivalent private option such as Sign in with Apple (D8).
13. Data sent to an AI API without telling the user and asking first (L10).
14. Privacy label that does not match the SDKs in the app (M4, M5).
15. Asking for a rating with a custom pop-up, or offering a reward for it (T4).
