---
name: ios-sim
description: "Helper of the ios- skills. Builds the iOS app with xcodebuild for the Simulator, installs and launches it, and takes PNG screenshots of one screen, in light or dark mode, at any Dynamic Type size, with a clean 9:41 status bar. Opens a screen directly with the DEBUG-only -DebugScreen launch argument. Also runs the tests. ios-build, ios-paywall, ios-assets, ios-polish and ios-review-checks run its script. Use when one of them asks, or when the user says \"/ios-sim\", \"build the app\", \"screenshot the app\", \"run it in the simulator\", \"show me the paywall screen\"."
disable-model-invocation: true
---

# ios-sim

Builds and looks at the app in the Simulator, so that a step can see what it changed. The script is [scripts/sim.py](scripts/sim.py). Run it from the app's repo.

## Commands

```
python3 <this skill's folder>/scripts/sim.py devices
python3 <this skill's folder>/scripts/sim.py build --scheme <Scheme> [--project <path>.xcodeproj] [--device "iPhone 16 Pro"]
python3 <this skill's folder>/scripts/sim.py shot  --scheme <Scheme> --screen <name> --out <file>.png [--appearance dark] [--text-size accessibility-extra-large] [--clean-status-bar] [--no-build]
python3 <this skill's folder>/scripts/sim.py test  --scheme <Scheme>
```

- `build` prints `BUILD SUCCEEDED` or `BUILD FAILED` with the errors. The full log is in `appdev/build/logs/`.
- `test` runs the unit and UI tests and prints `TEST SUCCEEDED (<n> tests)` or `TEST FAILED` with each failing check, its values, and file and line. `--only <Target>[/<Class>[/<test>]]` (repeatable) runs a part. `--device` runs them on another simulator (small iPhone, iPad).
- `shot` builds (unless `--no-build`), installs, launches with `-DebugScreen <name>` and saves a PNG. `--screen launch` shows the normal first screen. Use `--no-build` for a second shot of the same build.
- Read each PNG after you take it, to see the screen. Never say that a screen looks right without looking at its screenshot.
- The device default is `iPhone 16 Pro`. Run `devices` to see what is installed. For the small-screen check use the smallest iPhone installed (for example iPhone SE or iPhone 16e). For iPad, use an iPad simulator.

## The DebugScreen router

`ios-build` adds this to the app, inside `#if DEBUG` only, so that it never ships:

```swift
#if DEBUG
enum TestHooks {
    /// `-DebugScreen <name>` (sim.py shot) opens one screen. DEBUG builds only.
    static var screen: String? { UserDefaults.standard.string(forKey: "DebugScreen") }
    // Also `reset` (-UITestReset) and `seed` (-UITestSeed): see ios-build/references/testing.md
}
#endif
```

The root view reads `TestHooks.screen` in DEBUG and shows that screen with sample data. Each screen of `flows.md` has a name in the router. A release build has no router (guideline 2.5.19: no hidden features).

## Rules

- Do not write your own build or screenshot script. Use this one, so that each step builds the same way.
- `appdev/build/DerivedData` and `appdev/build/logs` belong in `.gitignore`. Add them the first time, after the user says yes.
- If the build fails because of signing, the Simulator needs no signing: check that the destination is a Simulator. Do not change the team or the signing settings without the user.

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
