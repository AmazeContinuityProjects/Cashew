# Cashew Phased Implementation Plan

**Baseline:** `budget/` v5.4.3+416 (`budget/pubspec.yaml`)  
**Goal:** Stabilize correctness & desktop/Windows boot, fix baseline regressions, and systematically deliver missing v5.3.5–v6.7.0 features.

---

## Phase 0 — Unblock Build & Fix Critical Correctness / Desktop Boot (Tier 0)

> [!CAUTION]
> Nothing else should land until `budget/lib/main.dart` compiles cleanly and Tier 0 money/date/crash bugs are resolved.

1. **Fix `f74c0cad` Regression in `budget/lib/main.dart`:**
   - Repair `SystemAnimationsWrapper` (`main.dart:178-235`): fix `child!` -> `widget.child`, fix `App.build` structural issues, and ensure OS `MediaQuery.disableAnimationsOf(context)` does not overwrite `appStateSettings["animationSpeed"]` (6.6.0 behavior).
2. **Tier 0 Correctness Fixes (`docs/eval/01-tier0-correctness.md`):**
   - **Recurring date drift (`upcomingTransactionsFunctions.dart:39-47`):** Introduce `addMonthsClamped(base, months)` for both recurrence calculation and `countTransactionOccurrences` (also resolves 6.7.0 end-of-month overflow).
   - **Duplicate on failed save / stale PK (`addTransactionPage.dart:1628-1640`):** Only duplicate when `addTransaction()` returns `true` and re-read fresh PK (also prepares for 6.7.0 direct edit duplicate flow).
   - **Transfer amount double currency conversion (`addWalletPage.dart:1136-1157`):** Move currency conversion after `walletTo != null` check.
   - **`billSplitter.dart` unstable UUID keys:** Persist stable per-row keys at row creation.
   - **Exchange rates stale / never rebroadcast (`currencyFunctions.dart:14-39`):** Always rebroadcast on refresh and surface fetch status.
3. **Tier 3 Remaining Desktop & Windows Boot Fixes (`docs/eval/04-tier3-desktop.md`, `plan-docs/windows-runner-plan.md`):**
   - *(Note: `Firebase.initializeApp`, `initializeNotifications()`, and `FlutterTimezone.getLocalTimezone()` with `resolveIanaTimeZone` / `_windowsTimeZoneMap` are already guarded in `budget/lib/main.dart:47-84,242+`.)*
   - Fix biometrics lockout (`initializeBiometrics.dart:28-56`) on desktop when `authAvailable` is false.
   - Gate mobile-only startup plugins (`navigationFramework.dart:430-433`, `premiumPage.dart:623-627`).
4. **Verify (Phase 0 Status):**
   - `flutter analyze --no-pub`: **0 errors** (652 pre-existing info/warning issues).
   - `flutter test`: **12/12 passed** (`budget/test/recurring_transactions_test.dart`).
   - `flutter build windows`: **Blocked on host** — requires Windows **Developer Mode** enabled for plugin symlinks (`Building with plugins requires symlink support`).

---

## Phase 1 — Quick Wins & High-Value Polish (No Schema Migration)

> [!NOTE]
> **Phase 1 Complete & Verified (`#54`, `#55`, `#62`, `#63`, `#70`, `#71`, `#81`, `#82`, `#83`):**
> - **Batch 1:** Issues `#41`, `#42`, `#43`, `#44`, `#45`, `#46`, `#47`, `#49` verified with 17/17 tests passing (`phase1_quick_wins_test.dart`).
> - **Batch 2:** Issues `#50`, `#51`, `#52`, `#53`, `#54`, `#55`, `#56`, `#57`, `#58` verified with 40/40 tests passing (`phase1_batch2_test.dart`).
> - **Batch 3:** Issues `#59`, `#60`, `#61`, `#62`, `#30`, `#31`, `#32`, `#33` verified with 51/51 tests passing (`phase1_batch3_test.dart`).
> - **Batch 4:** Issues `#63`, `#64`, `#65`, `#66`, `#67`, `#35`, `#36`, `#37` verified with 49/49 tests passing (`phase1_batch4_test.dart`).
> All Phase 1 commits pushed to `origin/main` (`99d3f60a`, `9cb526d3`), verified with 0 analyzer errors.

1. **6.6.0 / 6.5.0 Quick Fixes:**
   - [x] Changelog major/minor-only filtering (`showChangelog.dart:2452-2593`) — **Issue #41**
   - [x] Navigation: initial landscape tab = first enabled tab (`navigationFramework.dart`, `navBarIconsData.dart`) — **Issue #42**
   - [x] Back button -> first enabled tab (`navigationFramework.dart:241-250`) — **Issue #43**
   - [x] Sidebar same-page scroll-to-top (`navigationSidebar.dart:588-592`) — **Issue #44**
   - [x] Disable keyboard shortcuts when `EditableText` has focus (`keyboardIntents.dart:6-48`) — **Issue #45**
   - [x] Wire `discardChangesPopup` into `addAssociatedTitlePage.dart` / `editAssociatedTitlesPage.dart` — **Issue #46**
   - [x] Note tooltip padding & timeout removal (`transactionEntryNote.dart:52-54`) — **Issue #47**
   - [x] Long-term loan 100% check mark (`ObjectivePercentTag` `showObjectivePercentageCheck`) — **Issue #49**
   - [x] Subcategory selection in `TransferBalancePopup` / `CorrectBalancePopup` (`addWalletPage.dart`) + resulting account amount display — **Issue #50**
   - [x] `Button` bottom corner radius & tertiary color options (`button.dart:131-134`) — **Issue #51**
   - [x] All Spending filter auto-apply (`walletDetailsPage.dart:155-165`) — **Issue #62**
