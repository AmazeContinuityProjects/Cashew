# 🔵 Platform-Only (6)

Inherently scoped to a single platform; implementable there, but cannot be shipped as cross-platform features.

| Version | # | Effort | Item | Platform |
|---|---|---|---|---|
| 6.5.0 | 12 | S | Improve keyboard autofocus when app initially launched Android | Android (IME behavior) |
| 6.5.0 | 18 | S | Add guide for configuring system home screen widgets when opening the app via a widget | Android (home_widget AppWidgets) |
| 6.5.0 | 57 | M | Home Screen Widgets — Budget and accounts widgets | Android (new AppWidget providers) |
| 6.0.0 | 34 | S | New floating navigation bar option Android | Android (bottom nav variant) |
| 6.0.0 | 125 | M | New budget, accounts, income/expense home screen widget Android | Android |
| 6.0.0 | 126 | S | New layout widgets to reflect custom theme color | Android (widget layouts) |

Notes: Windows desktop has no home_widget / notification plugin implementations (`flutter_local_notifications` v17 supports android/ios/macos/linux only); web and desktop are unaffected by these items. The widget update plumbing (`checkWidgetLaunch.dart`) is Android-gated already (`homePage.dart:251-252`).
