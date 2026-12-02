# iOS patterns for wireframes and screens

From Apple's Human Interface Guidelines (https://developer.apple.com/design/human-interface-guidelines/). Check the page for the current version.

## Sizes (points)
- Reference iPhone: 393×852 (iPhone 16 / 16 Pro class). Small: 375×667 (iPhone SE). Large: 440×956 (Pro Max class).
- Status bar area ~54 pt with Dynamic Island; home indicator area 34 pt. Content stays inside the safe area.
- Minimum tap target: 44×44 pt.
- Standard margins: 16 pt (20 on larger phones).

## Navigation
- **Tab bar** at the bottom for 2 to 5 top-level sections. Icon + short label. Never hide it for navigation tricks.
- **Navigation stack**: large title on the top screen, inline title on pushed screens, back chevron with the previous title.
- **Sheets** for a focused task (new item, paywall, settings on a single-screen app). Show a grabber or a Cancel/Done pair.
- **Toolbar** buttons top right for the main action of a list ("+").
- No hamburger menu, no web-style footer, no custom back buttons that break the swipe-back gesture.

## Controls
- Primary button: full width (minus margins), 50 pt tall, at the bottom of onboarding and paywall screens (thumb zone).
- Lists: inset grouped style for settings; plain for content.
- Toggles for on/off, not checkboxes. Segmented control for 2 to 4 views of the same content.
- Destructive actions in red, with a confirmation (alert or confirmation dialog).
- Pull to refresh only where content comes from a server.

## Text
- Dynamic Type: the system styles (Large Title, Title, Headline, Body, Callout, Subheadline, Footnote, Caption). Layouts must grow with text up to the accessibility sizes.
- Sentence case; buttons are verbs.

## Things App Review notices
- Content under the status bar or home indicator.
- Buttons too small or too close to each other.
- An iPhone layout that breaks when the iPhone app runs on an iPad (compatibility mode is a 4:3-ish window).
- Placeholder text ("Lorem ipsum", "TODO") anywhere.
