---
name: ios-next
description: "Runs the ios- steps one after another, so the user does not need to remember step names. Finds the next unfinished step of the iOS app (or the one in progress) with the step gate, runs that step's skill in full in this conversation, and when the step is marked done asks \"Continue to step N?\" before starting the next one. Starts with setup (ios-new-app) in a repo without appdev/. After all 17 steps it continues an open ios-extend change or offers ios-ship when something changed since the last checks. Use when the user says \"/ios-next\", \"next step\", \"continue\", \"keep going\", \"run the next ios step\", or \"go through the steps\"."
disable-model-invocation: true
---

# ios-next

Runs the path step by step without the user typing each command. Each step still asks its own questions and waits for the user's approval before it writes files or changes code; `ios-next` only removes the need to remember what comes next.

First read [../ios-status/references/conventions.md](../ios-status/references/conventions.md).

## CRITICAL

- **The gate decides the step, never you.** Always ask `progress.py next`; never pick a step from memory or skip one.
- **Run the step exactly as its own SKILL.md says**, including its gate (`start`), its questions one at a time, its confirmations, and its `done` check. Do not shorten a step because you are running several.
- **Ask before each next step.** After a step prints `DONE`, ask: "Continue to step N: <name>?" Start it only on a yes. On "stop", "later" or no answer, end with: "Progress is saved. Run /ios-next any time to continue."
- **A step that is not done is never left behind.** If `done` prints `NOT DONE`, stay in that step until it is fixed, as its SKILL.md says.

## Workflow

0. Run `progress.py brief` and show it (where the app is, recent work, warnings).
1. If there is no `appdev/progress.json` in the repo: tell the user this app is not set up yet, then read [../ios-new-app/SKILL.md](../ios-new-app/SKILL.md) and run it.
2. Run `python3 <skills>/ios-status/scripts/progress.py next`. It prints `<key> | <label> | <skill folder> | <state>` or `all-done`.
   - `all-done`: run `progress.py brief` and follow its `Next:` line: an open change → continue `/ios-extend`; app files changed since the checks, or no release recorded yet → offer `/ios-ship` (it tells what to re-check); nothing pending → say all 17 steps are done and `/ios-extend` adds the next feature or version. Ask before starting any of them.
   - `in-progress`: say "Continuing <label>, where we left off." Read that step's output files to see how far it got, and continue from there.
   - `stale`: say which earlier step changed, and that this step is re-checked now.
   - `not-started`: say "<label>" in one line.
3. Read `<skills>/<skill folder>/SKILL.md` (`<skills>` is the parent folder of this skill's folder) and follow it from its first step to its end, including `progress.py done`.
4. When the step is `DONE`, give its normal close (what was made, why the next step is next), then ask: "Continue to step N: <name>?" (from `progress.py next`).
5. On yes, go back to 2. On no, stop as described in CRITICAL.

## Long sessions

The build steps (11 to 15) are long. If the conversation is very long, or the user wants a break, stop after a step is `DONE`: everything is saved in `appdev/`, and `/ios-next` in a new session (in any agent) continues at the right step.

## Files

| Reads | Writes |
|---|---|
| `appdev/progress.json`, the SKILL.md of each step it runs | whatever each step writes |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
