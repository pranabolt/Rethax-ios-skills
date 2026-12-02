---
name: ios-polish
description: "Step 14 of 17 of the ios- skills. Makes the iOS app feel finished and work for everyone. First runs every UI flow test (tap-throughs of the real screens) on the default iPhone, the smallest iPhone, an iPad and at the largest text size, so broken buttons and navigation show up. Then reviewer subagents check every screen at the same time from Simulator screenshots for: consistency with the design system, Dynamic Type up to accessibility sizes, dark mode, VoiceOver labels, contrast, tap targets, small iPhone (SE) and large iPhone, iPad (real layout or compatibility mode), Reduce Motion, empty/error/loading states, haptics, keyboard handling, launch speed and memory. The user agrees on the list before any fix; then it fixes, rebuilds and re-shoots. Writes appdev/polish.md. Use when the user says \"/ios-polish\", \"polish the app\", \"accessibility\", \"dark mode check\", \"does it work on small iPhones\", \"iPad check\", or after ios-assets. Requires a done step 13."
disable-model-invocation: true
---

# ios-polish

Step 14 checks the whole app the way a picky user, a VoiceOver user and an App Review tester on an iPad would. It finds what looks unfinished or breaks, agrees on the list with the user, and fixes it.

First read [../ios-status/references/conventions.md](../ios-status/references/conventions.md) and [references/checklist.md](references/checklist.md).

## CRITICAL

- Run `progress.py start polish`. If `BLOCKED`, stop.
- **The user agrees on the list before any fix.**
- **Words do not change here** unless the user picks a change; then `flows.md` first.
- **No new features and no new layouts.** A screen that needs a new layout goes back to a change round of step 11: say so, then `progress.py reopen build` only if the user agrees.
- **Fixes use design-system tokens.** A color or font change goes into `brand.md` and `DesignSystem.swift` first.
- Checkpoint before fixing. Build after fixing. Re-shoot every fixed screen and read it.

## Workflow

```
- [ ] Step 1: Gate and read
- [ ] Step 2: Explain
- [ ] Step 3: Flow tests on every device (tap-through)
- [ ] Step 3b: Capture the matrix of screenshots
- [ ] Step 4: Reviewers (subagents, at the same time)
- [ ] Step 5: Agree on the list
- [ ] Step 6: Fix, build, re-shoot
- [ ] Step 7: Write polish.md, mark done
```

### Step 1: Gate and read

Read `flows.md` (screen ids), `brand.md`, `app.md` (devices), `build/build-report.md`.

### Step 2: Explain

> Step 14 of 17: polish. I tap through every flow of your app on a normal iPhone, a small iPhone, an iPad and with the largest text, then check every screen in dark mode and with VoiceOver, because App Review tests on devices you might not. You get one list, you choose what to fix, and I fix it.

### Step 3: Flow tests on every device

Run the whole test suite on each device, then the UI tests again at the largest text size:

```
sim.py test --scheme <s>                                            # default iPhone
sim.py test --scheme <s> --device "<smallest iPhone installed>"
sim.py test --scheme <s> --device "<an iPad simulator>"              # compatibility mode if iPhone-only
```

For the large-text run, add a UI test class `LargeTextFlowTests` that runs the main flows with `-UIPreferredContentSizeCategoryName UICTContentSizeCategoryAccessibilityXXXL` in `launchArguments` (if it does not exist yet), and run it on the default iPhone.

Every failure goes on the list in Step 5 as a row with severity first (a flow that breaks on a device is a bug a reviewer can hit, guideline 2.1 and 2.4.1). If a simulator is missing, tell the user how to add it (Xcode > Settings > Components, or Window > Devices and Simulators > +) and wait.

### Step 3b: Capture the matrix

With `ios-sim`, for every screen id: light and dark on the default iPhone; `--text-size accessibility-extra-large` (light); the smallest iPhone installed (light). Plus the main screens on an iPad simulator (the app in compatibility mode if iPhone only). Use `--no-build` after the first shot. Save to `appdev/polish/shots/<id>-<variant>.png`.

### Step 4: Reviewers

Start reviewers at the same time (subagents, high effort), each with the absolute paths of the screenshots it needs, the code folder, `brand.md`, its part of [references/checklist.md](references/checklist.md), and the return format:

| Reviewer | Part |
|---|---|
| Visual consistency | 1. Design system, 2. States |
| Accessibility | 3. Dynamic Type, 4. VoiceOver and contrast, 5. Motion and touch |
| Devices | 6. Small iPhone, 7. iPad, 8. Keyboard and rotation |
| Code health | 9. Performance and robustness (reads code and the test results of Step 3; checks that every rule of `functionality.md` still has a passing test) |

Return format:

```
| Screen | Variant | Problem | Why it matters | Fix | Effort |
```

Merge into one list. Remove duplicates. Order: what breaks (crash, clipped or unreachable controls, unreadable text) → what App Review notices (iPad, placeholder text) → what looks unfinished. A good list has the real problems, not 50 nits.

### Step 5: Agree on the list

Write `appdev/polish.md` with the table and a Status column (`open`). Show it in plain words, one line per row. Ask: "Which numbers do you want to skip? Add anything you've seen yourself." Set each row `agreed` or `skipped`.

### Step 6: Fix

Fix the agreed rows in order. Build. Re-shoot the affected screens and variants, and read them. Set each fixed row `done`. If a fix fails twice, tell the user and leave the row `agreed` with a note.

### Step 7: Write and mark done

Every row must be `done` or `skipped`. Run the Step 3 test runs again after the fixes. Add `Last build: BUILD SUCCEEDED (<date>)` and one line per device: `Flow tests <device>: TEST SUCCEEDED (<n> tests)`. Run `progress.py done polish`.

> Your app is polished: <n> fixes. The list is in `appdev/polish.md`.
>
> Next is the App Review check: we go through every rule that gets apps rejected or accounts closed, on your real build, before you submit.
>
> Next: step 15 of 17: App Review checks, /ios-review-checks

## Files

| Reads | Writes |
|---|---|
| `flows.md`, `brand.md`, `app.md`, the code, screenshots | app code fixes, `appdev/polish.md`, `appdev/polish/shots/` |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
