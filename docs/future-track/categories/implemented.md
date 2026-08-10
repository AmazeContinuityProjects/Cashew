# ✅ Already Implemented (16)

These features exist in the current codebase (5.4.3+416) and need **no work** — verify only if behavior drift is suspected. Details in the per-version files.

## 6.0.0 (14)

| # | Item | Evidence |
|---|---|---|
| 12 | Haptic feedback interaction settings | 4 keys: `numberPadHapticFeedback`, `savingHapticFeedback`, `closeNavigationHapticFeedback`, `tabNavigationHapticFeedback` (`lib/struct/defaultPreferences.dart:227-230`) |
| 13 | Edit navigation bar tab setting | Long-press bottom-nav slots, `customNavBarShortcut0/1/2` (`lib/widgets/bottomNavBar.dart:343-544`) |
| 57 | Debug logging shortcut in About app page | About → debug page (`lib/pages/aboutPage.dart:6`) |
| 62 | Evaluate a partial calculation when entering amounts | `math_expressions` used in `lib/widgets/selectAmount.dart:21` |
| 64 | Improved archiving/hiding of budgets, goals, long-term loans | `Budgets.archived` / `Objectives.archived` (schema v46) |
| 66 | Improved UI when item archived and editing full list | Eye/visibility toggle (`editBudgetPage.dart:224-238`) |
| 69 | Improved Pages Frame | `lib/widgets/framework/pageFramework.dart` |
| 71 | Add Page Info section and page framework support | PageInfo in `pageFramework.dart:133-797` |
| 79 | Net total style setting: colorful/simple | `netTotalsColorful` (`defaultPreferences.dart:131`) |
| 83 | Budget spending limit total type | `Budgets.isAbsoluteSpendingLimit` (`tables.dart:457`) |
| 96 | Range filters can be set to dates | `SearchFilters.dateTimeRange` (`transactionFilters.dart:26`) |
| 127 | Custom theme color for home screen widgets Android | `widgetColorPrimary` pushed via `checkWidgetLaunch.dart:127-145` |
| 133 | Improved automatically pay upcoming, repetitive, subscription transactions queries | `markAsPaid` + settings gates (`upcomingTransactionsFunctions.dart:326,644-698`) |
| 134 | App Link flow improvements | `lib/widgets/util/appLinks.dart` (inbound links) |

## 6.5.0 (2)

| # | Item | Evidence |
|---|---|---|
| 16 | Home screen widgets always update when data changes | `RenderHomePageWidgets` StreamBuilder (`checkWidgetLaunch.dart:163-229`) |
| 38 | Sync automatically after every change for web | `syncEveryChange` default `kIsWeb` (`defaultPreferences.dart:21`, `syncClient.dart:83-84`) |

**Partial notes:** 6.5.0 #17 (widget updates on general settings change) covers accent/theme/opacity only; 6.0.0 #7 (number formats) and #79/#80 partially overlap.
