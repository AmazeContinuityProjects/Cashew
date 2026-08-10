# Tier 1 — Memory Leaks / Heap Growth

13 items. All verified with `file:line`. Fix priority: highest first.

---

## 1. Unbounded global list — `recentCapturedNotifications` never truncated

- **Location:** `budget/lib/pages/autoTransactionsPageEmail.dart:62`
- **Leak:** `recentCapturedNotifications.insert(0, messageString); recentCapturedNotifications.take(50);` — `.take(50)` returns a lazy iterable, result discarded; the list grows by one String per captured Android notification for the app's whole lifetime. **Guaranteed unbounded growth.**
- **Fix:** in-place cap: `if (recentCapturedNotifications.length > 50) recentCapturedNotifications.removeRange(50, length)`.

## 2. Drift watch group never cancelled — `watchAllForAutoSync()`

- **Location:** `budget/lib/widgets/navigationFramework.dart:461` + `budget/lib/database/tables.dart:7383-7394`
- **Leak:** `database.watchAllForAutoSync().listen(...)` subscribes to 8 full-table drift `watch()` streams (transactions, categories, wallets, budgets, categoryBudgetLimits, associatedTitles, objectives, scannerTemplates). No stored `StreamSubscription`, no cancel, no dispose. Root widget lives for app lifetime; any re-listen (restore/restart) leaks a second full copy.
- **Fix:** hold `StreamSubscription`, cancel in dispose; only subscribe when autosync actually enabled.

## 3. All 17 nav pages always mounted — `FadeIndexedStack` + `KeepAliveClientMixin`

- **Location:** `budget/lib/widgets/navigationFramework.dart:356-380, 494-495` + `budget/lib/widgets/util/keepAliveClientMixin.dart:3`; 13 home-section usages in `pages/homePage/*.dart`
- **Leak:** every home page + every section is built, mounted, and kept alive permanently — including WalletDetailsPage/All-Spending which watches the entire transactions table. All drift watches, tickers, timers run on hidden tabs, on every launch.
- **Fix:** lazy-mount pages on first visit (keep state once visited); gate section streams behind visibility.

## 4. `TimerBuilder.periodic(5s)` recreates DB watch streams every 5 s, offscreen

- **Location:** `budget/lib/pages/homePage/homePageUpcomingTransactions.dart:32,55`
- **Leak:** two 5-second `TimerBuilder.periodic` builders each construct `watchTotalWithCountOfUpcomingOverdue(...)` (new drift query + subscription + SQL aggregation) on every tick. `KeepAliveClientMixin` keeps this running forever regardless of visibility.
- **Fix:** single `watch()` stream cached in State + `VisibilityDetector` gate.

## 5. `PageFramework.dispose` disposes a parent-owned `ScrollController`

- **Location:** `budget/lib/widgets/framework/pageFramework.dart:140-141, 304` — `_scrollController = widget.scrollController ?? ScrollController()`; `dispose()` unconditionally disposes it. External controllers passed at `transactionsListPage.dart:129`, `homePage.dart:248`, `budgetPage.dart:394`, `creditDebtTransactionsPage.dart:331`, `walletDetailsPage.dart:1238` → double-dispose / use-after-dispose on pop.
- **Fix:** only dispose when internally created.

## 6. Global page-scoped transaction PK caches grow forever

- **Location:** `budget/lib/widgets/transactionEntry/transactionEntry.dart:32-39` + `budget/lib/widgets/transactionEntries.dart:201`
- **Leak:** module-level `globalTransactionsListedOnPageID` (all transaction PKs per list page) and `globalSelectedID` are written on every data snapshot, never invalidated on DB change; duplicate full PK sets retained for every list page ever visited, app lifetime.
- **Fix:** move into State; evict on DB change.

## 7. Per-build heavyweight drift queries in line graph

