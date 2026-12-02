---
name: ios-functionality
description: "Step 8 of 17 of the ios- skills. Decides how every feature of the iOS app works underneath, before any wireframe or code: the data model and where it is stored (SwiftData, files, iCloud, Keychain), the exact business rules with worked examples, the states and edge cases (first launch, offline, permission denied, empty, huge data, time zones and day boundaries, app killed mid-action, upgrade from an older version), side effects (notifications, widgets, background tasks, App Intents, sync), the free/paid limits, and acceptance criteria for each feature written as Given/When/Then. Turns them into a test plan: one unit test per rule and one UI test per main flow, which step 11 writes and every later step runs. For an existing app it documents the current logic first and marks each feature keep, change or new. Writes appdev/functionality.md. Use when the user says \"/ios-functionality\", \"how should it work\", \"features spec\", \"data model\", \"business logic\", \"edge cases\", \"test plan\", or after ios-flows. Requires a done step 7."
disable-model-invocation: true
---

# ios-functionality

Step 8 decides how the app works underneath its screens. `flows.md` says what the user sees; this file says what the app does: what it stores, the exact rules it follows, what happens when things go wrong, and how we prove each feature works. Each rule and each main flow becomes a test in step 11, and every later step runs those tests, so a fix in one place cannot quietly break another.

First read [../ios-status/references/conventions.md](../ios-status/references/conventions.md) and [references/spec.md](references/spec.md).

## CRITICAL

- Run `progress.py start functionality`. If `BLOCKED`, stop.
- **Precise, testable rules.** Every rule has at least one worked example with real values ("A habit done at 23:59 and at 00:01 counts for two days, in the user's time zone"). A rule that cannot be tested is not finished: mark it `[OPEN]` and ask.
- **Only what the features need.** Do not add a backend, accounts, sync or analytics that `brief.md`, `features.md` and `compliance.md` do not call for. Every piece of data stored or sent must match the data map of `compliance.md`; if it does not, update `compliance.md` with the user first (5.1.1(iii) data minimization).
- **Existing app:** read the code first. Document the current models, rules and side effects as they are, mark each feature `keep`, `change` or `new`, and propose changes only with a reason (a bug, a review complaint, a compliance item, the user's request). Keep the project's architecture and persistence (see "Existing apps" in conventions.md); never propose a rewrite.
- **Free and paid limits are rules too** ("free users can have 3 habits; the 4th opens the paywall"), with tests. Existing buyers keep what they paid for (B11).
- No hidden behavior (T1, T2): no rule that changes by remote switch, date, or region without the user and App Review seeing it.

## Workflow

```
- [ ] Step 1: Gate and read
- [ ] Step 2: Explain
- [ ] Step 3: Data model and storage
- [ ] Step 4: Rules, feature by feature (one feature per message)
- [ ] Step 5: States and edge cases
- [ ] Step 6: Side effects
- [ ] Step 7: Acceptance criteria and test plan
- [ ] Step 8: Confirm, write, mark done
```

### Step 1: Gate and read

Read `features.md`, `flows.md`, `brief.md` (free and paid), `compliance.md` (data map, permissions, accounts), `app.md` (minimum iOS, project rules, existing screens). For an existing app, read the models, stores, services, and existing tests.

### Step 2: Explain

> Step 8 of 17: functionality. We decide how each feature works underneath: what it saves, its exact rules, and what happens when something odd happens (no internet, a denied permission, midnight, a full phone). Every rule becomes a test, so later changes can't quietly break your app.

### Step 3: Data model and storage

Propose the models (entities, fields with types, relationships, which are required), where each lives, and why:

| Store | Use for |
|---|---|
| SwiftData | the app's own structured data (default for iOS 18+) |
| Files in the app container | documents, images, exports |
| `@AppStorage` / UserDefaults | small settings only (needs CA92.1 in the privacy manifest) |
| Keychain | secrets, tokens, the app user ID if it must survive reinstalls |
| CloudKit / SwiftData with iCloud | only if sync is a feature in `features.md` |
| A server | only if `brief.md` and `compliance.md` say so |

Also decide: what is deleted with "Delete account" or "Delete all data" (L6); what migrates when the model changes in a later version (use `VersionedSchema` + `SchemaMigrationPlan` with SwiftData). Show it as a short table and ask: "Does this match what your app needs to remember?"

### Step 4: Rules, feature by feature

For each feature in `features.md` (in the order of the core loop), in the format of [references/spec.md](references/spec.md): what triggers it, the rules, worked examples, the free/paid limit, and errors. One feature per message; change it until the user agrees. Put pure logic (calculations, limits, date math) in plain Swift types with no UI, so it can be unit tested.

### Step 5: States and edge cases

Go through the checklist in [references/spec.md](references/spec.md) ("Edge cases") for each feature. Keep only the cases that apply, with the exact behavior. These are where apps crash or confuse App Review (S1).

### Step 6: Side effects

Notifications (what, when, how they are scheduled and cancelled, the limit of 64 pending local notifications), widgets and their timeline refresh, App Intents / Shortcuts, background tasks (`BGAppRefreshTask`, only if needed, P13), Live Activities, sync conflicts, haptics and sounds. Each with its trigger and its off switch.

### Step 7: Acceptance criteria and test plan

For each feature, write acceptance criteria as Given / When / Then. Then the test plan:

- **Unit tests (Swift Testing)**: one per rule and per edge case that is logic. Name each test.
- **UI tests (XCUITest)**: one per main flow: onboarding to the first win, the core loop, hitting the free limit to the paywall, settings items (privacy link, restore, delete data), each error state that a user can reach. Each names the screens and the accessibility identifiers it needs.
- **Manual checks**: only what automation cannot do (a real notification arriving, a widget on the Home Screen, a real purchase). Keep this list short.

### Step 8: Confirm, write, mark done

Show a short summary: the models, the number of rules, the edge cases, the tests. Write `appdev/functionality.md` in the format of [references/spec.md](references/spec.md). Run `progress.py done functionality`.

> Saved in `appdev/functionality.md`: <n> rules, <m> edge cases, <k> unit tests and <j> UI tests to write.
>
> Next we draw the screens as simple black-and-white wireframes, to check the layout and the flow before any design.
>
> Next: step 9 of 17: wireframes, /ios-lofi

## Files

| Reads | Writes |
|---|---|
| `features.md`, `flows.md`, `brief.md`, `compliance.md`, `app.md`, the code | `appdev/functionality.md`, `compliance.md` (only agreed data changes) |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
