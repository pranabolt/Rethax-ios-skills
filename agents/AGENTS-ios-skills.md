## iOS app skills (by Rethax, @rethaxman on X)

This project follows the ios- skills: a fixed 17-step path from idea to the App Store.

- The skills are in `~/.agents/skills/ios-*/SKILL.md` (also `~/.claude/skills/`).
- When I say `/ios-next`, "next ios step" or "continue", follow `~/.agents/skills/ios-next/SKILL.md`.
- When I say `/ios-<step>`, `$ios-<step>`, "run ios-<step>", "next ios step", or "where am I", read
  `~/.agents/skills/ios-<step>/SKILL.md` (for "where am I": `ios-status`) and follow it exactly,
  including the files it links to.
- Always run the step gate first: `python3 ~/.agents/skills/ios-status/scripts/progress.py start <step>`.
  If it prints BLOCKED, stop and tell me which step to finish first. Never skip a step.
- Steps: ios-new-app, ios-offer, ios-research, ios-competitors, ios-compliance, ios-story, ios-aso,
  ios-flows, ios-functionality, ios-lofi, ios-design-system, ios-build, ios-paywall, ios-assets, ios-polish,
  ios-review-checks, ios-store-listing, ios-measure; after launch: ios-extend; before every upload: ios-ship.

- `appdev/progress.json` is the memory of the app. At the start of a session and whenever I ask for something,
  run `python3 ~/.agents/skills/ios-status/scripts/progress.py brief` and tell me where the app is and any warning.
- Work outside the current step: say first where it belongs (fix → checks again before shipping; new feature after
  launch → ios-extend; changed earlier decision → reopen that step). After it: `progress.py log "<what changed>"`.
- Before any archive, upload, TestFlight or submit: follow `~/.agents/skills/ios-ship/SKILL.md`. If
  `progress.py ship-check` says NOT READY, stop and tell me what to run; no upload steps until it says READY TO SHIP.
