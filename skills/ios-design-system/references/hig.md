# Human Interface Guidelines: what the design system must respect

Source: https://developer.apple.com/design/human-interface-guidelines/ (fetch for the current version).

- **Color:** use semantic roles (background, secondary background, label, secondary label, separator, accent). Provide light, dark, and ideally increased-contrast variants. Never use color alone to show state (add a symbol or text).
- **Typography:** use the text styles (largeTitle, title, title2, title3, headline, body, callout, subheadline, footnote, caption, caption2). They scale with Dynamic Type. Minimum body size 17 pt at the default size; never below 11 pt.
- **SF Symbols:** match the weight of the text next to them; use the outlined variant in tab bars when not selected, filled when selected (the system does this). Don't use symbols to represent Apple products in ways that suggest endorsement.
- **Layout:** respect safe areas; 44×44 pt tap targets; standard margins (`.padding()` default 16 pt).
- **Materials:** use system materials for bars and overlays, so they adapt to dark mode and transparency settings.
- **Motion:** respect Reduce Motion (`@Environment(\.accessibilityReduceMotion)`); keep animations short (0.2 to 0.4 s) and purposeful.
- **Haptics:** use `sensoryFeedback` for success, selection and errors; never for every tap.
- **App icon:** a single 1024×1024 PNG, no transparency, no rounded corners (the system masks it). iOS 18+ also supports dark and tinted variants; provide them for a polished look. No text that is too small to read, no photos of Apple hardware, no other brands.
- **Liquid Glass (iOS 26+):** standard SwiftUI bars, tab views, sheets and toolbars adopt the system's glass look automatically when built with the iOS 26 SDK. Do not fight it with opaque custom bars unless the brand needs it; test both when the minimum iOS is below 26.
