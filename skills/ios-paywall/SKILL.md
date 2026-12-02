---
name: ios-paywall
description: "Step 12 of 17 of the ios- skills. Connects real in-app purchases with StoreKit 2 in the app's own code (Product.products, purchase with appAccountToken, verification, Transaction.updates listener, currentEntitlements, finish, AppStore.sync restore, manage subscriptions, intro offer eligibility, pending and refunds) and adds RevenueCat only as a revenue tracker (purchasesAreCompletedBy .myApp, StoreKit 2, recordPurchase). Writes a StoreKit configuration test plan, guides the App Store Connect and RevenueCat setup click by click, and checks the paywall against every App Review payment rule. Writes appdev/paywall.md. Use when the user says \"/ios-paywall\", \"StoreKit\", \"in-app purchase\", \"subscriptions\", \"RevenueCat\", \"connect the paywall\", or after ios-build. Requires a done step 11. A free app skips it."
disable-model-invocation: true
---

# ios-paywall

Step 12 makes the paywall real. Purchases run through StoreKit 2 in your own code. RevenueCat only watches and reports revenue; it never makes or finishes a purchase. Then we test every purchase path before App Review does.

First read [../ios-status/references/conventions.md](../ios-status/references/conventions.md), [references/storekit2.md](references/storekit2.md), [references/revenuecat.md](references/revenuecat.md) and [../ios-flows/references/paywall.md](../ios-flows/references/paywall.md).

## CRITICAL

