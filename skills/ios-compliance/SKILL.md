---
name: ios-compliance
description: "Step 4 of 17 of the ios- skills. Makes the compliance plan of the iOS app before any copy or code. Goes through the App Review rules that apply to this app (data collected, permissions and purpose strings, accounts and in-app account deletion, Sign in with Apple, StoreKit 2 purchases, RevenueCat tracking, third-party AI, user content, kids, health, ads, notifications, age rating) and decides the privacy policy, the privacy label, the privacy manifest entries and the in-app items that must exist. Writes appdev/compliance.md, which every later step checks its work against. Use when the user says \"/ios-compliance\", \"App Store rules for my app\", \"privacy plan\", \"what do I need for App Review\", or after ios-competitors. Requires a done step 3."
disable-model-invocation: true
---

# ios-compliance

Step 4 lists the Apple rules that apply to this app, and turns each one into something concrete to build or write: a button, a purpose string, a line in the privacy policy, a row in the privacy label. Each later step reads `compliance.md` and checks its work against it, so the app is built right the first time and step 15 only confirms.

First read [../ios-status/references/conventions.md](../ios-status/references/conventions.md) and [../ios-status/references/app-review-rules.md](../ios-status/references/app-review-rules.md).

## CRITICAL

- Run `progress.py start compliance`. If `BLOCKED`, stop.
- **Fetch the guidelines first** (https://developer.apple.com/app-store/review/guidelines/). If the "last updated" date is later than 2026-10-16, read what changed and tell the user. Follow the page over the reference.
- **The app's real data, not a template.** Each data row comes from the code, the SDKs in `app.md`, or the plan in `features.md`. Never declare less than the app collects. Declaring more than needed is safe but makes the label look worse, so be exact.
- **This is not legal advice.** Say once that the user is responsible for their privacy policy and the laws where they sell (GDPR in the EU, CCPA in California, children's laws), and that a lawyer can review it. Do not repeat it in every message.
- If the app is in a regulated field (L8) and the developer account is individual, the plan must say: change to an organization account before submitting.

## Workflow

```
- [ ] Step 1: Gate, read, fetch the guidelines
- [ ] Step 2: Explain
- [ ] Step 3: The data map
- [ ] Step 4: Go through the rule areas (one question per message)
- [ ] Step 5: Privacy policy, terms, support
- [ ] Step 6: Confirm, write compliance.md, mark done
```

### Step 1: Gate and read

Read `app.md` (accounts, SDKs, regulated field), `brief.md` (business model, products), `features.md` (data each feature touches), `competitors.md`. Scan the code, if any, for: `Info.plist` usage strings, entitlements, `UserDefaults`/`@AppStorage`, file timestamps (`creationDate`, `modificationDate`, `attributesOfItem`), `systemUptime`, disk space APIs, network calls (each host), and each SDK in `Package.resolved`.

### Step 2: Explain

> Step 4 of 17: compliance plan. Before we write copy or code, we list exactly which Apple rules apply to your app, and what each one needs: a button, a sentence, a setting. Then the later steps build them in, and your review has no surprises.

### Step 3: The data map

Make one table of every piece of data that leaves the device, or that the app reads from a protected source. Use [references/plan.md](references/plan.md). **RevenueCat is always in it** (purchase history; and a user ID, because the app passes its own UUID; see M5). Show the table and ask: "Does your app send anything else off the phone?"

### Step 4: The rule areas

Go through each area that applies, one question at a time, and decide the concrete item. Skip areas that do not apply, and say in one line why.

| Area | Rules | The decision to make |
|---|---|---|
| Permissions | L2, L3, L4, L15 | each permission, its purpose string (specific: what, why, example), when it is asked (at the moment of use, not at launch), and the fallback when denied |
| Accounts | L5, L6, L7, D8, S3 | account needed or not; if yes: Sign in with Apple when there is a third-party login; the delete-account flow (where, what it deletes, how long, subscription warning); the demo account for App Review |
| Payments | B1 to B10 | product list from the brief; paywall items (price per period, renewal, trial terms, Restore, Terms and Privacy links); where the paywall appears; no external purchase links |
| RevenueCat | M5, L1, L10 | tracking-only setup; the privacy label rows; one line in the privacy policy that names RevenueCat as a processor of purchase data |
| Third-party AI | L10, C2 | which service, what data is sent, the consent screen before the first send, the privacy policy line; AI-generated content shown to others counts as user content |
| User content | C2, T12 | filter, report, block, contact; how fast reports are handled |
| Notifications | D6 | ask at a moment of value; no marketing pushes without an in-app opt-in and opt-out |
| Tracking and ads | L11, P18 | none (the default with RevenueCat-only), or ATT and the ad rules |
| Kids, health, location | C3, C4, L14, L15 | only if they apply |
| Age rating | P8 | a first answer to the age-rating questions (4+, 9+, 13+, 16+, 18+); step 16 confirms |
| Privacy manifest | M1, M2 | each required-reason API category with its reason code, from the code scan |

### Step 5: Privacy policy, terms, support

The app needs three public URLs before submission (S2, L1, B9):

- **Privacy policy URL** (required). Must say what is collected, how, why, which third parties (RevenueCat, any AI service), retention, and how to delete. Offer to draft it from the data map, in plain words, as `appdev/legal/privacy-policy.md`, for the user to publish on their site (or a free host such as a GitHub Pages site or a Notion page).
- **Terms of Use**: Apple's standard EULA (https://www.apple.com/legal/internet-services/itunes/dev/stdeula/) or their own. With subscriptions, the paywall and the description link to it.
- **Support URL** with a real way to contact the developer (C6).

Record each URL, or `[OPEN] publish privacy policy` if it is not live yet. The gate blocks until there is a value: the user can publish it now or write the planned URL and publish it before step 15 (step 15 checks that it loads).

### Step 6: Confirm, write, mark done

Show a short summary: the data map, the in-app items to build, the three URLs. Write `appdev/compliance.md` in the format of [references/plan.md](references/plan.md). Run `progress.py done compliance`.

> Saved in `appdev/compliance.md`. Every later step checks its work against it.
>
> Next we turn your research into the story your app tells: the one-liner, the promise, and the voice of all its text.
>
> Next: step 5 of 17: story, /ios-story

## Files

| Reads | Writes |
|---|---|
| `app.md`, `brief.md`, `features.md`, `competitors.md`, the code, the guidelines page | `appdev/compliance.md`, optionally `appdev/legal/privacy-policy.md` |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
