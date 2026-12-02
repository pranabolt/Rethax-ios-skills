---
name: ios-store-listing
description: "Step 16 of 17 of the ios- skills. Writes everything the user types into App Store Connect for the iOS app: name, subtitle, keywords, promotional text, description (with the subscription terms and Terms of Use link), what's new, category, URLs, copyright, the privacy label answers (from the data map, incl. RevenueCat), the age rating answers, the export compliance answer, the in-app purchase names, and the App Review notes with the demo account and how to reach every purchase. Checks all limits with a script. Then gives the submission checklist, click by click. The user submits; this skill never does. Writes appdev/store-listing.md. Use when the user says \"/ios-store-listing\", \"App Store description\", \"store listing\", \"review notes\", \"privacy label\", \"submit my app\", or after ios-review-checks. Requires a done step 15."
disable-model-invocation: true
---

# ios-store-listing

Step 16 writes every field of the App Store Connect submission, in one file, so the user copies and pastes, and nothing is invented under time pressure. It ends with the submission checklist.

First read [../ios-status/references/conventions.md](../ios-status/references/conventions.md) and [references/listing.md](references/listing.md).

## CRITICAL

- Run `progress.py start store-listing`. If `BLOCKED`, stop.
- **Fetch the field limits** (https://developer.apple.com/help/app-store-connect/reference/app-information and .../platform-version-information). Run `progress.py check-metadata appdev/store-listing.md` before marking done.
- **True and specific.** The description describes the app of this build (P1). No "#1", "best", awards, ratings or quotes you cannot prove (T9). No other platforms (P6). No competitor names (P3).
- **Privacy label = data map = privacy manifest** (M4, M6). Never answer "Data Not Collected" while RevenueCat is in the app.
- **Review notes are specific** (S5, 2.3.1(a)): how to reach each paid feature, the demo account, anything non-obvious (permissions, hardware, region). Never put the user's personal passwords in them: a dedicated demo account only.
- **The user submits.** Never log in to App Store Connect for them.

## Workflow

```
- [ ] Step 1: Gate and read
- [ ] Step 2: Explain
- [ ] Step 3: Text fields (one group per message)
- [ ] Step 4: Privacy label answers
- [ ] Step 5: Age rating, category, export compliance
- [ ] Step 6: Review notes
- [ ] Step 7: Check limits, write, give the submission checklist
- [ ] Step 8: Mark done after the user submits (or is ready to)
```

### Step 1: Gate and read

Read `aso-brief.md`, `story.md`, `features.md`, `brief.md`, `compliance.md`, `paywall.md`, `assets/assets.md`, `review-checks.md`, `app.md`.

### Step 2: Explain

> Step 16 of 17: store listing. I write every field you fill in App Store Connect: the text, the privacy answers, the age rating and the notes for the reviewer. You copy and paste. Then I give you the exact submission steps.

### Step 3: Text fields

Use the chosen name, subtitle and keywords of `aso-brief.md` (re-check them against what the app became). Write the promotional text and the description in the shape of [references/listing.md](references/listing.md), with the voice of `story.md`. For a subscription app, the description ends with the subscription terms and the Terms of Use and Privacy Policy links (B9). Show each group and ask for changes.

### Step 4: Privacy label answers

From the data map of `compliance.md`: for each data type, collected yes/no, purposes, linked to identity, used for tracking. Write them as the answers to App Store Connect's questions (App Privacy > Get Started), in order. Check against the privacy manifest in the build.

### Step 5: Age rating, category, export compliance

- Age rating questionnaire: go through each category (In-App Controls, Capabilities, Mature Themes, Medical or Wellness, Sexuality or Nudity, Violence, Chance-Based Activities) with honest answers from the app's content, and the expected result (4+, 9+, 13+, 16+, 18+) (P8). Unrestricted web access or user content raises it.
- Primary and secondary category (P1 2.3.5).
- Export compliance: if the app uses only HTTPS and Apple's crypto, the answer is "None of the algorithms mentioned above" / exempt, and `ITSAppUsesNonExemptEncryption = NO` in Info.

### Step 6: Review notes

Write them in the shape of [references/listing.md](references/listing.md): what the app does in two lines, how to reach each paid feature, the products and where to buy them in the app, the demo account (with accounts; the user creates it and fills the password in App Store Connect's sign-in fields), permissions and why, anything needing hardware or a region. Max 4000 bytes.

### Step 7: Check, write, checklist

Write `appdev/store-listing.md` with a ```metadata block (Name, Subtitle, Keywords, Promotional text) and `## Description`, `## Review notes` sections. Run `progress.py check-metadata appdev/store-listing.md` and fix until OK. Then give the submission checklist of [references/listing.md](references/listing.md). For the build upload and Submit, run `/ios-ship` (with the user's yes): it checks nothing changed since the App Review checks, asks for the real-device test, gives the upload clicks and records the release.

### Step 8: Mark done

When the user confirms all fields are filled (submitted or ready to submit), run `progress.py done store-listing`.

> Your listing is in `appdev/store-listing.md`, and you have the submission checklist. If App Review rejects anything, paste the message here and I'll find the cause and the fix with you.
>
> Next we set up how you read your numbers after launch: revenue in RevenueCat and downloads in App Store Connect, and what to change first.
>
> Next: step 17 of 17: measure, /ios-measure

## Files

| Reads | Writes |
|---|---|
| all of `appdev/` | `appdev/store-listing.md` |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
