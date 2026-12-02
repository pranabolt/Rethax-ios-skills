---
name: ios-lofi
description: "Step 9 of 17 of the ios- skills. Turns the confirmed flows.md into black-and-white wireframes of every screen of the iOS app, in iPhone frames (393×852 pt) in one HTML file, with the real copy word for word, standard iOS patterns (navigation bar, tab bar, lists, sheets, safe areas) and labeled boxes for images. Arrows or links show where each button goes. The user clicks through it in a browser and confirms the layout before any design. Writes appdev/wireframes/wireframe.html. Use when the user says \"/ios-lofi\", \"wireframes\", \"show me the screens\", \"lo-fi\", or after ios-functionality. Requires a done step 8."
disable-model-invocation: true
---

# ios-lofi

Step 9 draws each screen in black and white, so the user checks the layout and the flow without colors or fonts in the way. It is HTML, so it opens in any browser and the buttons can be clicked.

First read [../ios-status/references/conventions.md](../ios-status/references/conventions.md).

## CRITICAL

- Run `progress.py start lofi`. If `BLOCKED`, stop.
- **Copy word for word from `flows.md`.** Do not improve words here. If a word must change, change `flows.md` first, then the wireframe.
- **iOS patterns, not web patterns.** Navigation bar with a large title, tab bar at the bottom (max 5 tabs), lists in grouped style, sheets that slide up, the primary button in the thumb zone, a back chevron top left. No hamburger menus, no web footers. See [references/ios-patterns.md](references/ios-patterns.md).
- **Grey and black only**, one system font (`-apple-system`). Images are grey boxes with a label of what they show.
- Tap areas at least 44×44 pt.

## Workflow

```
- [ ] Step 1: Gate and read
- [ ] Step 2: Explain
- [ ] Step 3: Draw all screens
- [ ] Step 4: Look at it
- [ ] Step 5: Review with the user
- [ ] Step 6: Mark done
```

### Step 1: Gate and read

Read `flows.md` (map, screens, words) and `app.md`.

### Step 2: Explain

> Step 9 of 17: wireframes. I draw each screen in black and white with your real words, so you check the layout and the flow before colors and fonts. You can click through it in your browser like the app.

### Step 3: Draw the screens

For an existing app, draw only the `change` and `new` screens in full; show each `keep` screen as a labeled grey box in the overview, so the flow still reads end to end.

Write one self-contained HTML file `appdev/wireframes/wireframe.html` (no external files, no frameworks):

- Each screen is a 393×852 frame with rounded corners, a status bar (9:41), the safe area, and the home indicator. The frame's `id` is the screen `id` from `flows.md`.
- An overview row at the top shows all frames side by side at 50% size, grouped (onboarding, core, paywall, settings). Clicking a frame opens it at 100%.
- Buttons are links to the target frame (`href="#paywall"`). Sheets show as a frame with a grabber and a dimmed screen above.
- Under each frame: its `id`, its job, and yellow notes for anything open (`[OPEN] ...`). Open notes must be resolved before the step is done.
- Paywall: show every element of `flows.md` in place, including the renewal line, Restore, Terms and Privacy, and the close button. A reviewer looks for them.
- A second frame for the paywall without trial eligibility, and for each empty state.

### Step 4: Look at it

Take a screenshot with headless Chrome, if it is installed, and read it:
`"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars --window-size=1600,2000 --screenshot=<abs path>/appdev/wireframes/overview.png file://<abs path>/appdev/wireframes/wireframe.html`
(add `#paywall` to the URL for one screen). If Chrome is missing, ask the user to look and describe problems. Check: every screen of the map exists; every link goes to an existing frame; nothing overlaps the status bar or the home indicator; the main action of each screen is in the lower half or clearly the strongest element.

### Step 5: Review with the user

Open the file for the user (unless `"openFiles": false`). Ask one question: "Click through it. What feels wrong or missing?" Make changes in rounds. A changed word goes to `flows.md` first.

### Step 6: Mark done

When the user agrees, run `progress.py done lofi`.

> Saved in `appdev/wireframes/wireframe.html`.
>
> Next we make the look: colors, type, spacing and components, as a design system in Swift that follows Apple's design guidelines, with dark mode and Dynamic Type built in.
>
> Next: step 10 of 17: design system, /ios-design-system

## Files

| Reads | Writes |
|---|---|
| `appdev/flows.md`, `appdev/app.md` | `appdev/wireframes/wireframe.html`, `appdev/flows.md` (only words the user changes) |

---

Made by Rethax ([@rethaxman](https://x.com/rethaxman) on X).
