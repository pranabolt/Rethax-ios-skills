---
name: ios-build
description: "Step 11 of 17 of the ios- skills. Builds the real iOS app: the logic and data of functionality.md (models, rules, side effects) with a unit test for every rule, and the SwiftUI screens of flows.md (words verbatim) in the design system, one feature group at a time, each with UI tests that tap through its flow. Adds a DEBUG-only screen router and UI-test launch arguments, PrivacyInfo.xcprivacy, purpose strings and the compliance items. After each group it builds, runs all tests, screenshots each screen in the Simulator in light and dark, and the user reviews before the next group. If there is no Xcode project or no test targets, guides the user to create them with the exact settings. Writes the app code, the tests and appdev/build/build-report.md. Use when the user says \"/ios-build\", \"build the app\", \"build the screens\", \"code the app\", \"turn the wireframes into SwiftUI\", or after ios-design-system. Requires a done step 10."
disable-model-invocation: true
---

# ios-build

Step 11 builds the working app, one feature group at a time: first the logic and its unit tests, then the screens and their UI tests. After each group the app is built, every test runs, and you see each screen from the Simulator before the next group starts. Purchases come in step 12; here the paywall is the real UI with stub products.

First read [../ios-status/references/conventions.md](../ios-status/references/conventions.md), [references/swiftui-rules.md](references/swiftui-rules.md) and [references/testing.md](references/testing.md).

## CRITICAL

- Run `progress.py start build`. If `BLOCKED`, stop.
- **Behavior from `functionality.md`, words from `flows.md`, word for word.** Strings go in a String Catalog (`Localizable.xcstrings`). A rule or a word that must change goes into its file first, then the code.
- **Logic first, tested.** Each rule of `functionality.md` lives in plain Swift (no SwiftUI) and has the unit test named in its test plan. Each main flow has its UI test. A group is not finished while one of its tests is missing or failing.
- **Never weaken a test to make it pass.** Fix the code. If the rule itself was wrong, change `functionality.md` with the user, then the test, then the code.
- **Only design-system tokens** (`DS.Colors`, `DS.Typography`, `DS.Spacing`, button styles) on new and changed screens. No hard-coded hex colors or font sizes.
- **Checkpoint first.** Check `git status`; ask for a checkpoint commit (conventions: Code safety).
- **Nothing hidden (T1, T2).** No remote switches that change what the app does, no downloaded code, no feature that App Review cannot reach. The DebugScreen router and the UI-test launch arguments stay inside `#if DEBUG`.
- **Compliance items get built here**, from the "In-app items to build" list of `compliance.md` and the "Compliance placement" table of `flows.md`.
- **Look at every screen.** After each group, take screenshots with `ios-sim` and read the PNGs. Never say a screen is right without seeing it.
- A group, and the step, is done only after `BUILD SUCCEEDED` and `TEST SUCCEEDED`.

## Workflow

```
- [ ] Step 1: Gate and read
- [ ] Step 2: Explain, and check the project and test targets
- [ ] Step 3: The base (entry, models, router, test hooks, design system, strings, privacy manifest)
- [ ] Step 4: Each feature group: logic + unit tests → screens → UI tests → build, test, screenshots → user review
- [ ] Step 5: Compliance items, with their UI tests
- [ ] Step 6: Full build and test run, report, mark done
```

### Step 1: Gate and read

