---
name: ios-offer
description: "Step 1 of 17 of the ios- skills. Decides what the iOS app is for before any research: who it is for, the one job it does, the core loop, the business model (free, paid upfront, subscription, non-consumable unlock, consumables) and the StoreKit 2 product plan (product IDs, prices, trial, what is free and what is paid). Checks the model against App Review rules (in-app purchase for digital unlocks, subscriptions with ongoing value, no paid push or camera). Writes appdev/brief.md. Use when the user says \"/ios-offer\", \"what's the offer\", \"how should my app make money\", \"pricing for my app\", \"free or subscription\", or after ios-new-app. Requires a done setup step."
disable-model-invocation: true
---

# ios-offer

Step 1 decides the job of the app and how it earns, before the research. The research, the copy, the paywall and the store page all follow from these answers.

First read [../ios-status/references/conventions.md](../ios-status/references/conventions.md).

## CRITICAL

- Run `python3 <skills>/ios-status/scripts/progress.py start offer`. If it prints `BLOCKED`, stop and tell the user what to run.
- **One job.** The brief names one main job. A list of five equal jobs makes a vague app and a vague store page.
- **Money rules (from app-review-rules.md):**
  - B1: every digital unlock is an in-app purchase. No license keys, codes, web checkout or crypto for digital goods.
  - B7: a subscription needs ongoing value (new content, sync, a service, regular updates). A one-time tool with no ongoing cost should be a one-time unlock. Say this plainly if the user picks a subscription for such an app.
  - B15: never charge for push notifications, the camera or iCloud storage themselves.
  - B13, D2: not an app made mainly to show ads; not a thin web wrapper.
  - L5: no login wall unless the account is core.
- Suggest answers from `app.md`, `features.md`, the code and the App Store page. The user confirms or corrects.

## Workflow

```
- [ ] Step 1: Gate and read
- [ ] Step 2: Explain the step
- [ ] Step 3: The job and the user (one question per message)
- [ ] Step 4: The business model
- [ ] Step 5: The product plan
- [ ] Step 6: Confirm and write brief.md
- [ ] Step 7: Mark done and point to step 2
```

### Step 1: Gate and read

Run the gate. Read `appdev/app.md` and `appdev/features.md`. If the app is live, read its App Store page (price, in-app purchase list). If the code has `Product.products(for:)`, take the product IDs.

### Step 2: Explain

> Step 1 of 17: offer. We decide what your app is for and how it earns, before the research. Your paywall, store page and copy all follow from this, and Apple has rules about how an app may charge, so we check them now, not after you build.

### Step 3: The job and the user

Ask one at a time, with a suggested answer each time:

1. **Who is it for?** A specific person in a specific situation ("runners training for a first marathon", not "fitness people").
2. **The one job.** "When <situation>, I want to <job>, so I can <outcome>."
3. **The core loop.** What the user does each time they open the app, in one line, and how often (daily, weekly, when X happens).
4. **The first win.** What the user gets in the first minute. Onboarding will aim at this.

### Step 4: The business model

Show the options that fit, with your recommendation and its reason:

| Model | Fits when | StoreKit 2 type |
|---|---|---|
| Free | a hobby app, a companion to a free service | none |
| Paid upfront | a tool with a clear one-time value; few buy without trying | paid app (no IAP) |
| Free + one-time unlock | a tool; the free part shows the value | non-consumable |
| Free + subscription | ongoing value: content, sync, service, steady updates | auto-renewable subscription (one group) |
| Consumables | credits that are used up (AI generations, exports) | consumable (never expires, B3) |

Rules to say with the options: a subscription needs ongoing value (B7); a free trial of a subscription is set in App Store Connect as an introductory offer; a trial of a one-time unlock is a free non-consumable named "XX-day Trial" (B5).

### Step 5: The product plan

For a paid model, agree on:

- **Free part:** what a free user can do (enough to see the first win).
- **Paid part:** what the purchase unlocks, from `features.md`.
- **Products:** for each, the product ID (`<bundle id>.<name>`, for example `com.ana.habit.pro.yearly`), the type, the price, the period, and the trial. Recommend at most two subscription options (yearly and monthly, or yearly and weekly) in **one** subscription group (B10).
- **Price check:** compare with two or three similar apps; a clear rip-off price is rejected (B14). Step 3 checks the competitors in depth.

### Step 6: Confirm and write

Show the brief and wait for a yes. Write `appdev/brief.md`:

```markdown
# Brief: <App>

## Who and why
- **For:** <person in situation>
- **Job:** When <situation>, I want to <job>, so I can <outcome>.
- **Core loop:** <what they do each time>, <how often>
- **First win:** <what they get in the first minute>

## Money
- **Business model:** <free | paid upfront | free + one-time unlock | free + subscription | consumables>
- **Why this model:** <one line, incl. ongoing value for a subscription>
- **Free:** <what free users get>
- **Paid:** <what the purchase unlocks>

| Product ID | Type | Price (USD tier) | Period | Trial / intro offer | Subscription group |
|---|---|---|---|---|---|
| com.ana.habit.pro.yearly | auto-renewable | 29.99 | 1 year | 7-day free trial | Pro |

## Rules checked
- B1 in-app purchase for digital unlocks: <ok>
- B7 ongoing value (subscription only): <reason>
- B15 no paid system features: <ok>
- L5 login only if core: <ok / why the account is core>
```

`Business model:` must be exactly one of the values above: the gate reads it (a free app may skip steps 12 and 17).

### Step 7: Mark done

Run `progress.py done offer`. Then:

> Saved in `appdev/brief.md`.
>
> Next we find out how your users talk about this problem, in their own words, from App Store reviews and forums. The copy and the store page will use those words.
>
> Next: step 2 of 17: research, /ios-research

## Files

| Reads | Writes |
|---|---|
| `appdev/app.md`, `appdev/features.md`, the code, the App Store page | `appdev/brief.md` |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
