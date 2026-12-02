---
name: ios-measure
description: "Step 17 of 17, the last step of the ios- skills. Sets up how the user reads the iOS app's numbers after launch, without adding any analytics SDK: revenue, trials, conversion, MRR, churn and refunds in RevenueCat (tracking only), and impressions, product page views, downloads, conversion rate, retention, crashes and ratings in App Store Connect and Xcode Organizer. Defines the few numbers to watch, the targets, a weekly review, and what to change first when a number is low (store page, onboarding, paywall), with rules against review or ranking manipulation. Writes appdev/measure.md. Use when the user says \"/ios-measure\", \"track my revenue\", \"how is my app doing\", \"RevenueCat charts\", \"App Store analytics\", or after ios-store-listing. Requires a done step 16. A free app skips it."
disable-model-invocation: true
---

# ios-measure

Step 17 sets up how you read your numbers once the app is live, and what you change when a number is low. It adds no new SDK: RevenueCat shows the money, App Store Connect shows the funnel, Xcode Organizer shows crashes.

First read [../ios-status/references/conventions.md](../ios-status/references/conventions.md).

## CRITICAL

- Run `progress.py start measure`. If `BLOCKED`, stop. A free app may skip: `progress.py skip measure --reason "..."` after the user agrees (they can still use App Store Connect analytics).
- **No new tracking.** Do not add analytics, attribution or ad SDKs. If the user wants one, tell them it changes the privacy label and manifest and may need ATT, and that `/ios-compliance` must be redone (`progress.py reopen compliance`).
- **Growth rules (T4, T5, B12):** never buy reviews, ratings or downloads; never reward ratings; never ask friends to post reviews; never use download services or "keyword install" campaigns. Apple Search Ads and honest marketing are fine.
- The user reads the dashboards; you never log in for them.

## Workflow

```
- [ ] Step 1: Gate and read
- [ ] Step 2: Explain
- [ ] Step 3: The numbers to watch and their targets
- [ ] Step 4: Where each number lives (click paths)
- [ ] Step 5: The weekly review and the playbook
- [ ] Step 6: Write measure.md, mark done
```

### Step 1: Gate and read

Read `brief.md` (business model, products), `paywall.md` (RevenueCat setup), `app.md` (stage), `story.md`, `aso-brief.md`.

### Step 2: Explain

> Step 17 of 17: measure. We set up how you read your numbers after launch: money in RevenueCat, downloads and conversion in App Store Connect, crashes in Xcode. Then a short weekly routine, and what to change first when a number is low.

### Step 3: The numbers

Agree on 6 to 8 numbers, each with a first target the user picks (offer typical ranges for indie apps as a guide, and say they vary a lot by category):

| Funnel stage | Number | Where |
|---|---|---|
| Store page | Product page conversion rate (page views → downloads) | App Store Connect > Analytics |
| Store page | Search impressions by keyword (if available), Apple Search Ads popularity | ASC > Analytics > Sources; Search Ads |
| Activation | Day-1 and day-7 retention | ASC > Analytics > Retention |
| Paywall | Trial starts per download; paywall → trial | RevenueCat > Charts > Conversion to Trial / Initial Conversion |
| Revenue | Trial → paid, MRR, revenue, ARPU | RevenueCat > Charts |
| Retention | Churn, refunds, renewal rate | RevenueCat > Charts > Churn, Refund Rate |
| Quality | Crash rate, ratings average | Xcode > Organizer > Crashes; ASC > Ratings and Reviews |

### Step 4: Where it lives

Give the exact click paths for each (RevenueCat dashboard, App Store Connect > Analytics, Xcode Organizer, App Store Connect > Sales and Trends). Recommend turning on the RevenueCat weekly email, and the App Store Connect app on the phone for review notifications. If the user wants revenue events elsewhere (Slack, a sheet), RevenueCat webhooks and integrations exist; they send purchase data to that service, so it goes into the privacy policy.

### Step 5: Weekly review and playbook

A 15-minute weekly routine: read the numbers, compare with targets, pick **one** change, note it with the date. Use [references/playbook.md](references/playbook.md) for what to change when a number is low. Ratings: respond to reviews in App Store Connect; ask for ratings only with `requestReview` after a success moment.

### Step 6: Write and mark done

Write `appdev/measure.md` (numbers, targets, where, the routine, a change log table). Run `progress.py done measure`.

> All 17 steps are done. Your numbers and your weekly routine are in `appdev/measure.md`.
>
> For a new feature, a widget, or the next version, run `/ios-extend`. It runs the same checks on just the new part.

## Files

| Reads | Writes |
|---|---|
| `brief.md`, `paywall.md`, `app.md`, `story.md`, `aso-brief.md` | `appdev/measure.md` |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
