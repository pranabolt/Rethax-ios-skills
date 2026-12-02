# Screens and their format

## Screens most apps need

| id | Screen | Notes |
|---|---|---|
| `onboarding-1..n` | Onboarding | 2 to 4 screens, from the plan of the story; ends at the first win. Skippable. No account unless core. |
| `permission-<name>` | Permission pre-prompt | before each system prompt: why, what you get, "Allow" / "Not now" |
| `home` (or the core screen) | The core loop | the main action is the biggest thing on screen |
| `empty-<screen>` | Empty states | what to do first, one button |
| `detail`, `edit`, ... | Core screens | from `features.md` |
| `paywall` | Paywall | see paywall.md |
| `settings` | Settings | see below |
| `delete-account` | Delete account | only with accounts (L6) |
| `ai-consent` | AI data consent | only with a third-party AI (L10) |
| `error-offline` | Offline / error | what happened, what to do |

## Settings must have (from compliance.md)
- Subscription: status ("Pro, renews on {date}" / "Free"), **Manage subscription** (`.manageSubscriptionsSheet`), **Restore Purchases**
- **Privacy Policy** (link), **Terms of Use** (link)
- **Contact support** (mail or support URL), app version
- **Delete account** (with accounts), with: what is deleted, how long, "Your subscription is billed by Apple. Cancel it in Manage subscription, or it will continue." and an immediate delete option
- Notifications on/off, if the app sends them
- Rate the app (opens the App Store review page: `https://apps.apple.com/app/id<id>?action=write-review`), never with a reward

## Purpose strings
Specific: what the app accesses, why, and an example. In the app's language.
- Bad: "This app needs access to your photos."
- Good: "Tally uses the photo you pick as the cover image of a habit. It stays on your iPhone."

## Format in flows.md

````markdown
# Flows: <App>

## Map
```
TabView
├─ today (home)
│  ├─ habit-detail (push)
│  └─ new-habit (sheet)
├─ history
└─ settings
   └─ paywall (sheet)
Launch → onboarding-1 → onboarding-2 → permission-notifications → today
```

## Screens

### today
Job: check in on today's habits with one tap.
Free/paid: free (up to 3 habits); paid: unlimited
- Nav title: "Today"
- Row: "{habit name}" — subtitle "{n}-day streak"
- Main action: tap the circle → done (haptic, checkmark)
- Toolbar: "+" → new-habit (free and at 3 habits → paywall)
- Empty state: title "Start with one habit", body "Pick something small you want to do every day.", button "Add a habit" → new-habit
- Error: none

### ...

## Purpose strings
| Key | Text |
|---|---|
| NSPhotoLibraryUsageDescription | ... (only if full library access is truly needed; prefer PhotosPicker, which needs no permission) |

## Notifications
| When | Text | Opt-in |
|---|---|---|
| daily at the user's time | "Time for {habit}." | asked after the first habit |

## Rating prompt
After: <the 3rd completed day>, with `requestReview`. Never at launch, never with a reward.

## Compliance placement
| Item (compliance.md) | Screen |
|---|---|
| Privacy Policy link | settings, paywall |
| Terms of Use link | settings, paywall |
| Restore Purchases | settings, paywall |
| Manage subscription | settings |
| Delete account | settings → delete-account |
````
