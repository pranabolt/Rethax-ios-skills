# StoreKit 2 in the app's own code

Apple docs: https://developer.apple.com/documentation/storekit/in-app-purchase

## Store.swift (iOS 18+, @Observable)

```swift
import StoreKit
import Observation

enum PurchaseOutcome { case purchased, pending, cancelled }

enum StoreError: LocalizedError {
    case failedVerification
    var errorDescription: String? { String(localized: "The purchase couldn't be verified. You weren't charged.") }
}

@MainActor
@Observable
final class Store {
    // From appdev/brief.md. Keep in sync with App Store Connect.
    static let productIDs = ["com.example.app.pro.yearly", "com.example.app.pro.monthly"]

    private(set) var products: [Product] = []
    private(set) var purchasedProductIDs: Set<String> = []
    private(set) var loadError: Error?
    var isPro: Bool { !purchasedProductIDs.isEmpty }

    private var updatesTask: Task<Void, Never>?

    /// Call once at launch, after RevenueTracking.configure().
    func start() {
        guard updatesTask == nil else { return }
        // Transactions that happen outside the purchase call: renewals, Ask to Buy approvals,
        // refunds, purchases on other devices, offer codes, interrupted purchases.
        updatesTask = Task { [weak self] in
            for await result in Transaction.updates {
                await self?.handle(result)
            }
        }
        Task {
            await loadProducts()
            await refreshEntitlements()
        }
    }

    func loadProducts() async {
        do {
            products = try await Product.products(for: Self.productIDs)
                .sorted { $0.price > $1.price }
            loadError = nil
        } catch {
            loadError = error
        }
    }

    func purchase(_ product: Product) async throws -> PurchaseOutcome {
        let result = try await product.purchase(options: [.appAccountToken(AppUser.id)])
        switch result {
        case .success(let verification):
            let transaction = try checkVerified(verification)
            await refreshEntitlements()          // unlock first
            await transaction.finish()           // then finish (the app completes purchases)
            await RevenueTracking.record(result) // tell RevenueCat right away
            return .purchased
        case .pending:
            return .pending                      // Ask to Buy / SCA: arrives later in Transaction.updates
        case .userCancelled:
            return .cancelled
        @unknown default:
            return .cancelled
        }
    }

    /// Restore button. May ask the user to sign in, so only call it from a tap.
    func restore() async throws {
        try await AppStore.sync()
        await refreshEntitlements()
    }

    func refreshEntitlements() async {
        var ids = Set<String>()
        for await result in Transaction.currentEntitlements {
            if case .verified(let t) = result, t.revocationDate == nil {
                ids.insert(t.productID)
            }
        }
        purchasedProductIDs = ids
    }

    func isEligibleForIntroOffer(_ product: Product) async -> Bool {
        await product.subscription?.isEligibleForIntroOffer ?? false
    }

    private func handle(_ result: VerificationResult<Transaction>) async {
        guard case .verified(let transaction) = result else { return }
        await refreshEntitlements()
        await transaction.finish()
    }

    private func checkVerified<T>(_ result: VerificationResult<T>) throws -> T {
        switch result {
        case .verified(let value): return value
        case .unverified: throw StoreError.failedVerification
        }
    }
}
```

Consumables: `currentEntitlements` does not include them. Credit the user in `purchase` and `handle` (by transaction ID, once), store the balance, and finish. Credits never expire (B3).

## AppUser.swift

```swift
import Foundation

/// A random, stable ID for this install. Used as appAccountToken and as the RevenueCat app user ID.
/// No personal data. If the app has accounts, store this ID with the account instead.
enum AppUser {
    static var id: UUID {
        let key = "appUserID"
        if let s = UserDefaults.standard.string(forKey: key), let u = UUID(uuidString: s) { return u }
        let u = UUID()
        UserDefaults.standard.set(u.uuidString, forKey: key)
        return u
    }
}
```

## Wiring

```swift
@main
struct MyApp: App {
    @State private var store = Store()
    init() { RevenueTracking.configure() }
    var body: some Scene {
        WindowGroup {
            RootView()
                .environment(store)
                .task { store.start() }
        }
    }
}
```

Paywall prices: `product.displayPrice`, period: `product.subscription?.subscriptionPeriod` (format "per year"/"per month"), intro offer: `product.subscription?.introductoryOffer` (`paymentMode == .freeTrial`, `period`). A monthly equivalent of a yearly price: `(product.price / 12).formatted(product.priceFormatStyle)`, shown smaller.

Settings: `.manageSubscriptionsSheet(isPresented: $showManage)`; refund help: `.refundRequestSheet(for: transactionID, isPresented:)` (optional); offer codes: `.offerCodeRedemption(isPresented:)` (optional).

## App Store Connect (the user does this)

1. **Business > Agreements**: the Paid Apps agreement is Active, with bank and tax info. Without it, `Product.products` returns nothing.
2. **Apps > + > New App**: platform iOS, name, primary language, bundle ID, SKU.
3. **Your app > Monetization > Subscriptions**: create a subscription group (for example "Pro"). Add each subscription: Reference Name, **Product ID exactly as in Store.swift**, duration, price (all countries), group localization, product localization (display name, description), **Review Information: a screenshot of the paywall** and review notes. Introductory offer: Subscription Prices > + > Create Introductory Offer.
4. **Monetization > In-App Purchases** for non-consumables and consumables, the same fields.
5. The first time, the products are submitted **with the app version** (version page > In-App Purchases and Subscriptions > select them). Status must be "Ready to Submit".

## Test plan (StoreKit configuration file in the Simulator)

| # | Case | How | Expect |
|---|---|---|---|
| 1 | Products load | launch paywall | real names and prices from the file |
| 2 | Purchase with trial | buy yearly | unlocked, trial line was shown, `finish` called |
| 3 | Cancel | cancel the sheet | nothing changes, no error text |
| 4 | Pending (Ask to Buy) | Editor > Enable Ask to Buy, buy, then approve in Debug > StoreKit > Manage Transactions | "Waiting for approval", then unlocked via `Transaction.updates` |
| 5 | Restore | delete the app, reinstall, tap Restore | unlocked |
| 6 | Refund | Manage Transactions > Refund | locked again (revocationDate) |
| 7 | Expiry | Editor > Subscription Renewal Rate fast; disable auto-renew | locked after expiry |
| 8 | Trial used | buy, expire, open paywall | no trial line, button "Subscribe" |
| 9 | Other storefront | Editor > Default Storefront: France | price in euros, layout ok |
| 10 | Failed purchase | Editor > Fail Transactions: purchase error | the error text of flows.md, nothing unlocked |
| 11 | Offline | Network Link Conditioner / airplane mode | paywall shows the error state, app does not crash |
