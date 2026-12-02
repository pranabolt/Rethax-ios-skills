# Polish checklist

## 1. Design system
- Only tokens: no stray hex colors, font sizes, or paddings in views (grep the code for `Color(red:`, `.font(.system(size:`, `#colorLiteral`, numeric `.padding(` values not from `DS.Spacing`).
- Same button style for the same role everywhere; one primary action per screen.
- Icons: SF Symbols, same weight and rendering; no mixed icon sets.
- Alignment and spacing consistent between similar screens.

## 2. States
- Every list has an empty state; every network call has loading and error states; offline does not crash or spin forever.
- No placeholder text ("Lorem", "TODO", "Test", "Untitled" where not intended).
- Destructive actions confirm; undo where natural.
- Success feedback (haptic `.success`, a checkmark) on the core action.

## 3. Dynamic Type
- At `accessibility-extra-large`: no clipped or truncated important text, no overlapping, buttons still reachable (scroll if needed), horizontal stacks switch to vertical (`ViewThatFits` or `dynamicTypeSize` checks).
- No fixed heights on text containers.

## 4. VoiceOver and contrast
- Every image-only button has an `accessibilityLabel`; decorative images hidden.
- Rows read as one element with a sensible label; the order makes sense.
- Custom controls have traits (`.isButton`, `.isSelected`).
- Contrast passes in light and dark (brand.md was checked; check text on images and on gradients here).
- Color is never the only signal.

## 5. Motion and touch
- Reduce Motion respected for custom animations.
- Tap targets ≥ 44×44 pt; controls not too close.
- Swipe back works on every pushed screen (no custom back button that breaks it).

## 6. Small iPhone (SE, 375×667)
- Onboarding and paywall buttons visible without scrolling, or the screen scrolls.
- Paywall legal lines readable, not cut.
- Keyboard does not cover the field being edited.

## 7. iPad
- iPhone-only app: in compatibility mode on iPad, nothing is cut, the paywall works, sheets work, no crash on rotation if rotation is allowed. App Review tests this (2.4.1).
- iPad app: layout uses the space (no stretched phone layout), all orientations if declared, multitasking sizes (Split View) do not break, pointer and keyboard work.

## 8. Keyboard and rotation
- Return key moves to the next field or submits; `.submitLabel` set.
- Supported orientations match the Info settings; the app looks right in each.

## 9. Performance and robustness
- Launch to first screen under ~1 second in the Simulator on a recent iPhone; no heavy work in `init` of the App or root view.
- No main-thread file or network work; images downsampled.
- No force unwraps on external data; `fatalError` only for programmer errors.
- Memory: no growing leaks when opening and closing the main sheets (Instruments if needed).
- Tests pass if there are tests.
