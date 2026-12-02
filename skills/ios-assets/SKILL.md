---
name: ios-assets
description: "Step 13 of 17 of the ios- skills. Makes the app icon (1024×1024, light, dark and tinted variants, in the asset catalog) and the App Store screenshots of the iOS app. Screenshots come from the real app in the Simulator (clean 9:41 status bar, sample data with made-up names) at the size Apple requires, with optional captions from the story and ASO words, framed in an HTML template and exported as PNG at the exact pixel size. Checks Apple's rules (shows the app in use, 4+ content, no features that do not exist, no other platforms, rights to all images). Writes appdev/assets/. Use when the user says \"/ios-assets\", \"app icon\", \"App Store screenshots\", \"screenshots for the store\", or after ios-paywall. Requires a done step 12 (or a skipped step 12 for a free app)."
disable-model-invocation: true
---

# ios-assets

Step 13 makes the two images that sell the app before anyone opens it: the icon and the screenshots. Both come from the real app, so they match what a reviewer and a user see (P1, P2).

First read [../ios-status/references/conventions.md](../ios-status/references/conventions.md) and [references/specs.md](references/specs.md).

## CRITICAL

- Run `progress.py start assets`. If `BLOCKED`, stop.
- **Fetch the screenshot specs first**: https://developer.apple.com/help/app-store-connect/reference/screenshot-specifications. Follow the page if it differs from `specs.md`.
- **Real screens only.** Each screenshot shows a real screen of this build. No mock feature, no fake rating badge, no "#1 app" ribbon, no award you did not win, no press logo without permission (P1, P2, T9).
- **Made-up data.** Sample names, photos and numbers are invented or licensed, never real people (P5).
- **4+ for every image**, even if the app is rated higher (P4). No other phone brands or platforms (P6). No Apple device frames that misuse Apple trademarks; Apple's own marketing frames from the Apple Design Resources are allowed under their terms.
- **Icon:** 1024×1024 PNG, no transparency, square (the system rounds it). No small text, no photos of Apple products, nothing that copies another app's icon (D1).

## Workflow

```
- [ ] Step 1: Gate and read
- [ ] Step 2: Explain
- [ ] Step 3: App icon
- [ ] Step 4: Plan the screenshots
- [ ] Step 5: Capture the raw screens
- [ ] Step 6: Frame and caption, export
- [ ] Step 7: Check, write assets.md, mark done
```

### Step 1: Gate and read

Read `story.md` (pillars, voice), `aso-brief.md` (keywords), `brand.md`, `flows.md`, `app.md` (devices), `features.md`.

### Step 2: Explain

> Step 13 of 17: icon and screenshots. We make your app icon and your App Store screenshots from the real app. Most people decide from the first three screenshots, so they show your best moments with a short line each.

### Step 3: App icon

Ask the user if they have an icon or a designer. If not, draw three icon concepts as SVG in `appdev/assets/icon/concepts.html` (simple shape, the brand color, one idea; readable at 60×60), screenshot with headless Chrome, and show them. After the pick:

1. Export `AppIcon-1024.png` (and `-dark`, `-tinted` variants) at exactly 1024×1024: render the SVG with headless Chrome at that size, then remove the alpha channel (see "Remove alpha" in [references/specs.md](references/specs.md)).
2. Put them in `Assets.xcassets/AppIcon.appiconset` (single-size iOS icon with Any, Dark, Tinted entries in `Contents.json`). If the user prefers Apple's Icon Composer (Xcode 26+) for a layered icon, give them the layers as SVG and let them build the `.icon` file.
3. Build and install with `ios-sim`. Ask the user to look at the Home Screen in the Simulator, in light and dark (long-press the Home Screen > Edit > Customize), and confirm.

An AI image tool is fine for icon ideas if the user owns the result and it does not copy another icon.

### Step 4: Plan the screenshots

Plan 5 to 8 screenshots (minimum 1, maximum 10). The first three carry the story: the main benefit, the core action, the result. Each gets: the screen `id`, the state (sample data), and a caption of at most about 6 words in the user's words (from `story.md` and `aso-brief.md`, not keyword stuffing). The paywall is not one of the first screenshots; it may appear later only if it shows what Pro includes. Show the plan and ask: "Is this the right order?"

### Step 5: Capture the raw screens

For each, `python3 <skills>/ios-sim/scripts/sim.py shot --scheme <s> --screen <id> --clean-status-bar --device <required device> --out appdev/assets/raw/<n>-<id>.png`. The required device size comes from the specs (for example iPhone 16 Pro: 1206×2622, an accepted size). Check the PNG pixel size with `sips -g pixelWidth -g pixelHeight`. If the app supports iPad, do the same on the 13-inch iPad simulator.

### Step 6: Frame and caption

Fill [references/frame-template.html](references/frame-template.html) for each screenshot (caption, raw image, brand colors), render with headless Chrome at the exact export size, into `appdev/assets/screenshots/iphone/<n>.png` (and `ipad/`). Remove the alpha channel. Raw screenshots without captions are also fine, if the user prefers.

### Step 7: Check, write, mark done

Check each file: exact size from the specs, PNG or JPEG, no alpha, readable caption on a phone, the 4+ rule, no forbidden content. Show them. Write `appdev/assets/assets.md` (icon paths, each screenshot: file, size, screen, caption, and the spec URL with the date). Run `progress.py done assets`.

> Your icon is in the app, and the screenshots are in `appdev/assets/screenshots/`.
>
> Next we polish the app: accessibility, Dynamic Type, dark mode, small iPhones, iPad, and the small details that make it feel finished.
>
> Next: step 14 of 17: polish, /ios-polish

## Files

| Reads | Writes |
|---|---|
| `story.md`, `aso-brief.md`, `brand.md`, `flows.md`, `app.md`, `features.md` | `AppIcon.appiconset`, `appdev/assets/` |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
