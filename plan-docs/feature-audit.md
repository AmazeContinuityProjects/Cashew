# Cashew Feature Audit Matrix (v5.3.5 – v6.7.0)

**Baseline:** `budget/` at `version: 5.4.3+416` (`budget/pubspec.yaml:18`)  
**Sources:** Swarm audits `#6` (`@audit-late`) and `#7` (`@audit-early`), cross-referenced with [`docs/future-track/`](../docs/future-track/README.md) and [`docs/eval/00-summary.md`](../docs/eval/00-summary.md).

## 1. Executive Summary

| Version | Added | Partial | Missing | Notes |
|---|---:|---:|---:|---|
| **5.3.5** | 19 | 3 | 3 | Mostly present in v5.4.3+416; missing Calendar page, Android Category Icons section, and manual graph range apply-on-close. |
| **6.0.0** | 8 | 11 | 40 | Core number/haptic/nav/scroll/net-total settings exist; Calendar, Balance Transfer page, Archive Accounts, Bi-weekly/Quarterly recurrence, and CSV Drive import are missing. |
| **6.5.0** | 2 | 4 | ~50+ | Web `syncEveryChange` and `RenderHomePageWidgets` exist; Category Icon Packs, Customize More Page, Pin Transactions, Balance Transfer Page, and Settings Revamp are missing. |
| **6.6.0** | 2 | 2 | 10 | `SelectCategory` icon scaling and `TodayIndicator` tap-to-info added in `f74c0cad`; `SystemAnimationsWrapper` in `f74c0cad` is broken/inverted; Settings Sync & App Links export missing. |
| **6.7.0** | 0 | 2 | ~34 | Only earlier `HexColorPicker` and `discardChangesPopup` (unwired for titles) exist; all 6.7.0 features/fixes are missing. |

