# Format of appdev/compliance.md

```markdown
# Compliance plan: <App>

Guidelines read: <date>, last updated <date on the page>.

## URLs
- **Privacy policy URL:** <https://...>
- **Terms of Use:** <Apple standard EULA | https://...>
- **Support URL:** <https://...> (contact: <email>)

## Data map
| Data | Apple category > type | Source | Sent to | Purpose | Linked to user | Tracking |
|---|---|---|---|---|---|---|
| Purchase history | Purchases > Purchase History | StoreKit 2 transactions | RevenueCat | Analytics, App Functionality | No | No |
| App user ID (random UUID) | Identifiers > User ID | the app | RevenueCat | Analytics, App Functionality | No | No |
| <example> Photos the user picks | User Content > Photos or Videos | PhotosPicker | OpenAI API | App Functionality | No | No |

Not collected: <list of categories, so step 16 can answer "No" quickly>

## Permissions
| Permission | Info.plist key | Purpose string | Asked when | If denied |
|---|---|---|---|---|
| Notifications | (none, runtime) | n/a | after the first habit is created, with a pre-prompt | reminders are off; the app works |

## Accounts
- Account: <none | own | Sign in with Apple | ...>
- Sign in with Apple needed (D8): <yes/no, why>
- Delete account (L6): <where in the app; what it deletes; how long; subscription note>
- Demo account for App Review (S3): <how it will be made; never a real person's data>

## Payments
- Products: <from brief.md>
- Paywall must show (B8, B9): title, price and period of each option, the billed amount as the largest price, trial length and the price after it, auto-renew until canceled, Restore Purchases, Terms of Use link, Privacy Policy link, a visible close button
- Where the paywall appears: <after onboarding, on a paid feature, in Settings>
- No external purchase links (B6)

## RevenueCat (tracking only)
- `purchasesAreCompletedBy: .myApp`, StoreKit 2; the app finishes transactions
- Privacy label rows: see data map
- Privacy policy names RevenueCat as a service provider for purchase data

## Third-party AI (L10)
<none | service, data sent, consent screen text, when it shows>

## User content (C2)
<none | filter, report, block, contact, response time>

## Notifications (D6)
<when asked; marketing pushes: none | opt-in in Settings>

## Tracking and ads (L11, P18)
None. No ATT prompt. <or details>

## Age rating (P8)
First answer: <4+ ...>, because <...>

## Privacy manifest (M1, M2)
- NSPrivacyTracking: false
- NSPrivacyTrackingDomains: []
- NSPrivacyAccessedAPITypes:
  - NSPrivacyAccessedAPICategoryUserDefaults: CA92.1 (`@AppStorage` for settings)
- NSPrivacyCollectedDataTypes: <same rows as the data map>

## In-app items to build (checked again in step 15)
- [ ] Settings > Privacy Policy link
- [ ] Settings > Terms of Use link
- [ ] Settings > Contact support
- [ ] Settings > Restore Purchases
- [ ] Settings > Manage subscription (`.manageSubscriptionsSheet`)
- [ ] <Settings > Delete account> (if accounts)
- [ ] <AI consent screen> (if AI)
- [ ] PrivacyInfo.xcprivacy in the app target
```