2. **6.0.0 Quick Settings & Search:**
   - [x] Date format setting (`dateFormat`) & date selector type (`dateSelectorType`) — **Issue #52**
   - [x] Automatic decimal placement (`autoDecimal`) — **Issue #53**
   - [x] Font scale setting (`fontScale`) & custom font selection (`customFont`) — **Issue #54**
   - [x] Left-handed access setting (`leftHanded`) — **Issue #55**
   - [x] Animated budget container setting (`animatedBudget`) — **Issue #56**
   - [x] Display transaction time in entry setting (`showTransactionTime`) — **Issue #57**
   - [x] Use subcategory icon instead of primary setting (`subcategoryIcon`) — **Issue #58**
   - [x] Search `and`/`&&`/`or`/`||` operators (`transactionFilters.dart`) — **Issue #59**
   - [x] Sort transactions in Search & monthly list (`transactionsSearchPage.dart`, `transactionsListPage.dart`) — **Issue #60**
   - [x] Heatmap long-press -> All Spending (`homePageHeatmap.dart`) — **Issue #61**
   - [x] Edit navigation bar tab setting & reordering (`customNavBarShortcut0/1/2`) — **Issue #63**
   - [x] Prompt for upcoming transaction amount when paid (`promptUpcomingAmount`) — **Issue #64**
   - [x] Net total style setting (colorful/simple: `netTotalsColorful`) — **Issue #65**
   - [x] Custom currency number format (symbol vs code display) — **Issue #66**
   - [x] Reworked number format settings (custom thousand & decimal separators) — **Issue #67**
3. **Desktop Ergonomics (`plan-docs/windows-runner-plan.md`):**
   - [x] Native save dialog via `file_selector` in `saveFile.dart` — **Issue #30**
   - [x] Hide or disable unsupported notification settings on desktop — **Issue #31**
   - [x] Update Windows runner title to `Cashew` (`main.cpp`, `Runner.rc`) — **Issue #32**
   - [x] Enforce minimum window size (400x500) via `WM_GETMINMAXINFO` — **Issue #33**
   - [x] Handle `WM_SETTINGCHANGE` (`ImmersiveColorSet`) for dynamic dark titlebar — **Issue #35**
   - [x] Wire `CallbackShortcuts` for navigation, numpad input, and delete — **Issue #36**
   - [x] Add right-click (`onSecondaryTapUp`) context menu support alongside long-press — **Issue #37**

---

## Phase 2 — Medium Features & Schema Migrations (v47+)

> [!NOTE]
> **Batches 1, 2, 3, 4 & 5 Complete & Verified (`#89`, `#90`, `#95`, `#96`, `#100`, `#101`, `#105`, `#106`, `#110`, `#111`):**
> - **Batch 1 (Schema Migrations v47):** Issues `#68`, `#69`, `#70`, `#71` implemented, Drift regenerated (`tables.g.dart`), schema dump `drift_schema_v47.json` created, verified with 0 analyzer errors and 60/60 tests passing (`phase2_batch1_test.dart`).
> - **Batch 2 (Core Feature Blocks):** Issues `#72`, `#73`, `#74`, `#75`, `#76`, `#77` implemented, verified with 0 analyzer errors and 72/72 tests passing (`phase2_batch2_test.dart`).
> - **Batch 3 (Transaction Flows & Links):** Issues `#78`, `#79`, `#80`, `#81`, `#82` implemented, verified with 0 analyzer errors and 83/83 tests passing (`phase2_batch3_test.dart`).
> - **Batch 4 (Reporting & Visuals):** Issues `#83`, `#84`, `#85`, `#86`, `#87` implemented, verified with 0 analyzer errors and 94/94 tests passing (`phase2_batch4_test.dart`).
> - **Batch 5 (Windows Interop & List Refinements):** Issues `#34`, `#88`, `#89`, `#91`, `#92` implemented, verified with 0 analyzer errors and 104/104 tests passing (`phase2_batch5_test.dart`).

1. **Database Schema Additions (`budget/lib/database/tables.dart`):**
   - [x] Extend `BudgetReoccurence` enum with `biweekly` and `quarterly` (6.0.0) + migration + UI — **Issue #68**
   - [x] Add `pinned` column to `Transactions` (6.5.0 Pin Transactions) — **Issue #70**
   - [x] Add `archived` column to `Wallets` (6.0.0 Archive Accounts) — **Issue #69**
   - [x] Add `archived` column to `Categories` (5.3.5 unarchive-unpins) — **Issue #71**
   - [x] Run `dart run build_runner build` to regenerate Drift code (v47).
