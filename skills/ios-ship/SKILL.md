---
name: ios-ship
description: "The gate before every upload of the iOS app, for the first version and every update, to the App Store or TestFlight. Runs the ship check (every needed step done, nothing stale, no unfinished ios-extend change, no app file changed since the App Review checks passed, no placeholders, a new build number), tells the user exactly what to run for anything that is not ready, then runs the project's SHIP-CHECK.md if it has one, asks for the real-device test, gives the archive and upload clicks, and records the release once the user has uploaded. The user uploads; this skill never does. Use when the user says \"/ios-ship\", \"ship\", \"upload\", \"archive\", \"submit\", \"release\", \"send to TestFlight\", \"is it ready to ship\", or after ios-store-listing or ios-extend."
disable-model-invocation: true
---

# ios-ship

Run before every upload. The ship check compares the app against what was last checked, so any change made in between (a quick fix, a tweak, a new screen) is caught, and you are told the one command that re-checks it.

First read [../ios-status/references/conventions.md](../ios-status/references/conventions.md).

## CRITICAL

- **The script decides, never you.** Run `python3 <skills>/ios-status/scripts/progress.py ship-check` (add `--testflight` only for internal TestFlight testers). Never say "ready" unless it printed `READY TO SHIP`.
- **NOT READY stops the upload.** Do not give archive or upload steps, do not edit `progress.json` or `checks-snapshot.json`, and do not re-run checks in a shortened form to get past it. Asking again or "just this once" changes nothing (account safety comes first).
- **The user uploads and submits.** Never log in to App Store Connect, never run `altool`, `notarytool` or Transporter uploads, never press Submit.
- **Real-device test before upload** (the user's rules require it): the user confirms they ran this exact build on a real iPhone (and iPad if supported).

## Workflow

```
- [ ] Step 1: Ship check
- [ ] Step 2: If NOT READY: explain each item and the command, offer to run the first one
- [ ] Step 3: If READY: SHIP-CHECK.md (if the project has it)
- [ ] Step 4: Version, real-device test, archive and upload clicks
- [ ] Step 5: Record the release, and what comes next
```

### Step 1: Ship check

Run `progress.py brief`, then `progress.py ship-check`. Show the result as it is.

### Step 2: NOT READY

For each numbered item, one plain line: what it means and the command that fixes it. The usual cases:

| Item | What to do |
|---|---|
| A step is not done or stale | run that step (`/ios-next` picks it) |
| A change is not finished | `/ios-extend`, which continues the open change at its next stage |
| App files changed since the checks | a new feature or screen: `/ios-extend` (its stage 7 re-checks and records the state); only fixes: `/ios-review-checks` again (re-checks the app, records the new state). `progress.py changes` lists the files. |
| Placeholders left | replace them with the real values (ask the user for URLs, the App Store ID or the RevenueCat key) |
| Build already uploaded | raise the build number in Xcode (target > General > Build), and the version for a new App Store release |

Ask: "Run <first fix> now?" On yes, run that skill. When it is done, come back to Step 1.

### Step 3: SHIP-CHECK.md

If the project has a `SHIP-CHECK.md`, say: "Your SHIP-CHECK.md comes next, as a second review." Run it as it says, including its approval steps. Its blockers stop the upload like the ship check's. If it changed app code, go back to Step 1: the changed files need the checks again.

### Step 4: Version, device test, upload clicks

1. Show the version and build from the ship check and ask the user to confirm them.
2. Ask: "Have you run this exact build on a real iPhone<, and iPad>? The main flows, a purchase and Restore in the sandbox." Wait for yes. On no, give the short device test list from `appdev/polish.md` and `appdev/paywall.md` and wait.
3. Give the clicks: Xcode > select "Any iOS Device (arm64)" > Product > Archive > Organizer: Distribute App > App Store Connect > Upload. Then in App Store Connect: the new version (or TestFlight), select the build, paste What's New and the review notes from `appdev/store-listing.md` (first version) or `appdev/features/<name>/whats-new.md` (update), check the in-app purchases are attached, Submit for Review.

### Step 5: Record

When the user says the build is uploaded, run `progress.py shipped --device-tested` (add `--testflight` for TestFlight). Then:

> Recorded <version> (<build>). Any change from now on is caught by the ship check before the next upload.
>
> Next: first version: step 17 of 17, measure, /ios-measure. An update: /ios-extend for the next change.

If Apple rejects the build: fix the reason through the step it belongs to (or `/ios-extend`), then `/ios-ship` again with a higher build number. Never resubmit the same build unchanged.

## Files

| Reads | Writes |
|---|---|
| `appdev/progress.json`, `appdev/checks-snapshot.json`, `store-listing.md`, `features/*/whats-new.md`, `SHIP-CHECK.md` | the release record in `progress.json` (via the script) |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
