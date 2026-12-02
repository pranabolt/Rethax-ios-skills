---
name: ios-aso
description: "Step 6 of 17 of the ios- skills. App Store search optimization. Finds the words people type into App Store search when they have the problem the iOS app solves, judges each by relevance, popularity and competition, and drafts the app name (30 characters), subtitle (30 characters) and keyword field (100 bytes) within Apple's rules (no competitor names, no prices, no \"best\", no repeated words). Checks the limits with a script. Writes appdev/aso-brief.md. Use when the user says \"/ios-aso\", \"ASO\", \"App Store keywords\", \"app name and subtitle\", \"how do people find my app\", or after ios-story. Requires a done step 5."
disable-model-invocation: true
---

# ios-aso

Step 6 finds the words people search for on the App Store, and drafts the name, subtitle and keyword field. Most downloads of an indie app come from App Store search, and Apple indexes only these three fields plus the in-app purchase names, so every character counts.

First read [../ios-status/references/conventions.md](../ios-status/references/conventions.md).

## CRITICAL

- Run `progress.py start aso`. If `BLOCKED`, stop.
- **Fetch the limits first**: https://developer.apple.com/help/app-store-connect/reference/app-information and https://developer.apple.com/help/app-store-connect/reference/platform-version-information. Checked 2026-12-02: name 2 to 30 characters, subtitle 30, keywords 100 bytes, promotional text 170, description 4000.
- **Rules (P3, T9):** no competitor or other app names, no trademarks, no prices or "free", no "best", "#1", "top", no category names Apple already indexes ("app"), no irrelevant popular words. The name is unique on the store: check with the iTunes Search API.
- **No keyword stuffing in the name.** "Tally: Habit Tracker" is fine. "Tally Habit Tracker Daily Goals Routine Planner" is rejected.
- Run `progress.py check-metadata appdev/aso-brief.md` before marking done.

## Workflow

```
- [ ] Step 1: Gate and read
- [ ] Step 2: Explain and check for a keyword tool
- [ ] Step 3: Collect candidate keywords
- [ ] Step 4: Score them
- [ ] Step 5: Draft name, subtitle, keywords
- [ ] Step 6: Confirm, write, check, mark done
```

### Step 1: Gate and read

Read `research/icp.md` (their words), `competitors.md` (their names and subtitles, and the "never use" list), `story.md`, `features.md`, `app.md` (name).

### Step 2: Explain and check for a tool

> Step 6 of 17: App Store search. We find the words people type into App Store search for this problem. Apple reads your name, subtitle and a hidden 100-character keyword field. We fill them with the right words, inside Apple's rules.

Check for a connected ASO tool (an MCP server for AppTweak, Appfigures, Sensor Tower, Astro or similar). If there is none, say so: the step works with free signals, and the popularity numbers are estimates. Apple Search Ads (searchads.apple.com) shows a free popularity score for keywords; the user can look them up and paste them. One question: "Do you have one of these, or shall I use free signals?"

### Step 3: Collect candidates

From: the ICP words; competitor names and subtitles (the words, never the brand names); App Store search suggestions (type the start of a phrase in the App Store app, or ask the user to); `https://itunes.apple.com/search?term=<word>&entity=software&country=us&limit=50` (how many apps, how strong the top ones are). Aim for 40 to 80 candidates. Use single words and short phrases.

### Step 4: Score them

For each: **relevance** (1 to 5: does it describe the app's job?), **popularity** (tool or Search Ads score, else estimate from suggestions), **competition** (rating counts of the top 10 results). Prefer high relevance, medium popularity, beatable competition. Read [references/keywords.md](references/keywords.md).

### Step 5: Draft

Make three options for the name + subtitle pair, with the keyword field for each. Rules from the reference: no word twice across name, subtitle and keywords; commas, no spaces; singular or plural, not both; no words already in the name.

### Step 6: Confirm, write, check, mark done

Show the three options in one line each, with your pick and why. Ask which one. Write `appdev/aso-brief.md` with the chosen one in a ```metadata block, the other two below, and the scored keyword table. Run `progress.py check-metadata appdev/aso-brief.md`, then `progress.py done aso`.

> Saved in `appdev/aso-brief.md`. Step 16 uses it for the store page.
>
> Next we write every screen of the app as text first: onboarding, the main screens, the paywall, settings, empty states and errors.
>
> Next: step 7 of 17: flows and copy, /ios-flows

## Files

| Reads | Writes |
|---|---|
| `research/icp.md`, `competitors.md`, `story.md`, `features.md`, `app.md` | `appdev/aso-brief.md` |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