2. **Core Feature Blocks:**
   - [x] **Balance Transfer Page & Correct Total Balance Page** (`pages/transferBalancePage.dart`, `pages/correctTotalBalancePage.dart`) — **Issue #72**
   - [x] **Group Transfer Transactions** (`transactionEntry.dart`, `transactionsListPage.dart`) — **Issue #73**
   - [x] **Custom Transaction Layout** (graduate `nonCompactTransactions` to user settings) — **Issue #74**
   - [x] **Customize More Page** (`reorderableEnabledDisabledSliverList.dart`) & disable "About" shortcut toggle — **Issue #75**
   - [x] **Category Icon Packs & Background Shapes** (`selectCategoryIconPack.dart`, `categoryIcon.dart`) — **Issue #76**
   - [x] **Bulk Edit** date (skip time), note, and exclude across selected transactions (`selectedTransactionsAppBar.dart`) — **Issue #77**
   - [x] **Custom Add Transaction Flow (`promptsOrder` / `pages/editAddTransactionOrderPage.dart`)** — **Issue #78**
   - [x] **Selectable Items Bottom Sheet** (>3 items in Add Transaction) — **Issue #79**
   - [x] **Swipe Dates in Add Transaction** (`DateButton` horizontal swipe) — **Issue #80**
   - [x] **App Links Export** for selected & repetitive transactions (`appLinks.dart`) — **Issue #81**
   - [x] **Custom Exchange Rate on Balance Transfer** (`transferBalancePage.dart`) — **Issue #82**
   - [x] **Pages Framework & Page Info Section** (`PageInfo` in `pageFramework.dart`) — **Issue #83**
   - [x] **Subscription Page Graph Visual** (`SubscriptionGraphVisual` in `subscriptionsPage.dart`) — **Issue #84**
   - [x] **New Progress Bar Pill Style** (`ProgressBarStyle.pill` in `progressBar.dart`) — **Issue #85**
   - [x] **Account Filter for All-Transaction Budgets** (`walletFks` in `editBudgetPage.dart`) — **Issue #86**
   - [x] **Budget Spending Limit Total Type & Sorting** (`editBudgetPage.dart`, `budgetPage.dart`) — **Issue #87**
   - [x] **Single-Instance Windows Protocol Forwarding** (`main.cpp`, `flutter_window.cpp`) — **Issue #34**
   - [x] **Monthly Account Breakdown & Filter Banners** (`transactionsListPage.dart`) — **Issue #88**
   - [x] **Average Daily Spending & Remaining Count Metrics** (`walletDetailsPage.dart`) — **Issue #89**
   - [x] **Edit More Page Shortcuts Customization** (`settingsPage.dart`) — **Issue #91**
   - [x] **CSV Discard Changes Warning & Preview Column Selection** (`importCSV.dart`) — **Issue #92**
   - [ ] **Pin Transactions UI / Homepage** (`pages/homePage/homePagePinnedTransactions.dart`, `widgets/pinnedTransactions.dart`).
   - [ ] **Currency Symbols Fallback Font** (`NotoSans-Regular-Currency-Symbols-Fallback.otf` as `Fallback` family).

---

## Phase 3 — Large Features, Performance & Architecture

1. **Calendar Page (6.0.0):** Dedicated calendar view with daily/monthly totals, filters, search, net/day toggle, and quick-add on selected date.
2. **Budget & Reporting Upgrades (6.0.0 / 6.6.0 / 6.7.0):**
   - Hierarchical category-to-subcategory tree in `budgetPage.dart` (replace TODOs at `:188,421`).
   - "Added only" custom period budgets line graph, spending/day, income-in-spending / expense-in-savings totals, category ordering in goals, and All Spending average spending / remaining repetitive count.
3. **Tier 1 & Tier 2 Performance/Memory (`docs/eval/02-tier1-memory.md`, `03-tier2-ui-lag.md`):**
   - Bound `recentCapturedNotifications`, cancel full-table Drift watchers on dispose, eliminate whole-app rebuilds & build-time Drift stream construction, and restore `VisibilityDetector` unloading where appropriate.
4. **CSV & Sync Upgrades:**
   - CSV preview column selection, semicolon auto-detection, discard warning, Google Drive import.
   - Research & implement `AppSettings` sync/restore on first login (`syncClient.dart` — 6.6.0).

---

## Phase 4 — Platform-Scoped & Blocked Items (Deferred / On-Demand)

- **Android-Only:** New Budget/Accounts/Income-Expense Home Screen Widgets (`android/.../kotlin/com/example/budget/`), floating nav bar, widget configuration guide, keyboard autofocus tweaks.
- **Blocked / External:** Cashew Intelligence / App Automation AI features (requires LLM provider, API keys, privacy review).
