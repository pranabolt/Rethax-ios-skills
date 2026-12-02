# Rethax iOS skills

AI agent skills that take an iOS app from idea to the App Store, step by step, with Apple's App Review rules built in. For Claude Code, Codex, Gemini CLI, OpenCode, Grok Build, Copilot, Cursor and any agent that reads `SKILL.md` files.

Made by **Rethax**, [@rethaxman](https://x.com/rethaxman) on X.

18 step skills plus 5 helpers that take one iOS app from idea to the App Store. Each step is locked until the one before it is done. The structure is inspired by Danny Postma's landing-page course; all the content is original and written for iOS.

## Install (once)

Needs macOS with Xcode, Python 3 and git.

```
git clone https://github.com/pranabolt/Rethax-ios-skills.git
cd Rethax-ios-skills
./install.sh
```

Update later with `git pull` (the skills are linked, so every agent gets the update).

```
./install.sh            # links skills/ios-* into ~/.claude/skills (edits here apply to every project)
./install.sh --copy     # or copy them instead
./install.sh --remove   # uninstall
```

Restart your agent after installing.

## Works with any agent

The skills use the open `SKILL.md` format. `install.sh` links them into:

| Folder | Read by |
|---|---|
| `~/.claude/skills` | Claude Code, OpenCode, GitHub Copilot |
| `~/.agents/skills` | Codex, Gemini CLI, OpenCode, GitHub Copilot, Cursor |
| `~/.grok/skills` | Grok Build (if installed) |
| `~/.cursor/skills` | Cursor (if installed) |

How to start a step:

| Agent | Type |
|---|---|
| Claude Code, Grok Build | `/ios-new-app` |
| Codex | `$ios-new-app` (or pick it in `/skills`) |
| Gemini CLI | "use the ios-new-app skill" (check with `/skills list`; enable Agent Skills in settings if it is off) |
| OpenCode, Copilot, Cursor, others | "use the ios-new-app skill" |

Check that an agent sees them: Gemini `gemini skills list`, Grok `grok inspect`, Codex `/skills`, Claude Code `/ios` + Tab.

**An agent without skills support:** paste [`agents/AGENTS-ios-skills.md`](agents/AGENTS-ios-skills.md) into that project's `AGENTS.md` (or `GEMINI.md`, `.cursorrules`, and so on). It tells the agent where the skills are and how to run them.

Notes:
- The step lock, the checks and the Simulator helper are plain Python 3 scripts, so they work in every agent that can run shell commands.
- Some agents can't run subagents in parallel; they do the checks one after another (slower, same result).
- If an agent does not follow symlinks, run `./install.sh --copy` (then run it again after each update).

## The easy way: /ios-next

Type `/ios-next` (Codex: `$ios-next`; others: "use the ios-next skill"). It runs whichever step is next, and when that step is done it asks "Continue to step N?". Say yes to go on, or stop any time: `/ios-next` picks up at the right step later, in any agent. In a new app it starts with setup.

## Before every upload: /ios-ship

`/ios-ship` is the gate before any upload (first version, every update, TestFlight). It checks that every step is done, no change is half-finished, nothing in the app changed since the App Review checks passed (a quick fix in between counts), no placeholders are left, and the build number is new. If anything is off it tells you the one command to run; if all is well it runs the project's `SHIP-CHECK.md` (if it has one), asks for the real-device test, gives the upload clicks, and records the release.

The memory is `appdev/progress.json`: every step, every event (`progress.py history`), work done outside the steps (`progress.py log`), and every release. `/ios-status` shows it all. Paste [`agents/AGENTS-ios-skills.md`](agents/AGENTS-ios-skills.md) into your project's `AGENTS.md` (or `CLAUDE.md`, `GEMINI.md`), and every agent checks it at the start of a session and before any upload, even when you do not type an ios- command.

## Use (for each app)

Open the app's folder (or an empty folder for a new idea) in your agent and run the steps in order. Use `/ios-status` at any time to see where you are.

| Step | Command | Result |
|---|---|---|
| Setup | `/ios-new-app` | `appdev/app.md`, `features.md` |
| 1 | `/ios-offer` | who it's for, business model, StoreKit products |
| 2 | `/ios-research` | customer profile from real reviews and forums |
| 3 | `/ios-competitors` | the gap you own, copycat/spam check |
| 4 | `/ios-compliance` | every Apple rule that applies, as concrete items |
| 5 | `/ios-story` | one-liner, pillars, voice |
| 6 | `/ios-aso` | name, subtitle, keywords (limits checked) |
| 7 | `/ios-flows` | every screen as text, compliant paywall and settings |
| 8 | `/ios-functionality` | data, exact rules, edge cases, acceptance criteria, test plan |
| 9 | `/ios-lofi` | clickable black-and-white wireframes |
| 10 | `/ios-design-system` | `brand.md` and `DesignSystem.swift`, contrast checked |
| 11 | `/ios-build` | logic + unit tests, SwiftUI screens + UI tests, built, tested and screenshotted |
| 12 | `/ios-paywall` | StoreKit 2 purchases, with RevenueCat for tracking only |
| 13 | `/ios-assets` | app icon and App Store screenshots |
| 14 | `/ios-polish` | tap-through tests on iPhone, small iPhone, iPad, large text; accessibility, dark mode |
| 15 | `/ios-review-checks` | App Review audit; every blocker must be fixed |
| 16 | `/ios-store-listing` | every App Store Connect field, plus a submission checklist |
| 17 | `/ios-measure` | RevenueCat and App Store Connect numbers, weekly routine |
| After | `/ios-extend` | next feature or version, same checks |

## How the lock works

`skills/ios-status/scripts/progress.py` keeps `appdev/progress.json`. A step:
- cannot start until the previous step is `done`;
- cannot be marked done while its output file is missing or contains an `[OPEN]` item;
- cannot be marked done with App Store text over Apple's limits;
- cannot be marked done without a successful build (build, paywall, polish, review checks);
- cannot be marked done without a passing test run (build, paywall, polish, review checks);
- the functionality step must have a data model, rules, acceptance criteria and a test plan;
- cannot be marked done with an unfixed blocker (review checks).

Only a free app can skip the paywall and measure steps.

## Keeping it current

The rules were checked on 2026-12-02 (App Review Guidelines updated 2026-10-16; RevenueCat SDK 5.106.0). The skills fetch Apple's pages again at run time and follow the page if it changed. To update the reference files, edit `skills/ios-status/references/app-review-rules.md`.

## Disclaimer

These skills help you follow Apple's rules; they do not guarantee approval. Only Apple approves apps. Check Apple's current App Review Guidelines yourself before you submit.

## License

Free to use, not to resell: [PolyForm Noncommercial 1.0.0](LICENSE.md). Free for personal, hobby, study and non-profit use. Selling these skills, or using them commercially, needs permission from Rethax ([@rethaxman](https://x.com/rethaxman) on X).