Read `functionality.md`, `flows.md`, `brand.md`, `compliance.md`, `features.md`, `app.md` (and the project's `AGENTS.md`/`CLAUDE.md`), and the current code and tests.

### Step 2: Explain, and check the project

> Step 11 of 17: build. I build your app one feature at a time: first the logic with a test for every rule, then the screens with tests that tap through them. After each feature, everything is built and tested, and you see the screens from the Simulator before I move on.

**No Xcode project yet?** Give the user the exact clicks (they create it; it takes one minute and sets up signing correctly):

> In Xcode: File > New > Project > iOS > App. Product Name: `<name>`. Team: your team. Organization Identifier: `<reverse domain>` (bundle ID becomes `<id>`). Interface: SwiftUI. Language: Swift. Testing System: **Swift Testing with XCTest UI Tests**. Storage: <SwiftData if functionality.md uses it, else None>. Save it in: `<repo root>`. Then set Minimum Deployments to iOS 18.0 and, under Supported Destinations, keep only iPhone<, iPad>.

**Existing project without test targets?** Ask the user to add them (one minute each): File > New > Target > **Unit Testing Bundle** (Swift Testing, target to be tested: the app) and **UI Testing Bundle**. Check that the app scheme runs both (Product > Scheme > Edit Scheme > Test). Do not hand-edit `project.pbxproj` to add targets.

Then update `app.md` (project, scheme, bundle ID, test targets) and move `appdev/design/DesignSystem.swift` into the target if it is still there.

### Step 3: The base

1. **Folder layout** (or the project's existing one): `App/` (entry, router), `Core/` (models and rules, no SwiftUI), `DesignSystem/`, `Features/<Feature>/` (views + view models), `Store/` (step 12), `Resources/` (`Localizable.xcstrings`, `PrivacyInfo.xcprivacy`).
2. **Models and persistence** from the Data model section of `functionality.md` (SwiftData `@Model`s and the `ModelContainer`, or the project's store).
3. **App entry and root**: the root decides onboarding vs. the main UI.
4. **DEBUG test hooks** (see [references/testing.md](references/testing.md)): the DebugScreen router for every screen `id` in `flows.md`, `-UITestReset` (fresh state, in-memory store) and `-UITestSeed <name>` (sample data sets named in the test plan). Sample data uses made-up names (P5). All inside `#if DEBUG`.
5. **Privacy manifest**: `PrivacyInfo.xcprivacy` from `compliance.md` (template: [references/PrivacyInfo.xcprivacy](references/PrivacyInfo.xcprivacy)), in the app target's resources.
6. **Purpose strings**: each `NS...UsageDescription` from `flows.md`, only for permissions the app really uses.
7. Build and test: `python3 <skills>/ios-sim/scripts/sim.py build --scheme <scheme>`, then `sim.py test --scheme <scheme>`. Fix until both succeed.

### Existing app

Work only on features and screens marked `change` or `new` in `functionality.md` and `flows.md`. Leave `keep` ones untouched, except to add a missing compliance item in their existing style. Reuse the project's architecture, models and components; do not add a second pattern next to the one in use. **Before changing code that a `keep` feature depends on, write tests for its current behavior first** (characterization tests), so the change cannot break what works. Moving existing views onto `DS` tokens is a separate refactor, only on request, with before/after screenshots that look the same.

### Step 4: Feature groups

In the order of the core loop: onboarding → the core feature(s) → other features → empty and error states → settings → paywall UI. For each group:

1. **Logic**: write the rules of the group in `Core/` and their unit tests from the test plan. Run `sim.py test --only <App>Tests`. Fix until they pass.
2. **Screens**: write the views with `#Preview`s (light, dark, a large Dynamic Type size). Give every element a UI test touches an `accessibilityIdentifier` from the test plan.
3. **UI tests**: write the group's UI tests from the test plan (launch with `-UITestReset` and a seed). Run `sim.py test --only <App>UITests/<TestClass>`.
4. **Full check**: `sim.py build`, then `sim.py test` (all tests, so earlier groups still work). Then screenshots of each screen in the group: `sim.py shot --scheme <s> --screen <id> --out appdev/build/shots/<id>-light.png`, and with `--appearance dark --no-build`. Read each PNG and fix what you see: clipped text, wrong spacing, colors not from the system, content under the status bar.
5. **Review**: show the user the screenshots and the test results in one line ("14 tests, all pass"). Ask: "What should change in this group?" Change until they agree.

The paywall UI uses a `StoreProduct` protocol with stub values in DEBUG previews and UI tests. Step 12 connects StoreKit 2. Never hard-code prices in strings.

### Step 5: Compliance items

For each row of the "Compliance placement" table of `flows.md`: build it, and cover it with a UI test where possible (the link exists and has the right URL, Restore and Manage subscription exist, delete account deletes the data and returns to a fresh state, consent screens appear before data is sent, permission pre-prompts come before the system prompt). The rating prompt uses `requestReview` only.

### Step 6: Full build, report, mark done

Build and run all tests once more. Write `appdev/build/build-report.md`:

```markdown
# Build report

- Date: <date>
- Xcode: <xcodebuild -version>, simulator: <device, iOS>
- Build: BUILD SUCCEEDED (<n> warnings)
- Tests: TEST SUCCEEDED (<n> unit, <m> UI) — log: <path>
- Rules covered: <k> of <k> rules in functionality.md have a passing test (list any manual-only)
- Screens built: <ids> (all ids of flows.md: yes/no)
- Screenshots: appdev/build/shots/
- Compliance items: <each, built/where/tested>
- Known gaps for step 12: purchases are stubs
```

Run `progress.py done build`.

> Your app is built and tested: <n> tests pass. Screenshots are in `appdev/build/shots/`.
>
> Next we connect real purchases with StoreKit 2, and RevenueCat to track the revenue, then test the whole purchase flow.
>
> Next: step 12 of 17: paywall and StoreKit 2, /ios-paywall

## Files

| Reads | Writes |
|---|---|
| `functionality.md`, `flows.md`, `brand.md`, `compliance.md`, `features.md`, `app.md`, the code | app code, unit and UI tests, `Localizable.xcstrings`, `PrivacyInfo.xcprivacy`, `appdev/build/build-report.md`, `appdev/build/shots/` |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
