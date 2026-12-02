# Format of appdev/brand.md

The color table format matters: `contrast.py` reads it. Keep the header and hex values as shown.

```markdown
# Design system: <App>

Direction: <name> — <one line: what it says about the app>

## Colors
| Token | Role | Light | Dark |
|---|---|---|---|
| background | screen background | #FFFFFF | #000000 |
| surface | cards, grouped rows | #F2F2F7 | #1C1C1E |
| textPrimary | main text | #111111 | #F5F5F5 |
| textSecondary | secondary text | #5E5E66 | #A1A1AA |
| brand | accent, primary button | #2559E0 | #5B8CFF |
| onBrand | text on brand | #FFFFFF | #0A0A0A |
| success | done states | #1E8E3E | #34C759 |
| danger | destructive | #D70015 | #FF453A |
| separator | lines | #D1D1D6 | #38383A |

## Contrast pairs
| Text | On |
|---|---|
| textPrimary | background |
| textPrimary | surface |
| textSecondary | background |
| textSecondary | surface |
| onBrand | brand |
| brand | background |

## Type
| Token | SwiftUI | Weight | Use |
|---|---|---|---|
| display | .largeTitle | .bold (rounded design?) | screen titles, paywall headline |
| title | .title2 | .semibold | section titles |
| body | .body | .regular | text |
| label | .subheadline | .medium | list secondary |
| caption | .footnote | .regular | legal lines on paywall (must stay readable) |
Custom font: <none | name, license, `relativeTo:` style>

## Spacing (pt)
xs 4 · s 8 · m 16 · l 24 · xl 32

## Radius (pt)
small 8 · medium 12 · large 20 · button: capsule | 14

## Symbols
- Weight: <.regular / .semibold>; rendering: <monochrome / hierarchical>
- Key symbols: <home: "checkmark.circle", history: "calendar", settings: "gearshape">

## Haptics
- Success: `.sensoryFeedback(.success, trigger:)` on check-in
- Selection: on picker changes

## Motion
- Default: `.snappy` / 0.25 s; none when Reduce Motion is on

## Components
### PrimaryButton
Full width, 50 pt, brand fill, onBrand label (.headline), radius button, pressed: 0.9 opacity. Disabled: 0.4 opacity.
### SecondaryButton
...
### Card
...
### PaywallOption
Selected: brand border 2 pt + checkmark; shows displayPrice large, period, equivalent small.
### EmptyState
Symbol 48 pt secondary, title, body, PrimaryButton.
```
