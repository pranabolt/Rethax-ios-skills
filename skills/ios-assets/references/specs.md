# Icon and screenshot specs (checked 2026-12-02)

Source: https://developer.apple.com/help/app-store-connect/reference/screenshot-specifications and .../app-preview-specifications. Fetch before use.

## Screenshots
- Format: PNG or JPEG, **no transparency (alpha)**.
- 1 to 10 per device size and language.
- **iPhone, required:** at least one for iPhone with Dynamic Island, medium display. Accepted: **1179×2556** or **1206×2622** portrait (landscape: swapped). The iPhone 16 Pro simulator captures 1206×2622.
- Optional larger iPhone sizes: 1260×2736, 1290×2796, 1320×2868 (Dynamic Island, large). Apple scales the required size to other devices.
- **iPad, required only if the app runs as an iPad app** (not compatibility mode): 13-inch, **2064×2752** or **2048×2732** portrait.
- Upcoming: iPhone Duo (outer 1398×2034, inner 2007×2853) "Starting April 2027, required for apps using the iOS 27.1 SDK or later". Check the page; if the app is built with that SDK after that date, capture these too (the Simulator has "iPhone Duo").

## App previews (optional)
- Up to 3 per size and language, 15 to 30 seconds, max 500 MB, H.264 or ProRes 422 HQ, max 30 fps.
- iPhone resolution 886×1920 (Dynamic Island devices). Only real screen captures of the app (`xcrun simctl io booted recordVideo`).

## App icon
- 1024×1024 PNG, no alpha, no rounded corners (the system masks it).
- Variants (iOS 18+): Any (light), Dark (the same mark, designed for a dark background), Tinted (a grayscale version the system tints). Light is required; dark and tinted are recommended.
- Asset catalog: `AppIcon.appiconset/Contents.json` with one 1024 entry per appearance ("Single Size" in Xcode). Xcode 26+ also accepts a layered `.icon` file from Icon Composer.

## Remove alpha from a PNG (macOS)
JPEG has no alpha, so a round trip through JPEG drops it:
```
sips -s format jpeg -s formatOptions 100 "<in.png>" --out "/tmp/flat.jpg"
sips -s format png "/tmp/flat.jpg" --out "<final.png>"
sips -g hasAlpha -g pixelWidth -g pixelHeight "<final.png>"   # must show hasAlpha: no
```
(Use the session scratchpad instead of /tmp when one exists.)

## Render HTML at an exact size (headless Chrome)
```
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --hide-scrollbars \
  --force-device-scale-factor=1 --window-size=1206,2622 \
  --screenshot=<abs out.png> file://<abs frame.html>
```
