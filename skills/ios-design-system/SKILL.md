---
name: ios-design-system
description: "Step 10 of 17 of the ios- skills. Makes the look of the iOS app as a design system that follows Apple's Human Interface Guidelines. The user picks one of three directions, each drawn on the app's own home and paywall screens. Then it writes brand.md (color roles for light and dark mode, type on Dynamic Type styles, spacing, radius, SF Symbols, haptics, components) and DesignSystem.swift (SwiftUI tokens in an asset-catalog-backed Color set and reusable view styles) in the Xcode project. Checks contrast in light and dark. Writes appdev/brand.md. Use when the user says \"/ios-design-system\", \"design system\", \"colors and fonts for my app\", \"brand\", \"what should it look like\", or after ios-lofi. Requires a done step 9."
disable-model-invocation: true
---

# ios-design-system

Step 10 decides how the app looks and writes it down twice: in `brand.md` for people, and in `DesignSystem.swift` for the code. Each screen of step 11 uses only these tokens, so the app looks like one design and dark mode and large text work everywhere.

First read [../ios-status/references/conventions.md](../ios-status/references/conventions.md) and [references/hig.md](references/hig.md).

## CRITICAL

- Run `progress.py start design-system`. If `BLOCKED`, stop.
- **Native first.** System font (SF Pro) with Dynamic Type text styles, SF Symbols, system materials and standard controls. A brand color and a custom display font for big titles are fine; a custom font for body text must scale with Dynamic Type (`Font.custom(_:size:relativeTo:)`).
- **Every color has a light and a dark value** and passes contrast (4.5:1 for body text, 3:1 for large text and icons) in both. Check with the script in Step 5.
- **Not a copy** of a competitor's look (`competitors.md`, "Never use"; D1). No other brand's logo, icon or font without a license (L16). No Apple emoji as images (D7).
- If the app has no Xcode project yet, write `brand.md` now and keep `DesignSystem.swift` in `appdev/design/` until step 11 creates the project. Say so.

## Workflow

```
- [ ] Step 1: Gate and read
- [ ] Step 2: Explain, and ask about an existing style
- [ ] Step 3: Three directions on the app's own screens
- [ ] Step 4: The user picks; fill the system
- [ ] Step 5: Check contrast
- [ ] Step 6: Write brand.md and DesignSystem.swift
- [ ] Step 7: Confirm, mark done
```

### Step 1: Gate and read

Read `story.md` (voice adjectives), `competitors.md` (look to avoid), `flows.md`, `wireframes/wireframe.html`, `app.md`. If the app has an asset catalog, read its colors and the app icon.

### Step 2: Explain and ask

> Step 10 of 17: design system. We pick the look of your app: colors, type, spacing, icons and components. I write it as a Swift file your screens use, with dark mode and large text built in.

Ask one question: "Do you have a logo, colors or an app you want it to feel like?" (A feeling, not a copy.)

**Existing app:** first offer "Keep my current look" (recommended for a live app). Then skip Step 3: read the colors, fonts, spacing and components from the code and the asset catalog, write them into `brand.md`, and map them to `DesignSystem.swift` tokens **without changing how any screen looks**. Run the contrast check and report failures as suggestions; fix them only after a yes. A new look is a redesign: only on the user's request.

### Step 3: Three directions

Draw three directions in one HTML file `appdev/design/directions.html`, each applied to the same two screens from the wireframe (the home screen and the paywall), in light and dark. Directions differ in color, type weight and shape (for example: calm and rounded; bold and high-contrast; warm and playful). Each gets one line: what it says about the app, and which voice adjective it matches. Take a screenshot with headless Chrome (see ios-lofi) and read it. Show the user and ask which one, or what to mix.

### Step 4: Fill the system

From the picked direction, fill every section of [references/brand-template.md](references/brand-template.md): color roles, type, spacing, radius, symbols, haptics, motion, and the components that `flows.md` needs (primary button, secondary button, card, list row, paywall option, empty state, banner).

### Step 5: Check contrast

Run `python3 <this skill's folder>/scripts/contrast.py appdev/brand.md`. It reads the color table and checks each text-on-background pair in light and dark. Fix each failure and run it again.

### Step 6: Write the files

Show what you will write, and wait for a yes. Then:

1. `appdev/brand.md` (the filled template).
2. In the Xcode project (after a checkpoint, see conventions): colors as Color Sets in `Assets.xcassets/Colors/` with "Any" and "Dark" appearances (each a `Contents.json`), and `DesignSystem.swift` in the app target, in the shape of [references/DesignSystem.swift](references/DesignSystem.swift). Use the asset colors, so dark mode and high-contrast mode work without code.
3. Set the accent color (`AccentColor` in the asset catalog) to the brand color.
4. Build with `ios-sim` (`sim.py build`). Fix errors until `BUILD SUCCEEDED`.

### Step 7: Confirm and mark done

Run `progress.py done design-system`.

> Saved: `appdev/brand.md`, and `DesignSystem.swift` with the colors in your asset catalog.
>
> Next we build the real screens in SwiftUI, one group at a time, with your exact words and this design system. You see each screen in the Simulator.
>
> Next: step 11 of 17: build, /ios-build

## Files

| Reads | Writes |
|---|---|
| `story.md`, `competitors.md`, `flows.md`, `wireframes/wireframe.html`, `app.md` | `appdev/brand.md`, `appdev/design/directions.html`, `DesignSystem.swift`, `Assets.xcassets/Colors/*` |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
