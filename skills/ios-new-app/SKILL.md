---
name: ios-new-app
description: "Setup step of the ios- skills, before step 1 of 17. Creates the appdev/ folder (app.md, features.md, preferences.json, progress.json) in the repo of an iOS app, or in a new git repo. Detects the Xcode project, the scheme, the bundle ID, SwiftUI or UIKit, the minimum iOS version and iPad support, and asks the questions it cannot answer (name, one line, stage, account type). Then collects the features from the code, the App Store page and the user. Use when the user says \"/ios-new-app\", \"set up my iOS app\", \"start a new iOS app\", \"start the iOS path for this app\", or runs an ios- skill in a repo without appdev/. Not for a second app in the same repo."
disable-model-invocation: true
---

# ios-new-app

Creates the `appdev/` folder. Each later `ios-` skill reads it. One repo is one app, so this runs once for each app.

First read [../ios-status/references/conventions.md](../ios-status/references/conventions.md). It holds the gate, the way to talk to the user, and the account-safety rules.

## CRITICAL

- If `appdev/progress.json` exists, stop. Say the app is set up, and run `/ios-status`. Exception: if `appdev/features.md` is missing, or the user asks to update it, do only Step 5.
- Do not change files outside `appdev/`, except `git init` (only after a yes) and adding `appdev/build/` to `.gitignore` (only after a yes).
- Find the facts first. Then ask all the questions in **one** message.
- **Regulated apps (L8).** If the app is about banking, lending, trading, health care services, gambling, crypto exchange, VPN or device management, tell the user now: Apple requires these apps to be submitted by a company (an organization developer account), not an individual. Record it in `app.md`.

## Workflow

```
- [ ] Step 1: Check for appdev/
- [ ] Step 2: Detect the Xcode project
- [ ] Step 3: Explain the step, show what you found, ask the questions
- [ ] Step 4: Confirm, then write the files
- [ ] Step 5: Collect the features
- [ ] Step 6: Mark done and point to step 1
```

### Step 1: Check for appdev/

Run `git rev-parse --show-toplevel`. If it works, `appdev/` goes in the repo root. If there is no repo, there is nothing to detect yet; you create a folder and `git init` in Step 4.

### Step 2: Detect the Xcode project

Look, without reading `Pods/`, `.build/`, `DerivedData/` or `node_modules/`:

| Find | Means |
|---|---|
| `*.xcworkspace` (not inside a `.xcodeproj`) | workspace; use it to build |
| `*.xcodeproj` | Xcode project |
| `project.yml` | XcodeGen; the `.xcodeproj` is generated |
| `Project.swift` | Tuist |
| `Package.swift` only | a Swift package, not an app; ask where the app is |
| none | no project yet (fine at the idea stage; step 11 creates it) |

With a project, read it with `xcodebuild -list -project <path>` (schemes, targets) and `xcodebuild -showBuildSettings -scheme <scheme> -project <path>` and take: `PRODUCT_BUNDLE_IDENTIFIER`, `IPHONEOS_DEPLOYMENT_TARGET`, `TARGETED_DEVICE_FAMILY` (`1` = iPhone only, `1,2` = iPhone and iPad), `SWIFT_VERSION`, `MARKETING_VERSION`. Search the sources for `import SwiftUI`, `import UIKit`, `import StoreKit`, `import RevenueCat`, `import SwiftData`, `import CoreData`, and for a sign-in (`AuthenticationServices`, Firebase Auth, Supabase, your own API). Also note other SDKs in `Package.resolved` or `Podfile.lock`: each one matters for privacy in step 4.

Also read the project's own rule files if they exist (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursorrules`) and note in `app.md` what they say about the minimum iOS, architecture and UI. For an existing app, list the screens that exist (views reached from the root), so step 7 can mark them `keep`, `change` or `new` (see "Existing apps" in conventions.md).

