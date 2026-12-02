# Conventions of the ios- skills

Each `ios-` skill reads this file first. It holds the rules that every step shares.

## The path

The `ios-` skills take one iOS app from idea to the App Store in 17 steps, plus a setup step. The steps run in a fixed order. **A step never starts before the step before it is done.**

| Step | Skill | Writes |
|---|---|---|
| Setup | `/ios-new-app` | `appdev/app.md`, `appdev/features.md`, `appdev/progress.json` |
| 1 | `/ios-offer` | `appdev/brief.md` |
| 2 | `/ios-research` | `appdev/research/icp.md` |
| 3 | `/ios-competitors` | `appdev/competitors.md` |
| 4 | `/ios-compliance` | `appdev/compliance.md` |
| 5 | `/ios-story` | `appdev/story.md` |
| 6 | `/ios-aso` | `appdev/aso-brief.md` |
| 7 | `/ios-flows` | `appdev/flows.md` |
| 8 | `/ios-functionality` | `appdev/functionality.md` (data, rules, edge cases, acceptance criteria, test plan) |
| 9 | `/ios-lofi` | `appdev/wireframes/wireframe.html` |
| 10 | `/ios-design-system` | `appdev/brand.md`, `DesignSystem.swift` in the app |
| 11 | `/ios-build` | the SwiftUI screens and logic, unit and UI tests, `appdev/build/build-report.md` |
| 12 | `/ios-paywall` | StoreKit 2 + RevenueCat code, `appdev/paywall.md` |
| 13 | `/ios-assets` | app icon, `appdev/assets/` |
| 14 | `/ios-polish` | fixes in the app, flow tests on every device, `appdev/polish.md` |
| 15 | `/ios-review-checks` | fixes in the app, `appdev/review-checks.md` |
| 16 | `/ios-store-listing` | `appdev/store-listing.md` |
| 17 | `/ios-measure` | `appdev/measure.md` |
| After launch | `/ios-extend` | `appdev/features/<name>/` |

Before every upload (first version, every update, TestFlight): `/ios-ship`.

Helpers: `/ios-next` (run the next step, then ask to continue), `/ios-status` (where am I), `ios-sim` (build, run, test and screenshot in the Simulator).

`appdev/` sits in the repo root of the app. One repo is one app. The skills only write inside `appdev/` and the app's Xcode project. They never touch other folders without asking.

## The gate (run it, do not skip it)

`<skills>` is the folder that holds the `ios-*` skill folders, the parent of the folder of the SKILL.md you are following. The gate script is `<skills>/ios-status/scripts/progress.py`. Run it from inside the app's repo.

0. **At the start of every ios- skill** (steps and helpers), run `python3 <skills>/ios-status/scripts/progress.py brief` and show its lines to the user in a short block: how far the app is, what is in progress, what was done recently, the warnings, and what is next. If the user asked for something else than the next step, say so in one line ("You're on step 11; this jumps ahead to ...") before going on.
1. **At the start of each step**, run `python3 <skills>/ios-status/scripts/progress.py start <step>`.
   - If it prints `BLOCKED`, stop. Tell the user, in one or two lines, which step is not done and which command finishes it. Do not do any work of the blocked step. Do not offer to "just do it anyway". If the user insists, explain that each step reads the files of the steps before it, so a skipped step makes the later work guess. The order is fixed.
   - If it prints `WARNING` about a stale step, tell the user and recommend re-running that step first.
2. **At the end of each step**, after the user confirmed the result, run `python3 <skills>/ios-status/scripts/progress.py done <step>`.
   - If it prints `NOT DONE`, fix each listed problem (or ask the user for what is missing), then run it again. The step is not finished until the script prints `DONE`.
3. A file can keep a question for later as a line with `[OPEN]`. A step with an `[OPEN]` line in its output cannot be marked done. Resolve each one with the user first.
4. Only `paywall` and `measure` can be skipped, and only for an app whose brief says `Business model: free`: `progress.py skip <step> --reason "..."`.
5. To redo an earlier step: `progress.py reopen <step>`. Later done steps become `stale`, and the user re-checks them in order.

