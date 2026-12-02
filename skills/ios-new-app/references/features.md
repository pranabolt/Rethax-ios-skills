# Collecting the features

## Sources, in this order

1. **The code.** SwiftUI views and their navigation (`NavigationStack`, `TabView`, `.sheet`), the models (`@Model`, Core Data entities), the services (network calls, HealthKit, notifications, widgets, App Intents), the purchase code (`Product.products(for:)` IDs), the `Info.plist` usage strings (each one means a feature that uses that data), the `.entitlements` file (iCloud, push, App Groups, HealthKit, Sign in with Apple).
2. **The App Store page**, if the app is live: the description, the screenshots, What's New, the in-app purchase list.
3. **The user.** What is planned, in beta, or behind a flag, and what users call each feature.

## What not to list

- Code that is never reachable from the UI. Ask about it: a dormant feature is a risk (T1). It must be removed or shipped visibly.
- DEBUG-only tools.

## Format of appdev/features.md

```markdown
# Features of <App>

| # | Feature | What the user does with it | Users call it | Free or paid | Status | Where in code |
|---|---|---|---|---|---|---|
| 1 | Daily check-in | Tap a habit to mark it done for today | "checking off" | free | shipped | `Views/TodayView.swift` |
| 2 | Streak history | See a 12-month grid of done days | "the calendar" | paid | shipped | `Views/HistoryView.swift` |
| 3 | Widgets | Check in from the Home Screen | "widget" | paid | planned | n/a |

## Data the features touch

- <Feature #>: <data> (for example: 4: HealthKit steps, read only)

## Notes

- <anything the user said that later steps need>
```

Status is `shipped`, `beta`, or `planned`. Free or paid is `free`, `paid`, or `n/a`.
