# Cashew Clean-Room Engineering Handoff & Agent Starter Guide

**Repository:** `AmazeContinuityProjects/Cashew`  
**Current Branch:** `main`  
**GitHub Project Board:** [Cashew Clean-Room Roadmap (Project #3)](https://github.com/orgs/AmazeContinuityProjects/projects/3)  
**Last Verified Test Suite:** `flutter test` (104/104 tests passing across all suites)  
**Static Analysis:** `flutter analyze --no-pub` (0 errors)

---

## 1. Executive Summary & Philosophy

This project is a **strict clean-room reimplementation** of Cashew features (v5.3.5 through v6.7.2) and architectural stabilization based on observed behavior, black-box analysis, issue specifications, and local code audits. 

### Core Rules for Future Agents:
1. **Never copy decompiled upstream code:** Implement idiomatic Dart/Flutter/C++ solutions using existing patterns in `budget/`.
2. **Every issue is tracked on GitHub:** There are 175 granular issues mapped across Phases 0–4 with custom `phase-*` labels, milestones, and project board statuses.
3. **Commit & Push Protocol:** Every batch of completed issues must:
   - Pass `flutter analyze --no-pub` with **0 errors**.
   - Pass all unit/widget tests in `budget/test/`.
   - Be committed and pushed to `origin main`.
   - Have a detailed comment added to every closed GitHub issue explaining **how the issue was tackled, architected, and verified**.
   - Be synchronized to Project #3 via `python scripts/sync_github_project.py`.
   - Be documented in `.journal/` and indexed in `plan-docs/`.

---

## 2. Overall Progress by Phase

| Phase | Milestone Name | Total Issues | Closed | Status |
|---|---|---:|---:|:---:|
| **Phase 0** | Unblock Build & Critical Correctness | 11 | 10 | **Completed** (1 host-blocked: Windows Developer Mode for symlinks) |
| **Phase 1** | Quick Wins & Desktop Ergonomics | 73 | 42 | **Completed** (All core desktop/UI quick-wins landed) |
| **Phase 2** | Medium Features & Schema Migrations | 50 | 27 | **In Progress** (Batches 1–5 landed; Batch 6 remaining) |
| **Phase 3** | Large Features, Performance & Architecture | 33 | 0 | **Pending** (Next major phase) |
| **Phase 4** | Platform-Scoped & Blocked Items | 8 | 0 | **Pending** (Android native widgets & AI external features) |
| **Total** | | **175** | **79** | **79 Closed / 96 Open** |

---

## 3. Detailed Phase Breakdown of Completed Work

### Phase 0: Unblock Build & Critical Correctness (Closed #1–#10)
- **`budget/lib/main.dart`:** Fixed `f74c0cad` regression in `SystemAnimationsWrapper` and `App.build`. Corrected `child!` to `widget.child`, resolved syntax/structural errors, and ensured OS `disableAnimationsOf` does not overwrite `appStateSettings["animationSpeed"]`.
- **Date/Currency Logic:** Fixed recurring transaction date drift via `addMonthsClamped(base, months)`; guarded transaction duplication on save failure (`lastSavedTransactionPk`); fixed double currency conversion on wallet transfer amounts; stabilized per-row UUID keys in `billSplitter.dart`; fixed exchange rates silently going stale.
- **Desktop/Windows Startup:** Guarded Firebase and notifications initialization; mapped Windows timezone names to IANA; prevented biometrics authentication lockout on desktop (`authAvailable: false` fallback); gated mobile-only quick actions and in-app purchase plugins.

### Phase 1: Quick Wins & Desktop Ergonomics (Batches 1–4)
- **Batch 1 (#41–#47, #49):** Major/minor-only changelog filter (`showChangelog.dart`); dynamic landscape/desktop initial tab selection (`getFirstEnabledNavbarIndex()`); back button routing to first enabled tab; sidebar same-page scroll-to-top; global keyboard shortcut isolation when focused on text fields; `discardChangesPopup` for title edits; note tooltip padding & timeout removal; 100% completion check mark in `ObjectivePercentTag`.
- **Batch 2 (#50–#58):** Transfer/Correct Balance subcategory selection and live balance calculations; button styling (`useTertiaryColor`, `removeBottomBorderRadius`); settings for date format (`dateFormat`), date selector type (`dateSelectorType`), automatic decimal placement (`autoDecimal`), font scaling (`fontScale`), custom font (`customFont`), left-handed layout (`leftHanded`), animated budget container (`animatedBudget`), transaction entry time display (`showTransactionTime`), and subcategory icon display (`subcategoryIcon`).
- **Batch 3 (#59–#62, #30–#33):** Search boolean operators (`and`, `&&`, `or`, `||`) with recursive AST evaluation; transaction sorting (date, amount, title, custom) in Search and monthly lists; heatmap calendar long-press navigation to All Spending; All Spending total banner filter auto-apply; native desktop file save dialog (`FileSelectorPlatform.instance.getSaveLocation`); desktop notification permissions guard; Windows runner title `Cashew` and metadata in `main.cpp`/`Runner.rc`; window minimum size constraints (400x500) via `WM_GETMINMAXINFO` in `flutter_window.cpp`.
- **Batch 4 (#63–#67, #35–#37):** Navigation bar tab reordering & customization; prompt for upcoming transaction amount when paid (`promptUpcomingAmount`); net total styling (`netTotalsColorful`); currency symbol vs code display; custom decimal/thousand grouping separators; Win32 `WM_SETTINGCHANGE` (`ImmersiveColorSet`) dynamic dark titlebar; desktop `CallbackShortcuts` (Escape, Back, Delete, Numpad); right-click (`onSecondaryTapUp`) context menu on transaction entries.

### Phase 2: Medium Features & Schema Migrations (Batches 1–5)
- **Batch 1 (#68–#71):** Drift schema v47 migration (`from46To47`); extended `BudgetReoccurence` with `biweekly` and `quarterly`; added `archived` column to `Wallets` (with wallet archive toggles and list filtering); added `pinned` column to `Transactions` (with visual badges and pin toggles); added `archived` column to `Categories` (unarchiving auto-unpins category).
- **Batch 2 (#72–#77):** Clean-room implemented dedicated full-page flows for `TransferBalancePage` and `CorrectTotalBalancePage`; grouped transfer transactions (`groupTransferTransactions`); custom transaction layouts (compact vs large/expanded); Customize More Page (`ReorderableEnabledDisabledSliverList` and shortcut card order/toggles); Category Icon Packs (`CategoryIconPackSelection` for Outlined, Rounded, Sharp, Default, and background shapes); multi-transaction bulk editing (date preserving time, notes, budget exclusion).
- **Batch 3 (#78–#82):** Custom Add Transaction prompt flow and ordering (`EditAddTransactionOrderPage`, `promptsOrder`); adaptive modal bottom sheet presentation for >3 items in `openBottomSheet.dart`; horizontal swipe date navigation in `AddTransactionPage`; App Links export (`cashew://transaction/...`) for single, recurring, and bulk transactions; custom exchange rate overrides on balance transfers.
- **Batch 4 (#83–#87):** `PageInfo` overview banners inside `PageFramework`; interactive `SubscriptionGraphVisual` projections; modern pill progress bars (`ProgressBarStyle.pill`) and goal percentage pill tags; account filter selection (`walletFks`) on all-transaction budgets; budget spending limit total types and detail transaction sorting.
- **Batch 5 (#34, #88–#89, #91–#92):** Windows single-instance process detection via `FindWindow` and protocol forwarding via `WM_COPYDATA` (APPLINK_MSG_ID) in `main.cpp`/`flutter_window.cpp`; custom monthly filter banners and account breakdowns in `transactionsListPage.dart`; All Spending average daily/monthly spending and remaining repetitive counts in `walletDetailsPage.dart`; More page shortcut card toggles (FAQ, All Transactions, Search, Calendar); CSV discard confirmation dialog and interactive column mapping interface in `importCSV.dart`.

---

## 4. Where to Resume: Immediate Next Tasks

The next agent should resume with **Phase 2 Batch 6**, then transition directly into **Phase 3**:

### Phase 2 Batch 6 (Remaining Phase 2 Items):
1. **Issue #93 (v6.0.0):** Google Drive backup / sync import integration in `budget/lib/widgets/importCSV.dart` and `budget/lib/struct/syncClient.dart`.
2. **Issue #94 (v6.0.0):** Semicolon auto-detection for CSV delimiter parsing in `budget/lib/widgets/importCSV.dart`.
3. **Issue #95 (v6.0.0):** Title recommendation algorithm & subcategory prioritization enhancements in `budget/lib/pages/addTransactionPage.dart`.
4. **Issue #96 (v6.6.0):** Settings restore & cloud sync on first login in `budget/lib/struct/syncClient.dart`.

### Phase 3: Large Features, Performance & Architecture:
1. **Issue #88 (v6.0.0 Calendar Page):** Build the dedicated full-screen `CalendarPage` (`budget/lib/pages/calendarPage.dart`) with daily and monthly totals, category/wallet filters, search integration, quick-add on selected day, and net/day spending toggle.
2. **Issue #100 / #101 (v6.7.0 Hierarchical Budget Categories):** Replace TODOs in `budgetPage.dart` with a full hierarchical category-to-subcategory tree (`categoryHierarchy.dart`) and budget history line graphs.
3. **Tier 1 & Tier 2 Performance Fixes (Issues #12–#29):**
   - #12: Bound `recentCapturedNotifications` list.
   - #13: Cancel `watchAllForAutoSync()` Drift subscription on dispose.
   - #14: Lazy-mount navigation pages instead of keeping all 17 mounted simultaneously.
   - #25: Replace whole-MaterialApp rebuilds (`updateGlobalState: true`) with scoped ChangeNotifiers / ValueNotifiers.
   - #26: Move inline Drift `watch()` streams out of `build()` into State.
   - #27: Move heavy SQL reads to background isolates and add database indexes.

---

## 5. Development & Verification Workflow for Future Agents

Always run these commands inside the `budget/` directory:

```bash
# 1. Check static analysis (MUST have 0 errors)
flutter analyze --no-pub

# 2. Run test suites
flutter test

# 3. If schema changes are made to budget/lib/database/tables.dart:
dart run build_runner build --delete-conflicting-outputs

# 4. Commit and push to git
git add .
git commit -m "feat: <Clear concise message>"
git push origin main

# 5. Comment on GitHub issues and close them (use scripts/comment_*.py as reference)
gh issue comment <number> -R AmazeContinuityProjects/Cashew --body "<Resolution Details>"
gh issue close <number> -R AmazeContinuityProjects/Cashew

# 6. Synchronize the GitHub Project roadmap
python scripts/sync_github_project.py
```

---

## 6. Key File & Directory Index

- **`.journal/`:** Chronological record of all planning, architecture decisions, and verified batch milestones (`001` through `017`).
- **`plan-docs/feature-audit.md`:** Comprehensive v5.3.5–v6.7.2 feature audit matrix.
- **`plan-docs/implementation-plan.md`:** Phased implementation roadmap.
- **`plan-docs/windows-runner-plan.md`:** Native Windows runner integration architecture.
- **`plan-docs/github-issues.md`:** Full tracking index of all 175 issues with URLs, labels, and states.
- **`scripts/sync_github_project.py`:** Syncs GitHub issues, labels, milestones, and Project #3 fields.
- **`budget/lib/database/tables.dart`:** Drift schema definition (currently v47).
- **`budget/windows/runner/`:** Native Windows runner C++ code (`main.cpp`, `flutter_window.cpp`).
- **`docs/eval/`:** Architectural audits for Tier 0 (correctness), Tier 1 (memory leaks), Tier 2 (UI lag), and Tier 3 (desktop boot).