Never edit `appdev/progress.json` or `appdev/checks-snapshot.json` by hand. Never mark a step done for the user without their confirmation.

## Memory: work done in between

`appdev/progress.json` is the memory of the app across sessions and agents: the steps, a history of events, and the releases. `appdev/checks-snapshot.json` records the app's files when the App Review checks last passed, so any later change is caught before the next upload.

- **Work outside a step** (the user asks for a fix, a tweak, a new screen, a dependency, while on another step or after launch): before doing it, say in one line where it belongs:
  - a bug fix or small tweak: fine now; it means the checks run again before shipping;
  - a new feature, screen, purchase, permission, SDK or data type: after launch it goes through `/ios-extend`; before launch, into the step that owns it (`progress.py reopen <step>` if that step is done, with the user's yes);
  - a change to an earlier decision (offer, compliance, flows, functionality, design): reopen that step.
  Then, after the work, run `progress.py log "<one line: what changed>"` so the next session and any other agent knows.
- **Before any upload** (archive, TestFlight, App Store, "ship", "submit", "release"): run `/ios-ship`. Never give upload steps while `progress.py ship-check` says `NOT READY`.

## Talking to the user

The user builds their own app with these steps. Guide them. Do not do a step without them.

- **Open:** say where they are in one line, for example "Step 6 of 17: App Store search". Then say in two or three plain lines what the step does and why it comes now.
- **Ask one question in each message.** Keep each message short, about 10 lines. Suggest an answer from what you found, so the user confirms or corrects and does not start from zero.
- **Confirm before you write.** Show what you will write or change and where. Wait for a yes.
- **Plain words.** "The paywall shows the weekly price larger than the price people pay, and Apple rejects that", not "violates 3.1.2(c) price prominence".
- **Close:** say what you made and where, and why the next step is next. End with one line: `Next: step N of 17: <name>, /ios-<skill>`. **Do not start the next step**, unless the step was started by `/ios-next`: then ask "Continue to step N: <name>?" and start it only on a yes.
- **Any agent.** These skills run in any agent that reads `SKILL.md` files (Claude Code, Codex, Gemini CLI, OpenCode, Grok Build, Copilot, Cursor...). The user may start a step with `/ios-<skill>`, `$ios-<skill>`, or in words ("use the ios-offer skill", "next ios step"). Treat them all the same. If you cannot run subagents, do their work yourself, one after the other. If you cannot show images, describe what you saw in the screenshots you read.
- Save what the user prefers (for example `"openFiles": false`, `"checkpointCommits": true`) in `appdev/preferences.json`, and respect it in later steps.
- Never send, post, email, upload or submit anything for the user. Never sign in to App Store Connect or RevenueCat for them. Give them the exact clicks.

## The rules that protect the developer account

Apple ends developer accounts for fraud and repeated or deliberate violations. Each step follows these rules, and a step stops and explains when a request breaks one. Then it offers a compliant way to reach the same goal.

1. **Never fake anything.** No made-up reviews, ratings, testimonials, user counts, press logos, awards or numbers. No screenshots of features the app does not have. If there is no proof, the claim is toned down or cut.
2. **No hidden or switchable behavior.** No features hidden from App Review, no remote flags that change what the app is after review, no code downloaded to add features, no obfuscation to hide a feature (guidelines 2.3.1, 2.5.2, 2.5.19). DEBUG-only helpers stay inside `#if DEBUG`.
3. **No review or ranking manipulation.** Ask for ratings only with the system `requestReview` API. Never pay, reward or gate content for a rating or review. Never ask only happy users to rate in a way that filters out unhappy ones before the system prompt. No fake downloads, no review swaps (5.6.1, 5.6.3, 3.2.2(x)).
4. **No copycats or spam.** Do not copy the name, icon, look or text of another app. Do not ship several near-identical apps (4.1, 4.3).
5. **Honest money.** All digital unlocks go through StoreKit 2 in-app purchase. The paywall shows the real billed price most clearly, the period, the renewal, the trial terms, Restore, and links to Terms and Privacy. No fake timers, no fake discounts, no hidden close buttons (3.1.1, 3.1.2).
6. **Honest data.** Collect only what the app needs. Ask permission at the moment of use, with a clear purpose string. Declare everything in the privacy label and the privacy manifest, including data that SDKs collect (5.1.1, 5.1.2).
7. **Honest metadata.** The name, subtitle, keywords, screenshots and description describe the real app. No competitor names or trademarks in keywords (2.3.7).

The full checklist, with section numbers, is in [app-review-rules.md](app-review-rules.md). After step 4, the app's own rules are in `appdev/compliance.md`. Each later step reads it and checks its own work against it.

## Fresh facts

Apple changes its rules and specs. The reference files were checked on 2026-12-02 (App Review Guidelines last updated 2026-10-16). When a step depends on a limit or a spec (screenshot sizes, character limits, SDK minimums, the guidelines), fetch the source page named in the reference first. If the page says something different, follow the page and tell the user what changed. If the page cannot be fetched, use the reference and say that it was checked on 2026-12-02.

## Existing apps: what exists comes first

When the app already has screens (stage `building`, `live` or `earning`, or any SwiftUI/UIKit views in the project):

- **Keep what works.** Never rewrite, restyle or reorder a working screen to match a template or a plan. Change a screen only when the user agreed to that change.
- **Every screen gets a mark** in `flows.md`: `keep` (no change), `change` (the agreed change only), or `new`. Steps 9 to 14 work only on `change` and `new` screens. The exception is the compliance items of `compliance.md`, which are added where they are missing, in the existing style.
- **The current look is the design system** unless the user asks for a new one (step 10 then documents it; it does not redesign).
- **Existing users keep what they paid for.** Purchase changes never take away an unlock or subscription that a user already has (B11).
- **The project's own rules win on code.** If the repo has `AGENTS.md`, `CLAUDE.md`, `GEMINI.md` or `.cursorrules`, read them first and follow their code style, architecture and minimum iOS. If they conflict with a step on code, follow the project's rules and say so. Apple's rules (compliance) are never relaxed.

## The stack

- **iOS only.** iPhone first. iPad runs the app too: either a real iPad layout or the iPhone app in compatibility mode, and App Review tests both. `app.md` records which.
- Swift and SwiftUI. Minimum iOS **18.0** in every target (recorded in `app.md`). Use iOS 18 APIs freely; anything newer needs an `if #available` check with a fallback.
- Payments: **StoreKit 2 only**, written in the app's own code.
- Revenue tracking: **RevenueCat, only as a tracker**, configured with `purchasesAreCompletedBy: .myApp`. RevenueCat never makes or finishes a purchase, and the app uses no RevenueCat paywalls.
- No other analytics, ad or tracking SDK unless the user adds one. If they do, re-run `/ios-compliance`, because the privacy label and manifest change.

## Code safety

- Before a step changes app code (steps 11 to 15), check `git status`. If there are uncommitted changes, ask the user if you may make a checkpoint commit first (save `"checkpointCommits": true` once they say yes to always). Never push.
- Build with `ios-sim` after each change round. A step that changes code is not done until the build succeeds **and the tests pass** (`sim.py test`). A failing test is fixed in the code, never by deleting or weakening the test, unless the user agrees that the rule in `functionality.md` changed (then change `functionality.md` first).
- Never put secrets in code. A RevenueCat **public** SDK key is fine in the app. App Store Connect keys and `.p8` files never go in the repo.

## Subagents

Steps that check many things (polish, review-checks) run checkers as subagents at the same time, at high effort. A subagent does not see this conversation, so give it the absolute paths, its part of the checklist and the return format. If subagents are not available, do the checks one after the other.