- **Location:** `budget/lib/pages/homePage/homePageLineGraph.dart:161-214` + `budget/lib/database/tables.dart:1379-1452`
- **Leak:** `watchTotalNetBeforeStartDate...` spawns one `watchSingle()` per wallet (6-way join) and `getTransactionsInTimeRangeFromCategories` fetches the whole range list — both constructed inside `build()`, re-created on every rebuild. Native reads run on the UI-facing executor (`database/platform/native.dart:19` — `MultiExecutor(read: foregroundExecutor…)`).
- **Fix:** cache in State; move reads to background executor (Tier 2).

## 8. `_animationControllerSearch` never disposed

- **Location:** `budget/lib/pages/transactionsSearchPage.dart:45,63` — created in `initState`; `dispose()` (67-71) only disposes `searchInputController`. Every open/close leaks an `AnimationController` + Ticker.
- **Fix:** dispose it.

## 9. `watchForDayChange` perpetual timer chain

- **Location:** `budget/lib/widgets/util/watchForDayChange.dart:23-36`
- **Leak:** chained `Future.delayed(1s)` forever — no dispose, no cancel; wakes UI thread every second for the app's whole lifetime.
- **Fix:** `Timer.periodic` + cancel on dispose.

## 10. Timers fire after dispose

- **Location:** `budget/lib/widgets/fadeIn.dart:330-332` (`Timer(widget.delayStart, ...)` → `_animationController.forward()` on possibly-disposed controller); `budget/lib/widgets/pinWheelReveal.dart:42-44` (`Future.delayed` → `_controller.forward()`)
- **Fix:** cancel timer / check `mounted` in dispose.

## 11. `HomeWidget.widgetClicked` subscription never cancelled

- **Location:** `budget/lib/widgets/util/checkWidgetLaunch.dart:48`
- **Leak:** app-lifetime subscription in a StatefulWidget with no dispose → one per hot-restart/relaunch.
- **Fix:** cancel in dispose.

## 12. Sliding sheet fling leak

- **Location:** `budget/packages/sliding_sheet-0.5.2-modified/lib/src/scrolling.dart:422-459`
- **Leak:** `AnimationController.unbounded(vsync: context.vsync)` created, then `await ballisticController.animateWith(simulation)`; if the route is disposed mid-simulation the awaited future never resumes and the controller (plus ticker) is never disposed.
- **Fix:** try/catch + dispose in `finally`.

## 13. Smaller leaks (batch)

| Item | Location | Fix |
|---|---|---|
| Reorderable list `_itemTranslations` `.clear()` without disposing controllers | `packages/implicitly_animated_reorderable_list-0.4.2-modified/lib/src/implicitly_animated_reorderable_list.dart:384-418, 587-591` | Dispose on clear |
| No-op perf timers allocated per drag move (empty bodies) | `pageFramework.dart:329, 345` | Delete |
| `_animationControllerShift` field-init controller replaced, original never disposed | `pageFramework.dart:142-143, 223-227` | Dispose replaced |
| `_feedbackController` never disposed | `ratingPopup.dart:50-51`, `selectCategoryImage.dart:327` | Dispose |
| `_SheetExtent` listener never removed | `packages/sliding_sheet*/src/scrolling.dart:20-24` | Remove in dispose |
| `GlobalSnackbar` animation controllers never disposed (singleton) | `widgets/globalSnackbar.dart:35-36, 82-90` | Dispose on app shutdown |
| `Future.delayed(300ms)` unawaited in sync | `struct/syncClient.dart:540` | Await/cancel properly |

---

## Top 3 worst memory problems

1. Unbounded `recentCapturedNotifications` (item 1) — guaranteed growth on every device with notification scanning.
2. Permanent full-table drift watch web (items 2 + 3) — dozens of cursors materializing entire transaction tables simultaneously, re-querying on every DB write, forever.
3. Per-build heavyweight queries + global PK caches (items 6 + 7) — redundant CPU plus permanent duplicate data retention.
