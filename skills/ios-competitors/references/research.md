# Reading one competitor app

## Sources

- App Store page: `https://apps.apple.com/<country>/app/id<id>`
- Lookup JSON (price, rating count, version date, genre, description): `https://itunes.apple.com/lookup?id=<id>&country=us`
- Reviews RSS (no login): `https://itunes.apple.com/us/rss/customerreviews/page=1/id=<id>/sortby=mostrecent/json` (pages 1 to 10)
- The developer's website, for the in-app pricing if the page does not show it.

Read at least 50 reviews: all 1 to 3 stars of the last year, and some 5 stars.

## Return format (one section per app)

```markdown
## <App name> (id<id>), read <date>

- **Name / subtitle:** <name> / <subtitle>
- **Promise:** <the first line of the description, or the first screenshot caption>
- **Price:** <free / paid $x>; in-app: <products and prices>
- **Paywall:** <when it shows (launch, after onboarding, on a feature), trial, hard or soft>
- **Rating:** <stars> from <count> ratings (US); last update <date>
- **Screenshots say:** <the captions of the first 3 screenshots>
- **Users love:** <2-3 points, each with a short quote>
- **Users hate:** <3-5 points, each with a short quote and stars>
- **Users switch away because:** <quotes>
- **Not as good at:** <what our app does better, only if true>
```

Also add one section each for **Do it by hand** (what people use instead, and why they stop) and **Do nothing** (what it costs them).

## End of competitors.md

```markdown
## Gaps we can own
1. <gap> — evidence: "<quote>" (<app>, <stars>)

## Our one line
Better than <X> because <Y>.

## The difference a reviewer sees in the first minute
<one or two lines>

## Price position
<below/at/above> because <reason>.

## Never use
- Names and trademarks: <list> (not in name, subtitle, keywords, screenshots)
- Look: <colors, icon shapes, layouts that would make us look like a copy>
```
