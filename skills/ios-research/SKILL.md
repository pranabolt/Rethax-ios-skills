---
name: ios-research
description: "Step 2 of 17 of the ios- skills. Builds the ideal customer profile (ICP) of the iOS app from real words of real people: the app's own App Store reviews and user feedback when it is live, and otherwise App Store reviews of similar apps, Reddit and forums. Uses the SPICED shape (situation, pain, impact, critical event, decision) and keeps the exact quotes with their source. Writes appdev/research/icp.md. Use when the user says \"/ios-research\", \"who are my users\", \"customer research for my app\", \"ICP\", \"what do users complain about\", or after ios-offer. Requires a done step 1."
disable-model-invocation: true
---

# ios-research

Step 2 finds how the users of this kind of app talk: what they are trying to do, what annoys them, and what makes them pay. The copy, the store page and the screenshots use their words, not ours.

First read [../ios-status/references/conventions.md](../ios-status/references/conventions.md).

## CRITICAL

- Run `progress.py start research`. If `BLOCKED`, stop.
- **Real quotes only.** Each quote has its source (app and review date, Reddit thread URL, forum URL). Never write a quote that you did not read. If a pain has no quote, it is a guess: mark it `(guess)`.
- Do not post, comment or message anyone for the user. Write survey or interview questions for the user to send.
- Quotes from reviews are research. They never appear in the app or on the store page as testimonials (T4, P5).

## Workflow

```
- [ ] Step 1: Gate and read
- [ ] Step 2: Explain and pick the sources
- [ ] Step 3: Collect
- [ ] Step 4: Build the ICP
- [ ] Step 5: Confirm, write, mark done
```

### Step 1: Gate and read

Read `appdev/app.md` (stage), `appdev/brief.md` (who, job), `appdev/features.md`.

### Step 2: Explain and pick the sources

> Step 2 of 17: research. I collect what real people say about this problem, in their own words. Your store page and screenshots will use those words, because people search and buy with them.

| Stage | Sources |
|---|---|
| `live`, `earning` | the app's own App Store reviews (all countries that matter), support emails or feedback the user pastes, a short in-app or email survey (you write the questions, the user sends it) |
| `idea`, `building` | App Store reviews of 3 to 5 similar apps (1, 2 and 3 stars for pains; 5 stars for what people love), Reddit and forum threads about the job |

Ask the user for anything only they have: support emails, survey results, notes from conversations. One question.

### Step 3: Collect

For App Store reviews, the public RSS feed works without a login:
`https://itunes.apple.com/<country>/rss/customerreviews/page=<1-10>/id=<app id>/sortby=mostrecent/json`
Find the app ID in the App Store URL (`id123456789`) or with `https://itunes.apple.com/search?term=<words>&entity=software&country=us`.

Use web search for Reddit and forums: "<job> app" , "best app for <job>", "<competitor> alternative", "I wish there was an app that".

Collect at least 30 quotes, more is better. Group them while you read. Keep each quote word for word.

### Step 4: Build the ICP

Use [references/icp.md](references/icp.md). Fill each part from the quotes. Then find:

- **The words** they use for the job and the pain (these feed the ASO keywords in step 6).
- **Switch triggers**: why they left another app (price, a bug, a missing feature, ads, a subscription for a simple tool).
- **Deal breakers**: what makes them delete an app (forced login, aggressive paywall at launch, data worries).

### Step 5: Confirm, write, mark done

Show the ICP in short form: the situation, the top three pains with one quote each, the switch triggers. Ask what is wrong or missing. Write `appdev/research/icp.md`, with all quotes and sources in a `## Quotes` section. Run `progress.py done research`.

> Saved in `appdev/research/icp.md`.
>
> Next we look at the apps your users compare you with, including doing nothing, and find the gap your app can own.
>
> Next: step 3 of 17: competitors, /ios-competitors

## Files

| Reads | Writes |
|---|---|
| `appdev/app.md`, `brief.md`, `features.md`, App Store reviews, forums | `appdev/research/icp.md` |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
