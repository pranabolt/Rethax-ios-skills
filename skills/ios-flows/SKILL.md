---
name: ios-flows
description: "Step 7 of 17 of the ios- skills. Writes every screen of the iOS app as text before any design or code: the screen map and navigation, onboarding (the plan from the story, aimed at the first win), the core screens, permission pre-prompts with honest purpose strings, the paywall copy with every element Apple requires (billed price, period, renewal, trial terms, Restore, Terms and Privacy links, close button), settings (privacy, terms, support, restore, manage subscription, delete account), empty states, errors and notifications. Then a fresh reader removes lines that sound like AI. Writes appdev/flows.md. Use when the user says \"/ios-flows\", \"write the screens\", \"app copy\", \"onboarding\", \"paywall copy\", \"user flow\", or after ios-aso. Requires a done step 6."
disable-model-invocation: true
---

# ios-flows

Step 7 writes the whole app as text: which screens exist, how they connect, and every word on them. Words are cheap to change now and expensive after the build. The wireframes, the design and the code all follow this file word for word.

First read [../ios-status/references/conventions.md](../ios-status/references/conventions.md).

## CRITICAL

- Run `progress.py start flows`. If `BLOCKED`, stop.
- **Every item in "In-app items to build" of `compliance.md` gets a place on a screen** in this file. The gate does not check this; you do. List them at the end of `flows.md` with the screen where each one lives.
- **The paywall follows [references/paywall.md](references/paywall.md) exactly.** It is the most common reason for rejecting a subscription app.
- **No dark patterns:** no fake countdown, no fake "only today" discount, no pre-checked trial toggle that hides the price, no close button that appears late or is hard to see, no "Continue" button that starts a paid trial without saying so, no guilt-trip text on the close button ("No, I don't want to be healthy") (T3, B8).
- **No login wall** unless `brief.md` says the account is core (L5). If there is a login, a reviewer must be able to use the demo account.
- **Ratings:** only with the system prompt (`requestReview`), after a moment of success, never at first launch, never with a custom "Do you like the app?" filter before it, never with a reward (T4).
- **Permissions:** ask at the moment of use, with a short pre-prompt screen that explains why. The system purpose strings are written here, in full.
- Use the words of `story.md` and `icp.md`, and the voice rules of `story.md`.

## Workflow

```
- [ ] Step 1: Gate and read
- [ ] Step 2: Explain
- [ ] Step 3: The screen map (confirm before writing copy)
- [ ] Step 4: Write each screen
- [ ] Step 5: Voice pass (fresh reader)
- [ ] Step 6: Compliance pass
- [ ] Step 7: Confirm, write, mark done
```

### Step 1: Gate and read

Read `brief.md`, `story.md`, `research/icp.md`, `features.md`, `compliance.md`, `aso-brief.md`, `app.md`. If there is code, read the current views, so the map matches what exists.

### Step 2: Explain

> Step 7 of 17: flows and copy. We write every screen of the app as text: what is on it, where each button goes, and every word. Changing words now takes seconds; after the build, it takes code. Your paywall and settings get everything Apple checks for.

### Step 3: The screen map

Propose the screens and the navigation as a short tree (tabs, stacks, sheets). Use [references/screens.md](references/screens.md) for the screens most apps need. Each screen gets a short `id` in kebab-case (`today`, `paywall`, `settings`); step 11 uses it for the DebugScreen router. **For an existing app**, start from the screens that exist, and mark each one `keep`, `change` or `new` in the map. Write the words of a `keep` screen as they are in the app today (copied from the code), and ask about changes only where the research, the compliance plan or the user gives a reason. Ask: "Is this the right set of screens?" Change it until the user agrees.

### Step 4: Write each screen

For each screen, in the format of [references/screens.md](references/screens.md): its job, what it shows, every word (titles, body, buttons, labels, placeholders, empty state, errors), where each action goes, and the free/paid state. Onboarding follows the plan of `story.md` and ends at the first win, not at the paywall alone. Show the user the screens in groups (onboarding, core, paywall, settings), one group per message, and change them until they agree.

### Step 5: Voice pass

Start a subagent (high effort) that did not write the copy. Give it the path of `flows.md`, the voice and words sections of `story.md`, and the "Writing tells to remove" list of [../ios-story/references/story.md](../ios-story/references/story.md). It rewrites each line that sounds written by an AI, keeps the meaning, keeps all required paywall elements, and returns the list of changes. Show the user the changes in short form.

### Step 6: Compliance pass

Check the copy against `compliance.md` and the rules in [references/paywall.md](references/paywall.md). Fix what is missing. Add the "Compliance placement" table at the end of `flows.md`.

### Step 7: Confirm, write, mark done

Write `appdev/flows.md`. Run `progress.py done flows`.

> Saved in `appdev/flows.md`: <n> screens, with every word.
>
> Next we decide how each feature works underneath: the data it keeps, its exact rules, what happens in odd cases, and how we will test that it works.
>
> Next: step 8 of 17: functionality, /ios-functionality

## Files

| Reads | Writes |
|---|---|
| `brief.md`, `story.md`, `research/icp.md`, `features.md`, `compliance.md`, `aso-brief.md`, `app.md` | `appdev/flows.md` |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
