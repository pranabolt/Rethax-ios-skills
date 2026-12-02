---
name: ios-competitors
description: "Step 3 of 17 of the ios- skills. Finds the apps that users compare the iOS app with, plus doing it by hand and doing nothing. Reads each competitor's App Store page (name, subtitle, screenshots, price, in-app purchases, rating, last update) and its reviews (what users love, hate and switch for). Finds the gaps the app can own, writes one \"better than X because Y\" line, and checks that the app is not a copycat or a clone in a saturated category (guidelines 4.1, 4.3). Writes appdev/competitors.md. Use when the user says \"/ios-competitors\", \"who are my competitors\", \"competitor apps\", \"find a gap\", or after ios-research. Requires a done step 2."
disable-model-invocation: true
---

# ios-competitors

Step 3 looks at the apps your users already know. It finds what they leave open, and it makes sure your app is different enough for Apple: copies and clones in crowded categories are rejected, and repeated ones cost the account (D1, D4, T6, T7).

First read [../ios-status/references/conventions.md](../ios-status/references/conventions.md).

## CRITICAL

- Run `progress.py start competitors`. If `BLOCKED`, stop.
- **Facts from the pages, with the date you read them.** Prices and ratings change.
- **Never copy.** Note what competitors do, to be different. Never take their name, icon style, screenshots, text or color scheme (D1, L16). If the user wants "like X but", the result must still have its own name, look and words.
- **The difference test (D4).** If the app is in a crowded category (habit trackers, timers, to-do, notes, wallpapers, flashlights, sound boards, dating, fortune telling, simple converters), the brief must have one clear difference that a reviewer sees in the first minute. If there is none, say so plainly and help the user find one before moving on. Record it.

## Workflow

```
- [ ] Step 1: Gate and read
- [ ] Step 2: Explain, and agree on the list of alternatives
- [ ] Step 3: Read each App Store page and its reviews (subagents, at the same time)
- [ ] Step 4: Find the gaps and the difference
- [ ] Step 5: Confirm, write, mark done
```

### Step 1: Gate and read

Read `appdev/brief.md`, `appdev/research/icp.md` (switch triggers name competitors), `appdev/features.md`.

### Step 2: Explain and agree on the list

> Step 3 of 17: competitors. I look at the apps your users compare you with, to find what they leave open. I also check that your app is clearly different, because Apple rejects copies and look-alike apps in crowded categories.

Find candidates with the iTunes Search API (`https://itunes.apple.com/search?term=<keyword>&entity=software&country=us&limit=25`) for the job words of the ICP, and the apps named in the research. Propose 3 to 6 apps, plus "do it by hand" (notes, a spreadsheet, a paper list) and "do nothing". Ask the user to confirm or change the list.

### Step 3: Read each app

For each app, start a subagent at the same time (high effort), with its App Store URL and ID, the output path, and [references/research.md](references/research.md). Each returns one section in that format. If subagents are not available, do them one after the other.

### Step 4: Find the gaps and the difference

Read [references/gaps.md](references/gaps.md). Write:

- **The gaps**: what users hate in the alternatives that your app does differently, each with a quote.
- **The one line**: "Better than <X> because <Y>", where Y is something the app really does (from `features.md`).
- **The difference a reviewer sees in the first minute** (D4).
- **Price position**: below, at, or above the alternatives, and why.
- **Names and words to avoid**: competitor names and trademarks never go in your keywords or name (P3).

### Step 5: Confirm, write, mark done

Show the gaps, the one line and the difference. Ask one question: "Is this the gap you want to own?" Write `appdev/competitors.md` in the format of [references/research.md](references/research.md). Run `progress.py done competitors`.

> Saved in `appdev/competitors.md`.
>
> Next is the compliance plan. Before we write copy or code, we list exactly which Apple rules apply to your app: data, permissions, accounts, payments, AI. Then every later step builds it right the first time.
>
> Next: step 4 of 17: compliance plan, /ios-compliance

## Files

| Reads | Writes |
|---|---|
| `brief.md`, `research/icp.md`, `features.md`, App Store pages and reviews | `appdev/competitors.md` |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
