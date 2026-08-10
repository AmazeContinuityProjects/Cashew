# Tier 2 — UI Lag Root Causes

5 root causes. The dominant anti-pattern: **drift `watch()` streams constructed inside `build()`** (~25 files, 100+ sites) plus **whole-app `setState` via `updateGlobalState: true`** (40 sites).

---

## 1. Whole-MaterialApp rebuild on every settings change (40 call sites)

- **Mechanism:** `Settings.updateSettings(updateGlobalState: true)` → root `setState` → rebuild of the entire tree including all 17 nav pages.
- **Call-site inventory** (all verified):
  - `lib/pages/debugPage.dart` — **14** (129, 145, 159, 175, 210, 270, 283, 299, 339, 401, 413, 450, 495, 515)
  - `lib/pages/settingsPage.dart` — **11** (458, 475, 477, 501, 674, 1055, 1122, 1191, 1212, 1244, 1759)
  - `lib/widgets/selectColor.dart` — 2 (192, 197)
  - `lib/pages/editWalletsPage.dart` — 2 (619, 641)
  - `lib/pages/homePage/homePage.dart` — 2 (446, 453)
  - One each: `generatePreviewData.dart:20`, `addCategoryPage.dart:326`, `navigationSidebar.dart:189`, `firebaseAuthGlobal.dart:57`, `walletEntry.dart:412`, `editBudgetPage.dart:738`, `objectivePage.dart:88`, `onBoardingPage.dart:133`, `transactionsListPage.dart:420`
- **Fix (agreed: full scoped refactor):** split `Settings` into per-domain `ChangeNotifier`s (theme, currency, budgets, categories, preferences…). Each provider rebuilds only its dependents via `Provider`/`ListenableBuilder`. Keep root `setState` only for truly global events.

## 2. 100+ inline drift `watch()` streams constructed in `build()` (~25 files)

- **Mechanism:** a `database.watchXyz(...)` call inside `build()` creates a new query + subscription on every rebuild — then fires a rebuild when it emits → perpetual re-subscribe/re-query churn.
- **Inventory (verified line numbers):**
  - `walletDetailsPage.dart` — **15**: 668, 790, 822, 852, 864, 923, 971, 1034, 1086, 1975, 2223, 2234, 2245 (period totals in build), 2450, 2462
  - `transactionEntries.dart:704`, `monthSelector.dart:86`, `categoryLimits.dart:57/66/233`, `notificationsSettings.dart:239`, `selectCategory.dart:143`, `checkWidgetLaunch.dart:187`
  - `addTransactionPage.dart:3095/3202/3312/4734`
  - `creditDebtTransactionsPage.dart:92/184/191`, `activityPage.dart:178/183`
  - `pastBudgetsPage.dart:123/148/346/608/971`
  - `objectivesListPage.dart:131/328/1013/1018`
  - `homePageAllSpendingSummary.dart:51/80`, `homePageNetWorth.dart:81`, `homePageHeatmap.dart:366`
  - `upcomingOverdueTransactionsPage.dart:119/138/243`
  - `transactionFilters.dart:792/858/943/1002/1059`, `addWalletPage.dart:788`, `editCategoriesPage.dart:136/142`, `navigationFramework.dart:640`
  - `homePageUpcomingTransactions.dart:32/55` (5 s TimerBuilder, see Tier 1 item 4)
  - `budgetContainer.dart:1132-1162` — one `watchTotalSpentByUser` stream **per shared-spender member**, created in `initState` via `Future.delayed(zero)`.
- **Fix:** cache streams in `State` (`late final`), subscribe once; memoize aggregates in `ValueNotifier`s.

## 3. Heavy SQL on the UI thread

- **Location:** `budget/lib/database/platform/native.dart:19-21` — `MultiExecutor(read: foregroundExecutor, write: backgroundExecutor)`. All drift *reads* execute synchronously on the UI thread.
- **Hot queries:** `watchTotalSpentInEachCategoryInTimeRangeFromCategories` (`tables.dart:6550-6664`), `watchTotalOfBudget` (`tables.dart:6465-6543`), `watchTotalWithCountOfUpcomingOverdue`, `watchTotalNetBeforeStartDate...` (6-way joins, `tables.dart:1379-1452`), full-range fetches in `homePageLineGraph.dart:161-214`.
- **Fix:** `MultiExecutor(read: backgroundExecutor, write: backgroundExecutor)`; outline the hot queries; add indexes (`transaction.dateCreated`, `transaction.walletFk`, category FKs).

## 4. PieChart frame storm on open

- **Location:** `budget/lib/widgets/pieChart.dart:185-194`
- **Mechanism:** a `setState` every 70 ms, `numCategories + 25` times in `initState`. 300 categories → ~23 s of 14 rebuilds/sec of the whole chart (every row re-paints).
- **Fix:** single `AnimationController` driving an eased progress value; each segment animates by catch-up interval (or animate once with `Interval` curves).

## 5. Charts and rows repaint on every parent rebuild

- **Location:** `widgets/pieChart.dart`, `widgets/barGraph.dart`, `widgets/lineGraph.dart`, `widgets/budgetContainer.dart`
- **Mechanism:** no `RepaintBoundary`, no `const` constructors in hot list rows, `shouldRepaint` absent → every parent rebuild repaints charts and rows even when data is unchanged.
- **Fix:** `RepaintBoundary` around charts, `const` where possible, `shouldRepaint: false` when data identical.

---

## Worst interaction cost (traced end-to-end)

Tap a pie slice on All Spending (`walletDetailsPage.dart:1957-2077`):
1. rebuild → **15 inline watchers** re-subscribe and re-run SQL
2. `TransactionEntries` inline stream re-created
3. chart stagger loop (item 4) restarts a 70 ms frame storm
4. every other mounted hidden page (Tier 1 item 3) also receives the root rebuild

Fix order: (1) cache streams in State, (2) background reads, (3) scoped providers, (4) chart animation, (5) repaint boundaries.
