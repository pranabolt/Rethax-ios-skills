# SwiftUI rules for ios-build

## Architecture
- Minimum iOS 18.0: `@Observable` models, `@State` for view-owned models, `@Environment` to pass shared models (`.environment(store)`). No `ObservableObject`. APIs newer than iOS 18 (for example iOS 26 Liquid Glass modifiers) go behind `if #available` with a fallback.
- Navigation: `NavigationStack` with value-based `navigationDestination`; `TabView` for top-level; `.sheet(item:)` for focused tasks.
- Persistence: SwiftData (`@Model`) or files in the app container. No data outside the container (2.5.2).
- Concurrency: `async/await`; UI types on `@MainActor`. New Xcode 26 projects default to main-actor isolation; keep the setting the project has.
- No force unwraps on data from outside (network, files, StoreKit).

## Text and accessibility
- All UI strings from the String Catalog: `Text("today.title")` with keys, or plain English literals that Xcode extracts. Pick one way per project and keep it.
- Use text styles (`DS.Typography`); allow wrapping (`.lineLimit(nil)` where needed); test at `accessibility-extra-large`.
- Every image button has `.accessibilityLabel`. Decorative images: `.accessibilityHidden(true)`.
- Group related elements (`.accessibilityElement(children: .combine)`) in list rows.
- Tap targets ≥ 44×44 pt (`.contentShape(.rect)` + frame).

## Network and data
- `URLSession` with hostnames (IPv6 works) (2.5.5). Handle offline with the error state of `flows.md`.
- Never send personal data to a third party before the consent screen of `compliance.md` (5.1.2(i)).
- Keys: no secret keys in the app. A RevenueCat public SDK key is fine.

## Permissions
- Ask at the moment of use, after the pre-prompt screen. Handle denied: show the fallback and a button to Settings (`UIApplication.openSettingsURLString`).
- Prefer pickers that need no permission: `PhotosPicker`, `ContactAccessPicker` / `CNContactPickerViewController`, document picker.

## Ratings
```swift
@Environment(\.requestReview) private var requestReview
// after a success moment, at most a few times a year (the system limits it too)
requestReview()
```

## Settings links
```swift
Link("Privacy Policy", destination: URL(string: "<compliance.md privacy URL>")!)
Link("Terms of Use", destination: URL(string: "<terms URL>")!)
```

## DEBUG router
```swift
@main
struct MyApp: App {
    var body: some Scene {
        WindowGroup {
            #if DEBUG
            if let id = TestHooks.screen {
                DebugScreenView(id: id)   // switch over the screen ids of flows.md
            } else {
                RootView()
            }
            #else
            RootView()
            #endif
        }
    }
}
```

## Done means
- Builds without errors; no new warnings you can fix.
- Every screen of `flows.md` reachable in the real app (not only by the router).
- No "Lorem ipsum", "TODO", "Coming soon", or test text visible.
