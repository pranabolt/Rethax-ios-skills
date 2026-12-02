---
name: ios-extend
description: "After launch, for the next version of the iOS app. Adds a new feature, screen, widget, Live Activity, App Intent / Shortcut, a new in-app purchase, or a change to onboarding or the paywall, in the same style and with the same checks, in a mini cycle: brief, compliance delta, flows, functionality and tests, build, paywall (if money changes), polish and App Review checks on the new part, then What's New text and the review notes delta, and hands over to ios-ship for the upload. Writes appdev/features/<name>/ and updates features.md, compliance.md and flows.md. Use when the user says \"/ios-extend\", \"add a feature\", \"next version\", \"add a widget\", \"new in-app purchase\", \"change the onboarding\", or after ios-measure. Requires done steps up to 16."
disable-model-invocation: true
---

# ios-extend

Adds one change to a live (or submitted) app with the same care as the first version, without redoing all 17 steps. Each change gets its own folder and its own mini-gate: a stage starts only when the stage before is confirmed.

First read [../ios-status/references/conventions.md](../ios-status/references/conventions.md) and [../ios-status/references/app-review-rules.md](../ios-status/references/app-review-rules.md).

## CRITICAL

- Run `python3 <skills>/ios-status/scripts/progress.py gate extend`. If `BLOCKED`, stop: steps 1 to 16 must be done first.
- **One change per run.** Name it in kebab-case (`home-widget`). Its folder: `appdev/features/<name>/` with `brief.md`, `flows.md` (only the new or changed screens), `checks.md`, `whats-new.md`.
- **The stages run in order**, and each is confirmed by the user before the next. Track them in a checklist at the top of `appdev/features/<name>/brief.md` (`- [x] brief`, `- [ ] compliance`, ...). Do not start a stage while the one before is unchecked.
- **Rules that apply to updates:** extensions and widgets relate to the app and have no ads or purchases inside (P17, D5); moving paid features behind a new subscription must not take away what existing buyers paid for (B11); What's New describes the real changes (P7); a new data type or SDK changes the privacy label and manifest (M4).
- Shared files (`features.md`, `compliance.md`, `flows.md`, `brand.md`) are updated, not replaced. New components go into `brand.md` and `DesignSystem.swift` first.

## Stages

```
- [ ] 1 brief: what, for whom, why now (evidence from measure.md, reviews), free or paid
- [ ] 2 compliance: what changes in data, permissions, payments, content; update compliance.md
- [ ] 3 flows: new/changed screens, word for word, voice pass; update flows.md
- [ ] 4 functionality: data changes and migration, rules with examples, edge cases, acceptance criteria, new tests; update functionality.md
- [ ] 5 build: logic + unit tests, screens + UI tests, all old tests still pass, screenshots light/dark/large text, user review
- [ ] 6 paywall: only if products or the paywall change (StoreKit 2 + RevenueCat, test plan rows that apply)
- [ ] 7 checks: flow tests on every device, polish checklist and review checks on the new part and on every file in `progress.py changes`; all blockers done; Release build succeeds; all tests pass; write `checks.md` (with `BUILD SUCCEEDED` and `TEST SUCCEEDED`), then `progress.py checked <name>`
- [ ] 8 release: version and build number, What's New, review notes delta, new screenshots if the change is visible in them, privacy label update; then `/ios-ship` (the user uploads)
```

For each stage, follow the matching step skill's method (`ios-offer`, `ios-compliance`, `ios-flows`, `ios-functionality`, `ios-build`, `ios-paywall`, `ios-polish` + `ios-review-checks`, `ios-store-listing`), limited to the change. Use the same scripts (`sim.py`, `contrast.py`, `progress.py check-metadata` on `whats-new.md` if it has a ```metadata block).

## Open and close

- Open: "After launch: extend — <name>, stage 1 of 8: brief". Explain the stages in two lines.
- Close each stage with what changed and "Next stage: <n> <name>".
- Open: run `progress.py brief` first. If a change is already open (a WARNING names it), continue that one at its next stage instead of starting a new one, unless the user says otherwise.
- At the end: "The change is ready. Next: /ios-ship, which checks it, gives the upload clicks and records the release." Ask before starting it.

## Files

| Reads | Writes |
|---|---|
| all of `appdev/`, the code | `appdev/features/<name>/*`, updates to `features.md`, `compliance.md`, `flows.md`, `brand.md`, app code |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