If the project targets macOS, watchOS or visionOS too, note it. These skills cover only iOS (and the iPhone app on iPad).

### Step 3: Explain, show, ask

One message: two lines about the step, what you found ("Your app is a SwiftUI app, scheme `Habit`, bundle ID `com.ana.habit`, iOS 18+, iPhone only"), then the questions:

1. **App name** (what people see on the App Store; 30 characters at most)
2. **What it does, in one line**
3. **App Store URL**, if it is live
4. **Stage**: `idea` (nothing built), `building` (in development, not on the store), `live` (on the store, few or no paying users), `earning` (paying users)
5. **Accounts**: does the app have user accounts? `none` / `own login` / `Sign in with Apple` / `third-party login (Google, etc.)`. Explain why: accounts bring the account-deletion rule and the demo account for App Review.
6. **iPad**: a real iPad layout, or iPhone only (the iPhone app then runs on iPads in compatibility mode, and App Review still tests it). Recommend iPhone only for a first version unless iPad is core.
7. **Minimum iOS**: the standard is **iOS 18.0**. A new project uses 18.0. If an existing project targets lower, show the current value and recommend raising every target to 18.0 (the user's standard); change it only after a yes, in step 11, and record the answer.

Say why the stage matters: `live` and `earning` apps have real reviews and users for the research in step 2; `idea` and `building` apps use App Store reviews of competitors and forums.

### Step 4: Confirm, then write the files

Show what you will create, and wait for a yes. If there is no repo: create a folder with the app name (lowercase, dashes), `cd` into it, `git init`.

Run `python3 <skills>/ios-status/scripts/progress.py init`, then `python3 <skills>/ios-status/scripts/progress.py start new-app`.

`appdev/app.md`:

```markdown
# <App name>

<One line>

- **App Store URL:** <url or "none yet">
- **Stage:** <idea | building | live | earning>
- **Accounts:** <none | own login | Sign in with Apple | third-party login>
- **Devices:** <iPhone only (iPad in compatibility mode) | iPhone and iPad>
- **Minimum iOS:** <18.0>
- **UI:** <SwiftUI | UIKit | mixed>
- **Xcode project:** <path, or "none yet">
- **Scheme:** <scheme, or "none yet">
- **Bundle ID:** <id, or "none yet">
- **Version:** <MARKETING_VERSION, or "1.0">
- **Developer account:** <individual | organization>
- **SDKs:** <list, or "none">
- **Payments:** StoreKit 2 (own code). **Revenue tracking:** RevenueCat (tracking only).
- **Regulated field:** <no | yes: which>
- **Project rules:** <AGENTS.md / CLAUDE.md / none: one line on what they require>
- **Existing screens:** <count and names, or "none yet">
```

`appdev/preferences.json`: `{}`. Ask once if you may add `appdev/build/DerivedData` and `appdev/build/logs` to `.gitignore`.

### Step 5: Collect the features

Each later step writes about the app. Without a list of what the app really does, the copy and the screenshots guess, and screenshots of features that do not exist get the app rejected (P1).

Collect from the sources in [references/features.md](references/features.md). Show the list. Ask what is missing or wrong, what users call each feature, and what is behind the paywall. At `idea`, ask what the first version must do and mark each row `planned`. Change the list until the user agrees. Save `appdev/features.md`.

### Step 6: Mark done and point to step 1

Run `python3 <skills>/ios-status/scripts/progress.py done new-app`. Fix what it reports.

> Done. Your app is set up in `appdev/`, with its features in `appdev/features.md`.
>
> Next we decide what the app is for and how it earns: who it is for, the one job it does, and free, paid or subscription. Each later step builds on that.
>
> Next: step 1 of 17: offer, /ios-offer

## Files

| Reads | Writes |
|---|---|
| the Xcode project, the sources, `Package.resolved`, the App Store page | `appdev/app.md`, `appdev/features.md`, `appdev/preferences.json`, `appdev/progress.json` |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