> [!IMPORTANT]
> **Known Baseline Regression (`f74c0cad`):** `SystemAnimationsWrapper` in `budget/lib/main.dart:178-235` has an empty `_checkSystemAnimations()` stub, references undefined `child!` instead of `widget.child`, overwrites `appStateSettings["animationSpeed"] = 0` (the inverse of 6.6.0's requirement), and introduces structural errors in `App.build`. Must be fixed before any feature work.

---

## 2. Version 5.3.5 Audit (25 items — `#7`)

### Added (19)
- **Add home page widget:** `pubspec.yaml:99` (`home_widget: ^0.9.3`), `widgets/util/checkWidgetLaunch.dart` (`updateWidgetColorsAndText`), Android providers (`NetWorthPlusWidgetProvider`, `NetWorthWidgetProvider`, `PlusWidgetProvider`, `TransferWidgetProvider`).
- **Color picker preview:** `widgets/colorPicker.dart:427` (`RingColorPicker` `previewBuilder`), `widgets/selectColor.dart:44,463-472`.
- **Date range exporting for CSV:** `widgets/exportCSV.dart:77,287-306` (`ExportCSV.exportCSV`, `ExportCSVPopup`, `showCustomDateRangePicker`).
- **Month selector sticky while scrolling:** `pages/transactionsListPage.dart:41,175-176` (`SliverStickyHeaderIfTall` + `MonthSelector`).
- **Long-term loans/goals remaining amount to assign:** `pages/objectivePage.dart:452,669` (`objectiveRemainingAmountText`), `pages/objectivesListPage.dart:625`.
- **First weekday setting:** `struct/defaultPreferences.dart:194` (`firstDayOfWeek`), `pages/settingsPage.dart:1775` (`FirstDayOfWeekSetting`), `pages/homePage/homePageHeatmap.dart:141,467`, `struct/dateTimePickerLocalizationsDelegate.dart:7`.
- **Pattern/PIN unlock instead of biometrics-only:** `struct/initializeBiometrics.dart:36,48` (`AuthenticationOptions(biometricOnly: false)`).
- **Amount popup formatting for long calculations:** `widgets/selectAmount.dart:719-781` (`Directionality(textDirection: ui.TextDirection.rtl)`).
- **Paste amount into calculation:** `widgets/selectAmount.dart:496,733` (`pasteFromClipboardIntoCalculation`).
- **Consistent capitalization:** `functions.dart:31-37` (`capitalizeFirst`, `capitalizeFirstofEach`).
- **Exact repeat count with set end date:** `pages/addTransactionPage.dart:663,1342` (`countTransactionOccurrences(..., endDate: selectedEndDate)`).
- **All Spending page date range from other means:** `pages/walletDetailsPage.dart:75` (`getDateTimeRangeForPassedSearchFilters`).
- **Popup heights & emoji selection menu:** `widgets/selectCategoryImage.dart:67,147,220` (`openEmojiSelectorPopup`, `UseEmoji`).
- **Gray scale custom app color:** `colors.dart:375,386,416` (`isGrayScale`, `getGrayScaleColorScheme`).
- **Delete fallback wallet & reassign:** `pages/editWalletsPage.dart:372,435,470-476` (`deleteWalletPopup`, `mergeWalletPopup`, `moveWalletTransactions`, `convertToPrimaryWallet`).
- **Trim strings in search:** `pages/transactionFilters.dart:288,379,1154-1215`.
- **Automatic filters when searching date/name/amount:** `pages/transactionFilters.dart:378,401` (`parseSearchQueryForAmountText`, `parseSearchQueryForDateTimeText`).
- **Heatmap performance & directionality:** `pages/homePage/homePageHeatmap.dart:187`, `functions.dart:1448-1483` (`OffsetDirectionality`, `AlignmentDirectionality`).
- **Primary wallet switch performance:** `widgets/walletEntry.dart:395-416` (skips `updateGlobalState: true` when currency/decimals unchanged).

### Partial (3)
- **Revamp All Spending page totals:** `pages/walletDetailsPage.dart:114,285,426` exists, lacks 6.0.0 average spending / remaining repetitive count revamp.
- **Unarchive category unpins automatically:** Budgets (`editBudgetPage.dart:234`) & Objectives (`editObjectivesPage.dart:209`) support `archived` + unpin, but Categories have no `archived` column in `database/tables.dart`.
- **Keyboard focus animation performance:** `widgets/selectCategoryImage.dart:111-125` has commented-out `Focus(onFocusChange: ...)`.

### Missing (3)
- **New calendar page** (only `showCustomDatePicker` popup exists).
- **Category icons section Android**.
- **Manual max/min range of spending graph applies on close**.

---

## 3. Version 6.0.0 Audit (59 items — `#7`)

### Added (8)
- **Reworked number format settings:** `struct/defaultPreferences.dart:218-222`, `pages/settingsPage.dart:1175-1331`.
- **Haptic feedback interaction settings:** `struct/defaultPreferences.dart:227-230`, `pages/settingsPage.dart:1562,1711,1769`.
- **Edit navigation bar tab setting:** `struct/defaultPreferences.dart:108-110` (`customNavBarShortcut0/1/2`), `pages/settingsPage.dart:317`.
- **Scroll behavior setting:** `struct/scrollBehaviorOverride.dart:5`.
- **Improved cursor color:** `widgets/textInput.dart:209`.
- **Net total style setting (colorful/simple):** `struct/defaultPreferences.dart:131` (`netTotalsColorful`), `homePageNetWorth.dart:53`, `walletDetailsPage.dart:650`.
- **App Link flow improvements:** `pubspec.yaml:101` (`app_links: ^6.1.4`), `widgets/util/appLinks.dart:27,76,280`.
- **Title recommendation algorithm & subcategory prioritization:** `pages/addTransactionPage.dart:3033` (`associatedTitlePk` lookup).

### Partial (11)
- **Category icon packs & background shapes:** `pages/editCategoriesPage.dart:836` has commented-out `CategoryIconPackSelection()`.
- **Custom transaction layouts (compact/large):** `nonCompactTransactions` exists behind debug flag (`debugPage.dart:144`, `transactionEntry.dart:436`).
- **Custom add transaction flow and prompts:** `askForTransactionTitle` / `askForTransactionNoteWithTitle` exist (`defaultPreferences.dart:116-117`), custom prompt order missing.
- **Search directly in Search transactions page:** `transactionsSearchPage.dart:48` has `searchInputController`, lacks instant/direct search revamp.
- **Debug logging shortcut in about page:** `aboutPage.dart:63-68` long-presses to `DebugPage()` when `allowDebugFlags` is true; no log export shortcut.
- **Archiving/hiding budgets, goals, long-term loans:** `archived` exists on budgets/objectives; list hiding/filtering is partial.
- **Pinned transactions (long press +) & merged frequent transactions:** `fab.dart:41-47` opens `AddMoreThingsPopup()`, pinning/merging missing.
- **Accounts list page / decimal places / custom cycle / grouped totals:** `walletsListCurrencyBreakdown` exists (`homePageWalletList.dart:105`); `accountsPage.dart:27` is currently Data & Backup, not Accounts list.
- **Overdue transactions warning banner:** `homePageUpcomingTransactions.dart:58-74` shows `TransactionsAmountBox`, not warning banner.
- **Disable shortcuts on More/Profile page & add shortcuts:** `showFAQAndHelpLink` & `showBillSplitterShortcut` exist (`settingsPage.dart:102,222`); all-transactions/search/calendar shortcuts & per-item toggles missing.
- **New onboarding tutorial & feature discovery:** `onBoardingPage.dart` exists; `feature_discovery` is commented out (`pubspec.yaml:91`).

### Missing (40)
Key missing blocks:
- Calendar page (daily/monthly totals, filters, search, quick-add, net/day toggle).
- Settings page revamp; Date format setting; Date selector type setting; Automatic decimal placement; Biometrics auto-lock on close; Left-handed access; Font scale & custom font files; Animated budget container; Prompt for upcoming amount when paid; Floating nav bar (Android); Transaction time display; Subcategory icon option; Group transfer transactions together; Row entry interactions; Selectable items bottom sheet (>3 items); Swipe between dates in Add Transaction.
- Bi-weekly & quarterly recurrence (`BudgetReoccurence` in `tables.dart:42` lacks them); Excluded from totals filter; Search operators (`and`/`&&`/`or`/`||`); Sort transactions in Search & monthly list; Bulk edit include/exclude & note; Partial calculation eval & copy/paste; New Balance Transfer & Correct Total Balance pages; Pages Framework & Page Info; Subscription page graph; New progress bar & goal pill style; Custom currency number format; Account filter for all-transaction budgets; Archive accounts; Budget spending limit total type & sort; Custom exchange rate on transfer; Monthly list custom total header & filter banners; All Spending average spending & remaining count; Heatmap long-press -> All Spending; Primary account behavior; CSV discard warning, preview column selection, Google Drive import, semicolon auto-detect; New Android widgets; Experimental & App Automation (Cashew Intelligence — blocked/external).

---

## 4. Version 6.5.0 Audit (`#6`)

### Added (2)
- **Home screen widgets always update on data change:** `RenderHomePageWidgets` (`checkWidgetLaunch.dart:106-230`) mounted in `homePage.dart:252`.
- **Sync automatically after every change for web:** `syncEveryChange` defaults to `kIsWeb` (`defaultPreferences.dart:21`); `createSyncBackup` (`syncClient.dart:77-94`) runs debounced backup.

### Partial (4)
- **Force update on Home screen (widgets):** `updateWidgetColorsAndText` (`checkWidgetLaunch.dart:113-161`) wired for accent/theme/opacity, not general settings or new widget providers.
- **Splitter UI layout & global multiplier:** `multiplierAmount` persists (`billSplitter.dart:118,551-558`), UI layout polish missing.
- **Force delete all data on exit (Preview demo):** `deletePreviewData` (`generatePreviewData.dart:18,844,920`) runs on explicit exit only.
- **"Remove animations" OS setting:** `SystemAnimationsWrapper` (`main.dart:178-235`) added in `f74c0cad` but broken/inverted.

### Missing (Key Items)
- Feature blocks: Category Icon Packs (`categoryIconPack`), Budget/Accounts/Income-Expense Android widgets, Customize More Page, Settings Revamp, Add Transaction Flow (`promptsOrder`), `BalanceTransferPage`, Pin Transactions (`Transactions.pinned` column), Sort Transactions, Custom Transaction Layout.
- Performance & UX fixes: `VisibilityDetector` unloading (`transactionEntry.dart:742-744`), open/close nav animation optimization, subcategory selection in transfer/correct balance popups, initial landscape tab = first enabled tab (`navigationFramework.dart:382-388`), back button -> first enabled tab (`navigationFramework.dart:241-250`), keyboard autofocus & amount text validation, bottom sheet sizing, exchange rate opacity, widget config guide, 100% loan checkmark (`showObjectivePercentageCheck` unused), partial one-time loan naming, auto switch loan tabs, archived subcategories edit fix, upcoming "future days" vs "previous days" filter, line graph side label overlap, note tooltip padding/timeout (`transactionEntryNote.dart:52-54`), auto-pay info in TransactionTypeInfoEntry, automatic backup date check on resume (`onAppResume.dart`), All Spending filter auto-apply (`walletDetailsPage.dart:155-165`), bottom button corner radius & tertiary color.

---

## 5. Version 6.6.0 Audit (14 items — `#6`)

### Added (2, via `f74c0cad`)
- **Category icons sizing in grid on large screens:** `SelectCategory` (`selectCategory.dart:286-288`) scales `size` by `MediaQuery.textScalerOf(context).scale(1.0).clamp(0.85, 1.3)`.
- **Tap "Today" in budget progress bar for calculation info:** `TodayIndicator` (`budgetContainer.dart:1124+`) calls `showPeriodInfoPopup`.

### Partial (2)
- **OS animations preference no longer overwrites Animations & Motion setting:** `SystemAnimationsWrapper` (`main.dart:223-229`) currently *overwrites* `animationSpeed = 0` and has syntax/structural errors.
- **Changelog displays only for major/minor versions:** `showChangelog.dart:2452-2593` has `majorChangesOnly` for non-English locales, still renders patches when false.

### Missing (10)
- Home screen page layout & resizing Android (`homePage.dart`).
- Transaction type info popup (`TransactionTypeInfoEntry` in `addTransactionPage.dart`).
- Long-term loan/installment info spacing (`homePageObjectives.dart`, `homePageCreditDebts.dart`).
- Statistic totals when including income in spending budget / expense in savings budget (`budgetPage.dart`, `tables.dart`).
- Export selected transaction references with app links (`appLinks.dart` is inbound-only).
- Restore settings on first sync/login (`syncClient.dart` does not sync `AppSettings`).
- Message parsing automation template save changes & preview/debug view (`autoTransactionsPageEmail.dart`, `addEmailTemplate.dart`).
- Skip setting time when bulk editing date of selected transactions (`selectedTransactionsAppBar.dart`).
- Ordering of categories in category spending/saving goals (`addBudgetPage.dart`, `editBudgetLimitsPage.dart`).
- Full screen sidebar navigation bar/button position (`navigationSidebar.dart`, `pageFramework.dart`).

---

## 6. Version 6.7.0 Audit (`#6`)

### Partial (2)
- **Custom HEX color selection UI:** `HexColorPicker` (`selectColor.dart:559-646`) and `HexColor` (`colors.dart:251-272`) exist from earlier versions; 6.7.0 updates missing.
- **Discard changes popup when editing titles:** `discardChangesPopup` (`openPopup.dart:517`) exists elsewhere, not wired in `addAssociatedTitlePage.dart` / `editAssociatedTitlesPage.dart`.

### Missing (All 6.7.0 Features & Fixes)
- New Android home page widgets & resizing/layout; Generic page structure & app bar/overscroll consistency (`pageFramework.dart`); Popup button/content layout (`popupFramework.dart`).
- "Do not skip" / "pay" options in popup (`upcomingTransactionsFunctions.dart`); Skipped transactions in upcoming percentage.
- "Added only" custom time period budgets line graph & date ranges; Spending per day & total day range; Hierarchical category-to-subcategory representation (`budgetPage.dart:188,421` TODOs); "All categories" goal banner totals; Income/expense budget category entry display.
- Repetitive transactions end-of-month overflow (`upcomingTransactionsFunctions.dart` — aligns with Tier 0 Bug #1).
- Overlay hints triggering once; Sidebar collapse/expand performance & landscape floating app bar; Duplicate transaction flow direct edit (`addTransactionPage.dart:1627-1640` — aligns with Tier 0 Bug #2).
- Message parser irregular spaces & containers; Resulting account amount on transfer page; Account list currency totals option & row layout; Web total balance decimal places.
- Numpad input/focus/navigation & bottom sheet keyboard focus; All Spending Summary background performance; Scroll to top on same-page sidebar navigation (`navigationSidebar.dart:588-592`); Multi-select popup in landscape; Category order in add transaction prompt order; Visual glitch long-pressing date/time.
- Disable keyboard shortcuts in text fields (`keyboardIntents.dart:6-48` lacks `EditableText`/focus guard); Export local link for transactions on web & repetitive transactions; Disable "About" shortcut on More page; Dropdown gestures & highlight overlay; Pinned account filter persistence on monthly page; Edit budget full-screen layout & auto-expand filters; Large screen layouts; Currency symbols update; External configuration export dialog & info.

---

## 7. Upstream v6.7.2 `.apkm` Reference Architecture (`#17`)

Read-only inspection of Cashew v6.7.2 (`base.apk` + `libapp.so`, 353 `package:budget/*.dart` files) confirms how upstream structures the missing 6.0.0–6.7.2 features:

- **Android Widgets (10 providers):** 4 existing + 6 new (`NetWorthWideWidgetProvider`, `AccountsListWidgetProvider`, `BudgetWidgetProvider`, `BudgetSquareCompactWidgetProvider`, `IncomeExpenseWidgetProvider`, `ShortcutsWidgetProvider`).
- **Fonts & Assets:** `material_symbols_icons` (`MaterialSymbolsOutlined/Rounded/Sharp.ttf`), `NotoSans-Regular-Currency-Symbols-Fallback.otf` (`Fallback` family for currency symbols), `packages/reel_text`, `assets/icons/fun/{party-hat,santa-hat,shining}.png`, `assets/icons/intelligence/{android,apple,gemini}.png`.
- **Translations:** 1,719 keys in v6.7.2 `en.json` vs 1,182 in local `5.4.3` (612 new keys).
- **Key Upstream Dart Modules:**
  - Category Icon Packs: `widgets/selectCategoryIconPack.dart` (`CategoryIconPack`, `CategoryIconPackSelection`, `PickCategoryIconPackSetting`).
  - Calendar: `pages/calendarPage.dart` (`CalendarPage`, `CalendarPageState`).
  - Balance Transfer / Correct Balance: `pages/transferBalancePage.dart` (`TransferBalancePage`, `openTransferBalancePage`), `pages/correctTotalBalancePage.dart`.
  - Add Transaction Flow / Order: `pages/editAddTransactionOrderPage.dart`.
  - Pin Transactions: `pages/homePage/homePagePinnedTransactions.dart`, `widgets/pinnedTransactions.dart`.
  - Tags: `pages/addTagPage.dart`, `pages/editTagsPage.dart`.
  - Hierarchical Budget Categories & Graphs: `widgets/categoryHierarchy.dart`, `widgets/budgetHistoryLineGraph.dart`, `pages/homePage/homePageStackedBarGraph.dart` (`widgets/stackedBarGraph.dart`).
  - Accounts List, Experimental, Onboarding, More Customization: `pages/walletsListPage.dart`, `pages/experimentalFeaturesPage.dart`, `pages/onBoardingHelpOverlay.dart`, `widgets/reorderableEnabledDisabledSliverList.dart`.
  - Database Split & Migrations: `database/schema_versions.dart`, `database/base/*`, `database/queries/*`.
  - Cashew Intelligence (Blocked/External): `package:budget/nextGen/*` (`intelligence.dart`, `prompts.dart`, `registry.dart`, `ui/services/{appleIntelligence,geminiIntelligence}.dart`, `ui/settings/*`, `ui/intelligenceUsage/*`).
