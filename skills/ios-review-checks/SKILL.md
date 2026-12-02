---
name: ios-review-checks
description: "Step 15 of 17 of the ios- skills. The App Review audit of the finished iOS build before submission, to avoid rejections and protect the developer account. Fetches the current App Review Guidelines, then runs checker subagents at the same time on the real code, build and screenshots for: account-safety rules (hidden features, remote switches, review manipulation, copycats), payments and paywall (StoreKit 2, Restore, terms, price prominence), privacy (privacy manifest and required-reason APIs, purpose strings, privacy label vs. SDKs incl. RevenueCat, policy URL, third-party AI consent, ATT), accounts (in-app deletion, Sign in with Apple, demo account), completeness (crashes, placeholders, broken links, IPv6, iPad), metadata and the Release build. The user agrees on the list; every blocker must be fixed before the step can be marked done. Writes appdev/review-checks.md. Use when the user says \"/ios-review-checks\", \"App Review check\", \"will my app be rejected\", \"pre-submission check\", \"guideline audit\", or after ios-polish. Requires a done step 14."
disable-model-invocation: true
---

# ios-review-checks

Step 15 is the audit before submission. It checks the real build against the rules that get apps rejected and accounts closed. Every **blocker** must be fixed; the gate will not let the step finish with an open blocker.

First read [../ios-status/references/conventions.md](../ios-status/references/conventions.md) and [../ios-status/references/app-review-rules.md](../ios-status/references/app-review-rules.md).

## CRITICAL

- Run `progress.py start review-checks`. If `BLOCKED`, stop.
- **Fetch the guidelines first** (https://developer.apple.com/app-store/review/guidelines/) and the upcoming requirements (https://developer.apple.com/support/upcoming-requirements/). Tell the user about any change since 2026-10-16 and check it too.
- **Check the real thing.** The code, the Release build, the `Info.plist` that is built, the privacy manifest in the built `.app`, and screenshots of the running app. Not the plans.
- **Severity**: `blocker` (Apple will reject, or it risks the account), `risk` (often rejected, depends on the reviewer), `polish` (not a rule, but worth it). A blocker cannot be skipped. If the user wants to skip one, explain the rule and the consequence plainly; the step stays open.
- **The user agrees on the list before fixes.** Words change in `flows.md` first.
- This audit lowers the risk; it does not guarantee approval. Say it once.

## Workflow

```
- [ ] Step 1: Gate, read, fetch
- [ ] Step 2: Explain
- [ ] Step 3: Release build, full test run, privacy report
- [ ] Step 4: Checkers (subagents, at the same time)
- [ ] Step 5: Agree on the list
- [ ] Step 6: Fix, rebuild, recheck
- [ ] Step 7: Write review-checks.md, mark done
```

### Step 1: Gate, read, fetch

Read `compliance.md`, `flows.md`, `brief.md`, `app.md`, `paywall.md`, `polish.md`, `assets/assets.md`, `aso-brief.md`. Fetch the two pages.

### Step 2: Explain

> Step 15 of 17: App Review checks. I check your real build against the rules that get apps rejected, and the ones that get developer accounts closed. You get one list. Every blocker gets fixed before you submit; the rest you decide.

### Step 3: Release build and privacy report

1. `python3 <skills>/ios-sim/scripts/sim.py build --scheme <s> --config Release`. Must succeed. Then `sim.py test --scheme <s>`: every test must pass (a failing test is a blocker row: the app does not do what `functionality.md` says).
2. In the built `.app` (`appdev/build/DerivedData/Build/Products/Release-iphonesimulator/<App>.app`): read `Info.plist` (`plutil -p`), find every `PrivacyInfo.xcprivacy` (app and frameworks), and list the linked frameworks.
3. Ask the user to make an archive and the privacy report (Xcode: Product > Archive; Organizer > right-click the archive > Generate Privacy Report) and share the PDF path. It shows the data types of all SDKs (M3).

### Step 4: Checkers

Start the checkers at the same time (subagents, high effort). Give each: the absolute paths of the repo, `appdev/`, the built `.app`, the screenshots, its part of [references/checks.md](references/checks.md), the path of `app-review-rules.md`, and the return format:

```
| Area | Rule ID | Where | Problem | Fix | Severity |
```

| Checker | Parts of checks.md |
|---|---|
| Account safety | 1 |
| Payments | 2 |
| Privacy | 3, 4 |
| Accounts and content | 5, 6 |
| Completeness and technical | 7, 8 |
| Metadata and assets | 9 |

Each checker also returns one line for each check that passed. Merge, remove duplicates, order by severity.

### Step 5: Agree on the list

Write `appdev/review-checks.md`:

```markdown
# App Review checks: <App> <version>

Guidelines read: <date>, last updated <date>.

| # | Area | Rule ID | Where | Problem | Fix | Severity | Status |
|---|---|---|---|---|---|---|---|
| 1 | Payments | B8 | paywall | the monthly equivalent is larger than the yearly price | swap the sizes | blocker | open |

## Passed
- <one line per passed check>
```

Show it in plain words. Blockers: say they will be fixed. Others: ask which to fix. Set rows `agreed` or `skipped` (only `risk` and `polish` can be `skipped`).

### Step 6: Fix, rebuild, recheck

Checkpoint, fix in order, rebuild in Release, re-run the check of each fixed row, re-shoot changed screens. Set rows `done`. Items only the user can do (App Store Connect fields, publishing the privacy policy, a demo account) get exact instructions; the row is `done` when the user confirms it.

### Step 7: Write and mark done

Add to `review-checks.md`: `Final build: BUILD SUCCEEDED (Release, <date>)` and `Final tests: TEST SUCCEEDED (<n> tests, <date>)`. Run `progress.py done review-checks`. It refuses while any blocker is not `done` or any row is `open`/`agreed`. When it prints `DONE` it also records the app's files (`appdev/checks-snapshot.json`); `/ios-ship` compares against it. **Re-run after launch or after fixes:** if step 15 is already done (`/ios-ship` sent the user here because app files changed), run the whole check again on the current app, rewrite `review-checks.md`, and run `progress.py done review-checks` to record the new state. Start with `progress.py changes` and look hardest at those files.

> Your build passed the App Review checks: <n> fixed, <m> skipped by choice. The list is in `appdev/review-checks.md`.
>
> Next we write the store listing: name, subtitle, description, keywords, privacy label answers, age rating, and the notes for the App Review team.
>
> Next: step 16 of 17: store listing, /ios-store-listing

## Files

| Reads | Writes |
|---|---|
| all of `appdev/`, the code, the Release build, the privacy report | fixes in the app, `flows.md` (picked words), `appdev/review-checks.md` |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
