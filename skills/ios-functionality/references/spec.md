# Format of appdev/functionality.md

The gate checks that the four `##` sections named below exist: Data model, Rules, Acceptance criteria, Test plan.

````markdown
# Functionality: <App>

## Architecture
- UI: SwiftUI, iOS 18+. State: `@Observable` models injected with `.environment`.
- Logic: plain Swift types in `Core/` (no SwiftUI imports), unit tested.
- Persistence: SwiftData (`ModelContainer` in the App), schema version 1.
- <Project rules from AGENTS.md that apply>

## Data model
| Model | Field | Type | Notes |
|---|---|---|---|
| Habit | id | UUID | |
| Habit | name | String | 1–40 characters, trimmed |
| Habit | createdAt | Date | |
| Habit | checkIns | [CheckIn] | cascade delete |
| CheckIn | day | Date | start of day in the user's calendar and time zone at check-in |

Stored in: SwiftData (local only). Settings: `@AppStorage` (`reminderTime`, `hasOnboarded`).
Deleted by "Delete all data": all models + settings. Not sent anywhere.
Migration: none yet (v1).

## Rules

### F1 Daily check-in (feature #1) — keep | change | new
- **Trigger:** tap the circle on a habit row (Today screen).
- **R1.1** One check-in per habit per day. Tapping again undoes today's check-in.
  - Example: tap at 09:00 → done; tap at 09:05 → not done.
- **R1.2** "Day" is the calendar day in the user's current time zone.
  - Example: done 23:59, then 00:01 → two different days.
- **R1.3** Streak = number of consecutive days up to today (or yesterday, if today is not done yet) with a check-in.
  - Example: done Mon, Tue, Wed; today Thu not done → streak 3. Thu done → 4. Skipped Wed → streak counts from Thu only.
- **Free/paid:** free: up to 3 habits; adding the 4th opens the paywall. Pro: unlimited.
- **Errors:** saving fails → keep the UI state, show "Couldn't save. Try again." and retry once.

## Edge cases
| # | Feature | Case | Behavior |
|---|---|---|---|
| E1 | F1 | Time zone changes while traveling | days follow the current time zone; past check-ins keep their stored day |
| E2 | F1 | Pro expires with 7 habits | all 7 stay visible and can be checked in; adding an 8th opens the paywall (never delete user data) |

## Side effects
| Effect | Trigger | Detail | Off switch |
|---|---|---|---|
| Local notification | daily at reminderTime | "Time for {habit}." one per day, rescheduled on change | Settings > Reminders |
| Widget refresh | after each check-in | `WidgetCenter.shared.reloadAllTimelines()` | n/a |

## Acceptance criteria
- **F1-A1** Given a habit not done today, when I tap its circle, then it shows done, the streak increases by 1, and a success haptic plays.
- **F1-A2** Given 3 habits as a free user, when I tap "+", then the paywall opens.

## Test plan
### Unit tests (Swift Testing, `<App>Tests`)
| Test | Covers |
|---|---|
| `streakCountsConsecutiveDays` | R1.3 |
| `checkInTwiceSameDayUndoes` | R1.1 |
| `dayBoundaryUsesCurrentTimeZone` | R1.2, E1 |
| `freeLimitIsThreeHabits` | Free/paid |

### UI tests (XCUITest, `<App>UITests`)
| Test | Flow | Identifiers |
|---|---|---|
| `testOnboardingReachesFirstWin` | onboarding-1 → … → today with one habit done | `onboarding.continue`, `habit.row.0`, `habit.check.0` |
| `testFreeLimitOpensPaywall` | add 3 habits → "+" → paywall visible | `today.add`, `paywall.title`, `paywall.close` |
| `testSettingsLinksExist` | settings → privacy, terms, restore visible | `settings.privacy`, `settings.terms`, `settings.restore` |

### Manual checks
- A real reminder notification arrives at the set time (device).
````

## Edge cases checklist

Go through each for each feature; keep what applies.

- **First launch:** empty data, no permissions yet, no network.
- **Offline / slow network:** what works, what waits, what shows an error (never spin forever).
- **Permission denied or limited** (photos limited library, notifications off, location "while using").
- **Empty, one, many:** 0 items, 1 item, 10,000 items (performance, scrolling).
- **Text:** very long names, emoji, right-to-left languages, leading/trailing spaces, duplicates.
- **Dates:** midnight, time zone change, daylight saving switch, 29 February, the user's calendar and first weekday, 12/24-hour.
- **Interruption:** app killed mid-save, a phone call, backgrounded during a purchase.
- **Upgrade:** data from the previous version (migration), a returning user after months.
- **Money:** free limit reached, Pro expires, refund (revocation), restore on a new device; never delete user data on downgrade.
- **Accessibility:** VoiceOver can complete every flow; large text does not hide actions.
- **Device:** small iPhone, iPad (compatibility mode), low storage, Low Power Mode.

## Test patterns

Unit test (Swift Testing):
```swift
import Testing
@testable import MyApp

struct StreakTests {
    @Test func streakCountsConsecutiveDays() {
        let cal = Calendar(identifier: .gregorian)
        let days = [date("2026-12-01"), date("2026-12-02"), date("2026-12-03")]
        #expect(Streak.count(checkIns: days, today: date("2026-12-04"), calendar: cal) == 3)
    }
}
```

UI test (XCUITest), using the DEBUG launch arguments of ios-build:
```swift
import XCTest

final class FlowTests: XCTestCase {
    override func setUp() { continueAfterFailure = false }

    @MainActor
    func testFreeLimitOpensPaywall() {
        let app = XCUIApplication()
        app.launchArguments += ["-UITestReset", "YES", "-UITestSeed", "threeHabits"]
        app.launch()
        app.buttons["today.add"].tap()
        XCTAssertTrue(app.staticTexts["paywall.title"].waitForExistence(timeout: 5))
    }
}
```
