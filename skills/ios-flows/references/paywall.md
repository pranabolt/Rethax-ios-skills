# Paywall rules (StoreKit 2 subscription or unlock)

Source: App Review Guidelines 3.1.1, 3.1.2, Schedule 2 of the Apple Developer Program License Agreement. These are the elements reviewers check. Missing one is a rejection.

## Must be on the paywall

1. **What the user gets**, specifically ("Unlimited habits, widgets, full history"), not "Premium features" (3.1.2(c)).
2. **For each option**: the name, the **billed price** and the **billing period** ("$29.99 per year"). Prices come from StoreKit (`product.displayPrice`), never typed in the copy, because they differ by country.
3. **The billed price is the most prominent price.** A per-month or per-week breakdown ("just $2.50/month") may be shown only smaller than the billed price, and labeled as an equivalent ("$29.99/year, about $2.50/month").
4. **Free trial terms**: the length and what happens after, in the same view as the button: "7 days free, then $29.99 per year." For an introductory price: the price, the length, then the regular price.
5. **Auto-renewal**: "Renews automatically until canceled. Cancel anytime in Settings at least 24 hours before it renews." Close to the button, readable size (not 8pt grey on grey).
6. **Restore Purchases** button (3.1.1).
7. **Terms of Use (EULA)** and **Privacy Policy** links, working (3.1.2, Schedule 2).
8. **A close button that is visible from the start**, with enough contrast, at least 44×44 pt tap area. Not delayed, not hidden.
9. **The button says what happens**: "Start 7-day free trial" or "Subscribe for $29.99/year", not just "Continue".

## Must not be on the paywall

- A countdown timer or "offer ends today" that is not real.
- A discount against a price that never existed ("~~$99~~ $29.99").
- A trial toggle that changes the price shown in a hidden way.
- A close button with guilt text.
- Claims of results you cannot prove.
- Links or buttons to buy on the web (3.1.1(a)).
- Price text written in copy instead of `displayPrice`.

## Where the paywall appears

- Recommended: after onboarding reaches the first win, then on tapping a paid feature, and from Settings.
- A paywall right at first launch, before the user sees anything, is allowed but costs trust and ratings; users can dismiss it, and the app must still work for the free part.
- The free part of the app works without buying (unless the brief says paid upfront).

## Paywall copy template (in flows.md)

```
### paywall
Job: show what Pro adds and let the user start the trial or close.
- Title: <benefit headline in the user's words>
- List: <3-4 benefits, each tied to a paid feature>
- Options (from StoreKit, displayPrice):
  - Yearly: "{price} per year" — sub-line "about {monthlyEquivalent} per month" (smaller)
  - Monthly: "{price} per month"
- Trial line (if eligible): "{n} days free, then {price} per year."
- Button: "Start {n}-day free trial" / "Subscribe"
- Renewal line: "Renews automatically until canceled. Cancel anytime in Settings at least 24 hours before renewal."
- Links: "Restore Purchases" · "Terms of Use" · "Privacy Policy"
- Close: X, top left, visible from the start
- Not eligible for trial: button "Subscribe", no trial line
- Error: "The purchase didn't go through. You weren't charged. Try again." 
- Pending (Ask to Buy): "Waiting for approval. You'll get access when it's approved."
```
