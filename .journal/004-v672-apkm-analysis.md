# 004 — Upstream Cashew v6.7.2 `.apkm` Architecture & Asset Analysis

**Date:** 2026-11-27  
**Author:** `@master-scientist`  
**Board Reference:** `#17` (`@audit-late`)

## Summary of Upstream v6.7.2 Findings

`@audit-late` inspected the Cashew v6.7.2 `.apkm` (`base.apk`, `split_config.arm64_v8a.apk` / `libapp.so`, `en.json`) read-only and extracted concrete architectural evidence:

1. **Android Widgets (10 total):** 4 existing + 6 new (`NetWorthWideWidgetProvider`, `AccountsListWidgetProvider`, `BudgetWidgetProvider`, `BudgetSquareCompactWidgetProvider`, `IncomeExpenseWidgetProvider`, `ShortcutsWidgetProvider`) with XML layouts.
2. **Fonts & Assets:**
   - `material_symbols_icons` (`MaterialSymbolsOutlined.ttf`, `MaterialSymbolsRounded.ttf`, `MaterialSymbolsSharp.ttf`) — aligns with Category Icon Packs.
   - `NotoSans-Regular-Currency-Symbols-Fallback.otf` (`Fallback` family) — solves missing currency glyph issues (6.0.0/6.7.0).
   - `packages/reel_text`, `assets/icons/fun/{party-hat,santa-hat,shining}.png`, `assets/icons/intelligence/{android,apple,gemini}.png`.
3. **Translations (`en.json`):** 1,719 keys (vs 1,182 in local `5.4.3`; 612 new keys).
4. **Dart Module Architecture (353 `package:budget/*.dart` files):**
   - `widgets/selectCategoryIconPack.dart` (`CategoryIconPackSelection` — matches commented stub in local `editCategoriesPage.dart:836`).
   - `pages/calendarPage.dart`, `pages/transferBalancePage.dart`, `pages/correctTotalBalancePage.dart`, `pages/editAddTransactionOrderPage.dart`.
   - `pages/homePage/homePagePinnedTransactions.dart` + `widgets/pinnedTransactions.dart`.
   - `pages/addTagPage.dart`, `pages/editTagsPage.dart`.
   - `widgets/categoryHierarchy.dart`, `widgets/budgetHistoryLineGraph.dart`, `pages/homePage/homePageStackedBarGraph.dart` (`widgets/stackedBarGraph.dart`).
   - `pages/walletsListPage.dart`, `pages/experimentalFeaturesPage.dart`, `pages/onBoardingHelpOverlay.dart`, `widgets/reorderableEnabledDisabledSliverList.dart`.
   - `database/schema_versions.dart` + split `database/base/*` and `database/queries/*`.
   - `package:budget/nextGen/*` for Cashew Intelligence (Apple Intelligence + Gemini).

## Plan Updates

Updated [`plan-docs/feature-audit.md`](../plan-docs/feature-audit.md) with Section 7 (Upstream v6.7.2 Reference) and [`plan-docs/implementation-plan.md`](../plan-docs/implementation-plan.md) with upstream-aligned module/widget/font notes.