- Run `progress.py start paywall`. If `BLOCKED`, stop. If `brief.md` says `Business model: free`, tell the user this step does not apply, and run `progress.py skip paywall --reason "free app, no purchases"` after they agree.
- **StoreKit 2 makes all purchases.** No RevenueCat `purchase()`, no RevenueCat paywalls (`RevenueCatUI`), no other payment method for digital goods (B1, B6).
- **The app finishes every transaction** (`await transaction.finish()`), only after the content is unlocked. RevenueCat is configured with `purchasesAreCompletedBy: .myApp`.
- **Entitlements come from StoreKit** (`Transaction.currentEntitlements`), checked at launch and on `Transaction.updates`. Never from a `UserDefaults` flag alone.
- **Prices come from StoreKit** (`displayPrice`, `subscription.subscriptionPeriod`), never typed.
- **Every element of the paywall rules is present** (billed price most prominent, period, renewal line, trial terms, Restore, Terms, Privacy, visible close). Check them on the screenshot, not only in code.
- **Fetch the RevenueCat docs** before writing the tracker code (https://www.revenuecat.com/docs/migrating-to-revenuecat/sdk-or-not/finishing-transactions). If the API changed, follow the docs.
- **Existing purchase code.** If the app already sells something (StoreKit 1, StoreKit 2, or RevenueCat making the purchases), read it first and keep the same product IDs. Existing customers must keep every unlock: test a restore with an existing purchase before and after the change. Moving from RevenueCat-made purchases to StoreKit 2 + RevenueCat tracking changes who finishes transactions: switch in one release, run `syncPurchases()` once for existing customers (see revenuecat.md), and watch the RevenueCat dashboard after release.
- Never ask for, store or commit App Store Connect keys or `.p8` files. The user uploads them to RevenueCat themselves.

## Workflow

```
- [ ] Step 1: Gate and read
- [ ] Step 2: Explain
- [ ] Step 3: App Store Connect setup (the user, with exact clicks)
- [ ] Step 4: StoreKit 2 code
- [ ] Step 5: RevenueCat tracker (the user sets up the dashboard)
- [ ] Step 6: Local test with a StoreKit configuration file
- [ ] Step 7: Paywall check on screenshots
- [ ] Step 8: Write paywall.md, mark done
```

### Step 1: Gate and read

Read `brief.md` (products), `compliance.md` (payments, RevenueCat), `flows.md` (paywall, settings), `app.md`, and the paywall UI code from step 11.

### Step 2: Explain

> Step 12 of 17: paywall and StoreKit 2. I connect real purchases with Apple's StoreKit 2, and add RevenueCat only to track your revenue. Then we test buying, cancelling, restoring, refunds and expiry in the Simulator, so App Review finds nothing broken.

### Step 3: App Store Connect setup

Give the user this list, then ask: "Tell me when the products exist in App Store Connect, or if anything is unclear." See [references/storekit2.md](references/storekit2.md) "App Store Connect" for the exact clicks:

1. Agreements, Tax, and Banking: the **Paid Apps** agreement is active (otherwise products do not load).
2. The app record exists with the bundle ID of `app.md`.
3. One subscription group with the products of `brief.md` (IDs exactly as written), prices, intro offer, and for each product: a display name, a description, and a **review screenshot** of the paywall (use one from step 11).
4. Non-subscription products (non-consumable, consumable) the same way.

### Step 4: StoreKit 2 code

After a checkpoint, write `Store/Store.swift` and `Store/AppUser.swift` from [references/storekit2.md](references/storekit2.md), with the product IDs of `brief.md`. Connect the paywall UI of step 11: products, intro offer eligibility, purchase, pending, cancel, errors, Restore, Manage subscription (`.manageSubscriptionsSheet(isPresented:)`), and the locked states of paid features. Start the `Transaction.updates` listener at app launch. Build until `BUILD SUCCEEDED`.

### Step 5: RevenueCat tracker

1. The user adds the package (or you, after a yes): `https://github.com/RevenueCat/purchases-ios-spm.git`, Up to Next Major from `5.0.0`, product **RevenueCat** only.
2. Write `Store/RevenueTracking.swift` from [references/revenuecat.md](references/revenuecat.md). Configure it at launch, before the listener starts. Call `record` after each successful purchase.
3. Give the user the dashboard steps of [references/revenuecat.md](references/revenuecat.md) (project, app, In-App Purchase key, server notifications, public SDK key). Ask for the **public** SDK key (`appl_...`) only. Put it in `Store/RevenueTracking.swift`.
4. Update the privacy manifest and `compliance.md` if the data differs from the plan (M5).
5. Build until `BUILD SUCCEEDED`.

### Step 6: Local test

Ask the user to create a StoreKit configuration file synced with App Store Connect (Xcode: File > New > File > StoreKit Configuration File > "Sync this file with an app in App Store Connect"), save it as `Products.storekit`, and select it in the scheme (Product > Scheme > Edit Scheme > Run > Options > StoreKit Configuration). Then run the test plan of [references/storekit2.md](references/storekit2.md) with them: success, cancel, pending (Ask to Buy), restore on a fresh install, refund (Debug > StoreKit > Manage Transactions), expiry and renewal (fast renewal rate), intro offer used once, a different storefront price. Take a screenshot of the paywall for each state and read it.

Then automate what can be automated: unit tests for the entitlement logic (which product IDs unlock what, expiry and revocation lock again, consumable credits are added once per transaction ID), and UI tests that open the paywall from each entry point and check every required element is present (price, renewal line, Restore, Terms, Privacy, close). For StoreKit purchases in tests, use the StoreKit configuration file in the test scheme or `SKTestSession` (StoreKitTest). Run `sim.py test`; all tests must pass.

Also ask them to test once on a real iPhone with a Sandbox account (Settings > Developer > Sandbox Apple Account) and check that the purchase shows in the RevenueCat dashboard (sandbox data toggle on).

### Step 7: Paywall check

Take screenshots of the paywall (eligible for trial, not eligible; light and dark; `accessibility-extra-large` text) with `ios-sim`. Read each one and check every line of the "Must be on the paywall" list. Fix and re-shoot until all pass.

### Step 8: Write and mark done

Write `appdev/paywall.md`:

```markdown
# Paywall and purchases

- Products: <id, type, price, group> (in App Store Connect: yes)
- StoreKit 2: Store.swift, listener at launch, finish after unlock, entitlements from currentEntitlements
- RevenueCat: SDK <version>, purchasesAreCompletedBy .myApp, StoreKit 2, appUserID = AppUser UUID, recordPurchase after purchase; dashboard: IAP key uploaded <yes>, notifications <yes/no>
- Last build: BUILD SUCCEEDED (<date>)
- Tests: TEST SUCCEEDED (<n> tests, incl. <k> paywall tests)

## Test results
| Case | Result | Screenshot |
|---|---|---|
| Purchase yearly with trial | pass | appdev/build/shots/paywall-trial.png |

## Paywall rules
| Rule | Pass | Where |
|---|---|---|
| Billed price most prominent | yes | ... |
```

Run `progress.py done paywall`.

> Purchases work and are tracked in RevenueCat. Details in `appdev/paywall.md`.
>
> Next we make the app icon and the App Store screenshots from the real app.
>
> Next: step 13 of 17: icon and screenshots, /ios-assets

## Files

| Reads | Writes |
|---|---|
| `brief.md`, `compliance.md`, `flows.md`, `app.md`, paywall UI code | `Store/*.swift`, paywall wiring, `PrivacyInfo.xcprivacy` (if changed), `appdev/paywall.md` |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
