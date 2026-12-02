# Store listing format and submission checklist

## Format of appdev/store-listing.md

````markdown
# Store listing: <App> <version>

Limits checked <date> at <URLs>.

```metadata
Name: Tally: Habit Tracker
Subtitle: Build streaks in one tap
Keywords: streak,routine,goal,daily,reminder,checklist,widget,progress,motivation
Promotional text: New: Home Screen widgets. Check in without opening the app.
```

## Description
<First 1–3 lines: the one-liner, because only they show before "more".>

<Pillar 1 as a short paragraph or bullet list, with the real features.>
<Pillar 2>
<Pillar 3>

<What is free and what Pro adds.>

<Subscription terms (subscription apps):>
Tally Pro is available as a yearly or monthly auto-renewing subscription. Payment is charged to your Apple Account at confirmation of purchase. The subscription renews automatically unless it is canceled at least 24 hours before the end of the current period. You can manage and cancel subscriptions in your App Store account settings.
Terms of Use: <URL>
Privacy Policy: <URL>

## What's New
<first version: leave empty>

## Fields
- Primary category: <>; secondary: <>
- Support URL: <>
- Marketing URL: <optional>
- Privacy Policy URL: <>
- Copyright: <year> <name>
- License agreement: Apple standard EULA | custom (<URL>)
- Price: <Free | tier>
- Availability: <countries>

## In-app purchases
| Product ID | Display name | Description | Review screenshot |
|---|---|---|---|

## App Privacy answers
| Data type | Collected | Purposes | Linked | Tracking |
|---|---|---|---|---|
| Purchases > Purchase History | Yes | Analytics, App Functionality | No | No |
| Identifiers > User ID | Yes | Analytics, App Functionality | No | No |

## Age rating
<answers per category> → expected <rating>

## Export compliance
Uses encryption: only exempt (HTTPS, Apple crypto). ITSAppUsesNonExemptEncryption = NO.

## Review notes
<App> helps <who> <job>.

How to test Pro: open the app, finish onboarding (3 screens), tap "+" on Today after 3 habits, or Settings > Tally Pro. Products: com.x.pro.yearly (7-day trial), com.x.pro.monthly, in the "Pro" group, submitted with this version.

Demo account: entered in the Sign-In Information fields. <or: No account needed.>

Permissions: Notifications are asked after the first habit, for daily reminders; the app works without them.

Third-party services: RevenueCat (purchase analytics only; all purchases use StoreKit).
````

## Description rules
- Max 4000 characters, plain text.
- The first lines matter most.
- No keyword lists, no competitor names, no prices in the text (prices differ by country; the store shows them).
- No claims you cannot prove; no ratings or review quotes.

## Submission checklist (the user does this in App Store Connect)

1. **Build**: in Xcode, set the version and a higher build number, Product > Archive, Organizer > Distribute App > App Store Connect > Upload. Wait for processing (email).
2. **TestFlight** (recommended): install the build on your iPhone, buy with a sandbox account, check RevenueCat sandbox data. Fix any crash before submitting.
3. **App Information**: name, subtitle, category, content rights, age rating questionnaire, license agreement.
4. **Pricing and Availability**.
5. **App Privacy**: privacy policy URL, the data answers, publish.
6. **Version page**: screenshots (iPhone required size; iPad if iPad app), promotional text, description, keywords, support URL, marketing URL, version, copyright.
7. **Build**: select the uploaded build; answer export compliance.
8. **In-App Purchases and Subscriptions**: select every product to submit with this version (status Ready to Submit, review screenshot added).
9. **App Review Information**: contact name, phone, email; sign-in info (demo account) or "Sign-in required" off; the review notes.
10. **Version Release**: manual or automatic after approval.
11. **Add for Review** > **Submit to App Review**.

If rejected: read the message in App Store Connect (Resolution Center), paste it into the chat, and we find the rule, the cause and the fix. Reply in the Resolution Center politely and specifically; appeal only with a clear reason.
