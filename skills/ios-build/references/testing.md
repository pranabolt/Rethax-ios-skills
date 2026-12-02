# Testing the app

Two kinds of automated tests, both run by `sim.py test` on every change:

| Kind | Framework | Target | Tests |
|---|---|---|---|
| Unit | Swift Testing (`import Testing`, `@Test`, `#expect`) | `<App>Tests` | every rule and logic edge case of `functionality.md` |
| UI | XCTest UI (`XCUIApplication`) | `<App>UITests` | every main flow: tap through the real screens |

## DEBUG test hooks in the app

Everything here is inside `#if DEBUG`, so it is not in the App Store build (guideline 2.5.19). Step 15 checks the Release binary for these strings.

```swift
#if DEBUG
enum TestHooks {
    /// `-UITestReset YES`: start from a fresh, in-memory store and default settings.
    static var reset: Bool { UserDefaults.standard.bool(forKey: "UITestReset") }
    /// `-UITestSeed <name>`: load a named sample data set (made-up data).
    static var seed: String? { UserDefaults.standard.string(forKey: "UITestSeed") }
    /// `-DebugScreen <id>`: open one screen directly (sim.py shot).
    static var screen: String? { UserDefaults.standard.string(forKey: "DebugScreen") }
}
#endif

@main
struct MyApp: App {
    let container: ModelContainer = {
        #if DEBUG
        if TestHooks.reset {
            let config = ModelConfiguration(isStoredInMemoryOnly: true)
            return try! ModelContainer(for: Habit.self, configurations: config)
        }
        #endif
        return try! ModelContainer(for: Habit.self)
    }()

    init() {
        #if DEBUG
        if TestHooks.reset, let domain = Bundle.main.bundleIdentifier {
            UserDefaults.standard.removePersistentDomain(forName: domain)
        }
        #endif
    }

    var body: some Scene {
        WindowGroup {
            RootView()
                #if DEBUG
                .task { if let seed = TestHooks.seed { SampleData.load(seed, into: container.mainContext) } }
                #endif
        }
        .modelContainer(container)
    }
}
```

(Replace `try!` with the project's error handling if it has one. `SampleData` is DEBUG-only.)

## Unit tests (Swift Testing)

- Test the plain logic in `Core/`, not views.
- Inject time and calendar (`now: Date`, `calendar: Calendar`), never read the clock inside a rule, so date tests are exact.
- One `@Test` per rule example; use `@Test(arguments:)` for tables of examples.
- For SwiftData, use an in-memory `ModelContainer` per test.

```swift
import Testing
@testable import MyApp

@Suite struct StreakTests {
    let cal = Calendar(identifier: .gregorian)

    @Test(arguments: [
        (["2026-12-01", "2026-12-02", "2026-12-03"], "2026-12-04", 3),
        (["2026-12-01", "2026-12-03"], "2026-12-04", 1),
    ])
    func streak(days: [String], today: String, expected: Int) {
        #expect(Streak.count(checkIns: days.map(day), today: day(today), calendar: cal) == expected)
    }
}
```

## UI tests (XCUITest)

- Launch with `-UITestReset YES` and the seed the test needs; never depend on what an earlier test left behind.
- Find elements by `accessibilityIdentifier` (stable), not by visible text (it changes with copy and language).
- Wait with `waitForExistence(timeout:)`, never `sleep`.
- System alerts (notifications permission): handle with `addUIInterruptionMonitor`, or pre-prompt "Not now" paths.
- Large text check: add `-UIPreferredContentSizeCategoryName UICTContentSizeCategoryAccessibilityXXXL` to `launchArguments` in a second run of the main flows (step 14).

```swift
import XCTest

final class CoreFlowTests: XCTestCase {
    override func setUp() { continueAfterFailure = false }

    @MainActor
    private func launch(seed: String? = nil, extra: [String] = []) -> XCUIApplication {
        let app = XCUIApplication()
        app.launchArguments = ["-UITestReset", "YES"] + (seed.map { ["-UITestSeed", $0] } ?? []) + extra
        app.launch()
        return app
    }

    @MainActor
    func testCheckInIncreasesStreak() {
        let app = launch(seed: "oneHabit")
        app.buttons["habit.check.0"].tap()
        XCTAssertTrue(app.staticTexts["habit.streak.0"].waitForExistence(timeout: 5))
        XCTAssertEqual(app.staticTexts["habit.streak.0"].label, "1-day streak")
    }
}
```

## Running

```
python3 <skills>/ios-sim/scripts/sim.py test --scheme <Scheme>                          # all tests
python3 <skills>/ios-sim/scripts/sim.py test --scheme <Scheme> --only <App>Tests        # unit only
python3 <skills>/ios-sim/scripts/sim.py test --scheme <Scheme> --only <App>UITests/CoreFlowTests
python3 <skills>/ios-sim/scripts/sim.py test --scheme <Scheme> --device "iPhone SE (3rd generation)"
```

It prints `TEST SUCCEEDED (<n> tests)` or `TEST FAILED` with the failing tests and the log path.
