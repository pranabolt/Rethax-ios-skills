# Keywords on the App Store

## How Apple search reads the fields
- Indexed: app name, subtitle, keyword field, in-app purchase display names, the developer name, and the category. The description is **not** used for search ranking on the App Store.
- Words combine across fields: "habit" in the name and "tracker" in the keywords can match "habit tracker".
- Repeating a word gives nothing. Plural and singular are usually matched; use one.
- The keyword field is 100 **bytes**: non-Latin characters take more than one byte.
- Localizations: each App Store country reads some extra localizations (for example, the US store also reads English (UK) and Spanish (Mexico)). Adding a second English localization can give a second 100-byte keyword field. Use it only with relevant words.

## The keyword field
- Commas, no spaces: `streak,routine,goal,daily,reminder`
- No words already in the name or subtitle.
- No competitor names, trademarks, "app", "free", "best", the category name.
- Words longer than 2 characters.

## Picking the name
- Brand first, then 1 to 3 keywords: "Tally: Habit Tracker".
- Unique: search the store for the exact name.
- Easy to say and spell; no other app's brand inside it.

## The subtitle
- A benefit in the user's words, with 1 or 2 keywords: "Build streaks in one tap".
- No claims you cannot prove ("#1", "best"), no prices, no other apps.

## Format of appdev/aso-brief.md

````markdown
# App Store search: <App>

Checked limits on <date> at <URLs>.

## Chosen

```metadata
Name: Tally: Habit Tracker
Subtitle: Build streaks in one tap
Keywords: streak,routine,goal,daily,reminder,checklist,self,care,widget,progress,motivation
```

Why: <one line>

## Other options
1. Name / Subtitle / Keywords
2. ...

## Scored keywords
| Keyword | Relevance 1-5 | Popularity | Competition | Field |
|---|---|---|---|---|
| habit tracker | 5 | high | high | name |

## In-app purchase display names
<names that add relevant words, for example "Tally Pro: Unlimited Habits">
````
