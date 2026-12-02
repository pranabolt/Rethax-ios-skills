---
name: ios-status
description: "Shows where an iOS app is on the 17-step path of the ios- skills (setup, offer, research, competitors, compliance, story, ASO, flows, wireframes, design system, build, paywall, assets, polish, App Review checks, store listing, measure), which step is next, which steps are stale, what was done recently (also outside the steps), unfinished ios-extend changes, app files changed since the last App Review checks, and the last release. Also holds the shared rules (conventions.md, app-review-rules.md) and the step gate script that every ios- skill runs. Use when the user says \"/ios-status\", \"where am I\", \"what's next for my app\", \"which ios step\", or \"what step am I on\". Requires appdev/progress.json; if it is missing, refer to /ios-new-app."
disable-model-invocation: true
---

# ios-status

This skill tells the user where their app is on the path, and what to run next. It changes nothing.

## Workflow

1. Run `python3 <this skill's folder>/scripts/progress.py status` and `progress.py brief` from the app's repo (`progress.py history` if the user asks what was done).
   - If it says there is no `appdev/progress.json`, tell the user to run `/ios-new-app` first, and stop.
2. Show the result as a short list: done steps in one line ("Done: setup, 1 to 6"), the current step, and stale steps, if any.
3. Show each `WARNING` line in plain words: an unfinished change (continue with `/ios-extend`), app files changed since the checks (they need checking again before shipping: `/ios-ship`).
4. For a stale step, say in one line why it is stale (an earlier step was redone) and recommend re-running it before moving on.
5. End with the `Next:` line of the script.

Do not start the next step. Do not edit `progress.json`.

## Shared files of the ios- skills

| File | What it is |
|---|---|
| [references/conventions.md](references/conventions.md) | The path, the gate, how to talk to the user, the account-safety rules, the stack |
| [references/app-review-rules.md](references/app-review-rules.md) | The App Review checklist with IDs, and the step that owns each rule |
| [scripts/progress.py](scripts/progress.py) | The gate and memory: `init`, `status`, `brief`, `next`, `gate`, `start`, `done`, `skip`, `reopen`, `log`, `history`, `changes`, `checked`, `ship-check`, `shipped`, `check-metadata` |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
