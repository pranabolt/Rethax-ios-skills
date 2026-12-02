---
name: ios-story
description: "Step 5 of 17 of the ios- skills. Turns the research into the story the iOS app tells everywhere (onboarding, paywall, App Store page, screenshots, notifications). The user is the hero with a problem; the app is the guide with a plan; the story ends in a clear success. Adds a one-liner, three messaging pillars backed by real features, the voice of all app text, and words to avoid. Writes appdev/story.md. Use when the user says \"/ios-story\", \"positioning\", \"one-liner\", \"messaging\", \"voice of my app\", or after ios-compliance. Requires a done step 4."
disable-model-invocation: true
---

# ios-story

Step 5 writes the story the app tells, once, so the onboarding, the paywall, the store page and the screenshots all say the same thing in the same voice.

First read [../ios-status/references/conventions.md](../ios-status/references/conventions.md).

## CRITICAL

- Run `progress.py start story`. If `BLOCKED`, stop.
- **Each pillar rests on a real feature** of `features.md` (shipped, or planned for version 1). A pillar without a feature is a promise the app cannot keep, and misleading metadata is rejected (P1, T9).
- **No claims you cannot prove.** No "#1", "best", "most popular", "trusted by thousands", "clinically proven", unless there is proof (P3, C4). Use the words of users from `icp.md`.
- Respect `compliance.md`: a health app does not promise a diagnosis; an AI app does not promise accuracy.

## Workflow

```
- [ ] Step 1: Gate and read
- [ ] Step 2: Explain
- [ ] Step 3: The story, part by part (one question per message)
- [ ] Step 4: One-liner, pillars, voice
- [ ] Step 5: Confirm, write, mark done
```

### Step 1: Gate and read

Read `brief.md`, `research/icp.md`, `competitors.md`, `features.md`, `compliance.md`.

### Step 2: Explain

> Step 5 of 17: story. We write the story your app tells, once: who the user is, what is in their way, how your app helps, and what life looks like after. Your onboarding, paywall, store page and screenshots all come from it, so they agree with each other.

### Step 3: The story

Use [references/story.md](references/story.md). Fill each part from the research, suggest it, and let the user correct it, one part per message:

1. **The hero** and what they want (from the ICP situation).
2. **The problem**: outside (the practical problem), inside (how it feels), and why it is not fair (the philosophical problem). Use their quotes.
3. **The guide**: why the user can trust this app (empathy: "we know this feeling"; authority: a real fact, never a fake number).
4. **The plan**: three steps from download to the first win (these become the onboarding).
5. **The call to action**: the one main action in the app, and the paywall action.
6. **Success** and **what is at stake** if they do nothing.

### Step 4: One-liner, pillars, voice

- **One-liner** (the elevator line): problem, then the app as the answer, then success. For example: "Most habit apps make you feel guilty. Tally is a one-tap tracker that celebrates streaks, so you keep going."
- **Three pillars**: each one a benefit, the feature that proves it, and a user quote.
- **Voice**: three adjectives with a "this, not that" line each, plus rules for app text: sentence case, short buttons with verbs ("Start tracking", not "Submit"), how to address the user, emoji yes or no, how errors sound.
- **Words**: words to use (from the ICP) and words to avoid (jargon, competitor names, "seamless", "revolutionary", "unlock your potential").

### Step 5: Confirm, write, mark done

Show the one-liner, the pillars and the voice. Write `appdev/story.md`. Run `progress.py done story`.

> Saved in `appdev/story.md`.
>
> Next we find the words people type into App Store search when they have this problem. Your app name, subtitle and keywords come from them.
>
> Next: step 6 of 17: App Store search, /ios-aso

## Files

| Reads | Writes |
|---|---|
| `brief.md`, `research/icp.md`, `competitors.md`, `features.md`, `compliance.md` | `appdev/story.md` |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
