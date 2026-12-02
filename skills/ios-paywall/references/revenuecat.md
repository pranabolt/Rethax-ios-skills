# RevenueCat as a revenue tracker only

Docs (read 2026-12-02; fetch again before writing code):
- https://www.revenuecat.com/docs/migrating-to-revenuecat/sdk-or-not/finishing-transactions
- https://www.revenuecat.com/docs/getting-started/installation/ios
- https://www.revenuecat.com/docs/service-credentials/itunesconnect-app-specific-shared-secret/in-app-purchase-key-configuration
- https://www.revenuecat.com/docs/platform-resources/apple-platform-resources/apple-app-privacy

## What "tracking only" means

- The app makes and finishes every purchase with StoreKit 2.
- The SDK is configured with `purchasesAreCompletedBy: .myApp` and `storeKitVersion: .storeKit2`, so it never finishes transactions.
- RevenueCat sees purchases and renewals, and shows revenue, MRR, trials, conversions, churn and refunds in its dashboard.
- No `Purchases.shared.purchase`, no RevenueCat offerings or paywalls, no `RevenueCatUI`.
- With `.myApp`, RevenueCat's offline entitlements do not cover new purchases. That does not matter here, because entitlements come from StoreKit.

## Package

Swift Package Manager: `https://github.com/RevenueCat/purchases-ios-spm.git`, Up to Next Major Version from `5.0.0`, product **RevenueCat** only. Do not add `purchases-ios.git` too. CocoaPods releases end in December 2026; use SPM.

## RevenueTracking.swift

```swift
import RevenueCat
import StoreKit

/// RevenueCat is used ONLY to track revenue. StoreKit 2 code in Store.swift makes and finishes purchases.
enum RevenueTracking {
    // The PUBLIC Apple SDK key from RevenueCat (starts with "appl_"). Safe to ship in the app.
    // Never use a Test Store key in a release build (it crashes release builds).
    private static let publicAPIKey = "appl_REPLACE_ME"

    static func configure() {
        #if DEBUG
        Purchases.logLevel = .debug
        #endif
        Purchases.configure(
            with: Configuration.Builder(withAPIKey: publicAPIKey)
                .with(appUserID: AppUser.id.uuidString)
                .with(purchasesAreCompletedBy: .myApp, storeKitVersion: .storeKit2)
                .build()
        )
    }

    /// Call after each successful StoreKit 2 purchase, so RevenueCat records it right away
    /// instead of at the next app foreground.
    static func record(_ result: Product.PurchaseResult) async {
        _ = try? await Purchases.shared.recordPurchase(result)
    }
}
```

Verified 2026-12-02: this file and `Store.swift` compile without warnings against RevenueCat 5.106.0 (iOS 18 target, Xcode 27.1). If `recordPurchase` does not compile with a later SDK version, check the docs for the current name. If it no longer exists, remove `record` and its call: the SDK still picks up StoreKit 2 transactions by itself (verify in the dashboard with a sandbox purchase).

`syncPurchases()` is only for bringing in purchases made before RevenueCat was added (an app already live with paying users). Call it once after configure in that case, not on every launch.

## Dashboard setup (the user does this)

1. Sign up at app.revenuecat.com, create a **Project**, add an **Apple App Store app** with the bundle ID.
2. **In-App Purchase key** (required for SDK 5+): in App Store Connect > Users and Access > Integrations > In-App Purchase, generate a key and download the `.p8` (only once). In RevenueCat > the app's settings > In-app purchase key configuration, upload it and enter the Issuer ID. Keep the `.p8` out of the repo.
3. **App Store Server Notifications** (recommended, refunds update faster): in RevenueCat's app settings, use "Apply in App Store Connect", or copy the URL into App Store Connect > your app > App Information > App Store Server Notifications (Production and Sandbox, version 2). If the app reports all purchases with the SDK, consider turning off "Track new purchases from server-to-server notifications" (see the docs).
4. **Products**: import them in RevenueCat (Product catalog), so the charts show names. Entitlements and offerings are not needed for tracking.
5. **API key**: Project settings > API keys > the **public** app-specific key (`appl_...`). Give only this one to the app.
6. Shared secret: not needed with StoreKit 2.

## Check that it works

- Sandbox purchase on a device → RevenueCat dashboard with "View sandbox data" on → the customer (UUID) shows the transaction.
- Console in DEBUG shows RevenueCat logs with no errors about the API key or IAP key.

## Privacy (M5)

- Privacy label: Purchases > Purchase History (Analytics, App Functionality); Identifiers > User ID (the random UUID); not linked to identity unless the UUID is tied to an account with an email; not used for tracking.
- Privacy policy: name RevenueCat as a service provider that processes purchase data.
- Check whether the resolved RevenueCat package includes its own `PrivacyInfo.xcprivacy` (Xcode privacy report, step 15).
