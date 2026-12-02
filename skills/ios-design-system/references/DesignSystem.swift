// DesignSystem.swift
// Generated from appdev/brand.md by /ios-design-system. Change brand.md first, then this file.
// Colors live in Assets.xcassets/Colors with Any + Dark appearances.

import SwiftUI

enum DS {
    enum Colors {
        static let background = Color("background")
        static let surface = Color("surface")
        static let textPrimary = Color("textPrimary")
        static let textSecondary = Color("textSecondary")
        static let brand = Color("brand")
        static let onBrand = Color("onBrand")
        static let success = Color("success")
        static let danger = Color("danger")
        static let separator = Color("separator")
    }

    enum Spacing {
        static let xs: CGFloat = 4
        static let s: CGFloat = 8
        static let m: CGFloat = 16
        static let l: CGFloat = 24
        static let xl: CGFloat = 32
    }

    enum Radius {
        static let small: CGFloat = 8
        static let medium: CGFloat = 12
        static let large: CGFloat = 20
    }

    enum Typography {
        // Text styles scale with Dynamic Type. A custom font must use relativeTo:.
        static let display = Font.largeTitle.weight(.bold)
        static let title = Font.title2.weight(.semibold)
        static let body = Font.body
        static let label = Font.subheadline.weight(.medium)
        static let caption = Font.footnote
    }
}

// MARK: - Components

struct PrimaryButtonStyle: ButtonStyle {
    @Environment(\.isEnabled) private var isEnabled

    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .font(.headline)
            .foregroundStyle(DS.Colors.onBrand)
            .frame(maxWidth: .infinity, minHeight: 50)
            .padding(.horizontal, DS.Spacing.m)
            .background(DS.Colors.brand, in: .rect(cornerRadius: DS.Radius.medium))
            .opacity(isEnabled ? (configuration.isPressed ? 0.85 : 1) : 0.4)
            .contentShape(.rect)
    }
}

struct SecondaryButtonStyle: ButtonStyle {
    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .font(.headline)
            .foregroundStyle(DS.Colors.brand)
            .frame(maxWidth: .infinity, minHeight: 50)
            .background(DS.Colors.surface, in: .rect(cornerRadius: DS.Radius.medium))
            .opacity(configuration.isPressed ? 0.7 : 1)
            .contentShape(.rect)
    }
}

extension ButtonStyle where Self == PrimaryButtonStyle {
    static var primary: PrimaryButtonStyle { .init() }
}

extension ButtonStyle where Self == SecondaryButtonStyle {
    static var secondary: SecondaryButtonStyle { .init() }
}

struct CardModifier: ViewModifier {
    func body(content: Content) -> some View {
        content
            .padding(DS.Spacing.m)
            .background(DS.Colors.surface, in: .rect(cornerRadius: DS.Radius.large))
    }
}

extension View {
    func card() -> some View { modifier(CardModifier()) }
}

struct EmptyStateView: View {
    let symbol: String
    let title: LocalizedStringKey
    let message: LocalizedStringKey
    let actionTitle: LocalizedStringKey
    let action: () -> Void

    var body: some View {
        VStack(spacing: DS.Spacing.m) {
            Image(systemName: symbol)
                .font(.system(size: 48))
                .foregroundStyle(DS.Colors.textSecondary)
                .accessibilityHidden(true)
            Text(title).font(DS.Typography.title).multilineTextAlignment(.center)
            Text(message).font(DS.Typography.body).foregroundStyle(DS.Colors.textSecondary)
                .multilineTextAlignment(.center)
            Button(actionTitle, action: action).buttonStyle(.primary)
        }
        .padding(DS.Spacing.l)
    }
}
