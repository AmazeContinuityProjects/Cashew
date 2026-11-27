#!/usr/bin/env python3
"""Create and track all Cashew backlog GitHub issues on AmazeContinuityProjects/Cashew."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

REPO = "AmazeContinuityProjects/Cashew"
ROOT = Path(__file__).resolve().parent.parent
INDEX_PATH = ROOT / "plan-docs" / "github-issues.md"

PHASE0_CLOSE_COMMENT = (
    "Verified complete in Phase 0 (#20): `flutter analyze --no-pub` passes with 0 errors "
    "and `flutter test` passes 12/12 (`budget/test/recurring_transactions_test.dart`)."
)


def run_gh(args: list[str], retries: int = 5) -> str:
    """Run a gh CLI command with exponential backoff on rate limit or transient errors."""
    delay = 2.0
    for attempt in range(retries):
        proc = subprocess.run(
            ["gh", *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        if proc.returncode == 0:
            return proc.stdout.strip()
        err = (proc.stderr or proc.stdout).strip()
        if "rate limit" in err.lower() or "403" in err or "502" in err or "503" in err:
            if attempt < retries - 1:
                time.sleep(delay)
                delay *= 2
                continue
        raise RuntimeError(f"gh {' '.join(args)} failed (code {proc.returncode}): {err}")
    raise RuntimeError("Unreachable")


def _infer_observed_current(status: str, paths: str, source: str) -> str:
    if "Completed in Phase 0" in status:
        return (
            f"Verified resolved in `budget/` (`v5.4.3+416` + Phase 0 fixes) at {paths}. "
            "Baseline `flutter analyze --no-pub` reports 0 errors and `flutter test` passes 12/12."
        )
    if "Host Blocked" in status:
        return (
            f"Observed during Phase 0 verification at {paths}: `flutter build windows` exits with "
            "`Building with plugins requires symlink support. Please enable Developer Mode in your system settings.`"
        )
    if "Partial" in status:
        return (
            f"Partially present in `budget/` (`v5.4.3+416`) at {paths} (audited in {source}). "
            "Some scaffolding, preference keys, or commented-out stubs exist, but the full end-to-end behavior is incomplete."
        )
    return (
        f"Missing from `budget/` (`v5.4.3+416`) at {paths} (audited in {source}). "
        "Inspected local source files and confirmed the target capability/fix is not yet implemented."
    )


def _infer_observed_target(title: str, source: str, criteria: str) -> str:
    clean_criteria = "; ".join(
        line.lstrip("- ").strip() for line in criteria.splitlines() if line.strip()
    )
    return (
        f"Per {source}, implement the observed target behavior for **{title}**: {clean_criteria}."
    )


def issue(
    title: str,
    source: str,
    status: str,
    phase: str,
    paths: str,
    criteria: str,
    labels: list[str],
    close_phase0: bool = False,
) -> dict:
    observed_current = _infer_observed_current(status, paths, source)
    observed_target = _infer_observed_target(title, source, criteria)
    body = (
        "### 1. Clean-Room Context\n"
        "This issue is part of a **clean-room implementation** of Cashew driven strictly by "
        "observed behavior (changelog specifications, runtime/black-box observations, and local "
        "`budget/` codebase inspection). Do **not** copy decompiled upstream code; design and "
        "implement idiomatic Dart/Flutter/C++/Kotlin solutions against our local architecture.\n\n"
        f"**Source:** {source}  \n"
        f"**Status:** {status}  \n"
        f"**Target Phase:** {phase}\n\n"
        "### 2. Observed Current State (`budget/` v5.4.3+416)\n"
        f"- **Relevant Files / Symbols:** {paths}\n"
        f"- **Observed Behavior:** {observed_current}\n\n"
        "### 3. Observed Target Behavior\n"
        f"{observed_target}\n\n"
        "### 4. Clean-Room Acceptance Criteria\n"
        f"{criteria}\n"
        "- Clean-room implementation verified locally with `flutter analyze --no-pub` (0 errors) "
        "and relevant unit/widget tests (`flutter test`)\n"
    )
    return {
        "title": title,
        "body": body,
        "labels": labels,
        "close_phase0": close_phase0,
    }


ISSUES: list[dict] = [
    # =========================================================================
    # PHASE 0 (Completed + 1 Host-Blocked)
    # =========================================================================
    issue(
        "[Phase 0] Fix f74c0cad regression in SystemAnimationsWrapper and App.build",
        "v6.6.0 / implementation-plan.md Phase 0",
        "Completed in Phase 0",
        "Phase 0",
        "`budget/lib/main.dart:178-235` (`SystemAnimationsWrapper`, `App.build`)",
        "- Fix `child!` -> `widget.child` and `App.build` syntax/structural errors\n"
        "- Do not overwrite `appStateSettings['animationSpeed']` with OS `disableAnimationsOf`",
        ["phase-0", "v6.6.0", "ui-ux", "status:completed-phase0"],
        close_phase0=True,
    ),
    issue(
        "[Tier 0] Fix recurring transaction date drift via addMonthsClamped",
        "Tier 0 Bug #1 / v6.7.0",
        "Completed in Phase 0",
        "Phase 0",
        "`budget/lib/struct/upcomingTransactionsFunctions.dart:39-47` (`addMonthsClamped`, `countTransactionOccurrences`)",
        "- Clamp end-of-month dates (e.g., Jan 31 -> Feb 28/29) instead of DateTime overflow\n"
        "- Cover with unit tests in `budget/test/recurring_transactions_test.dart`",
        ["phase-0", "v6.7.0", "database", "status:completed-phase0"],
        close_phase0=True,
    ),
    issue(
        "[Tier 0] Fix duplicate more options duplicating on save failure / stale pk",
        "Tier 0 Bug #2 / v6.7.0",
        "Completed in Phase 0",
        "Phase 0",
        "`budget/lib/pages/addTransactionPage.dart:1628-1640`",
        "- Only duplicate when `addTransaction()` returns `true`\n"
        "- Re-read fresh primary key from DB before duplicating",
        ["phase-0", "v6.7.0", "database", "status:completed-phase0"],
        close_phase0=True,
    ),
    issue(
        "[Tier 0] Fix transfer amount double currency conversion",
        "Tier 0 Bug #3",
        "Completed in Phase 0",
        "Phase 0",
        "`budget/lib/pages/addWalletPage.dart:1136-1157`",
        "- Move currency conversion after `walletTo != null` check so repeated taps do not multiply by `rate^2`",
        ["phase-0", "ui-ux", "status:completed-phase0"],
        close_phase0=True,
    ),
    issue(
        "[Tier 0] Fix billSplitter state resets on rebuild (stable per-row keys)",
        "Tier 0 Bug #6 / v6.5.0",
        "Completed in Phase 0",
        "Phase 0",
        "`budget/lib/pages/billSplitter.dart`",
        "- Persist stable per-row keys at row creation so `setState` does not reset entered amounts or focus",
        ["phase-0", "v6.5.0", "ui-ux", "status:completed-phase0"],
        close_phase0=True,
    ),
    issue(
        "[Tier 0] Fix exchange rates silently stale / never rebroadcast",
        "Tier 0 Bug #7",
        "Completed in Phase 0",
        "Phase 0",
        "`budget/lib/struct/currencyFunctions.dart:14-39` (`getExchangeRates`)",
        "- Always rebroadcast on refresh and surface fetch status to UI",
        ["phase-0", "sync", "status:completed-phase0"],
        close_phase0=True,
    ),
    issue(
        "[Tier 3] Guard Firebase initialization on desktop platforms",
        "Tier 3 #1 / windows-runner-plan.md",
        "Completed in Phase 0",
        "Phase 0",
        "`budget/lib/main.dart:47-57`, `budget/lib/firebase_options.dart`",
        "- Wrap `Firebase.initializeApp` in `try/catch` and skip unsupported desktop targets so `runApp()` boots",
        ["phase-0", "windows", "status:completed-phase0"],
        close_phase0=True,
    ),
    issue(
        "[Tier 3] Guard timezone init and map Windows timezone names to IANA",
        "Tier 3 #2 / windows-runner-plan.md",
        "Completed in Phase 0",
        "Phase 0",
        "`budget/lib/main.dart:61-84,242+` (`resolveIanaTimeZone`, `_windowsTimeZoneMap`)",
        "- Map Windows timezone names to IANA with UTC fallback inside `try/catch`",
        ["phase-0", "windows", "status:completed-phase0"],
        close_phase0=True,
    ),
    issue(
        "[Tier 3] Fix biometrics lockout on desktop when authAvailable is false",
        "Tier 3 #3 / windows-runner-plan.md",
        "Completed in Phase 0",
        "Phase 0",
        "`budget/lib/struct/initializeBiometrics.dart:28-56`",
        "- Feature-detect desktop biometric availability and fall back cleanly instead of locking out users",
        ["phase-0", "windows", "status:completed-phase0"],
        close_phase0=True,
    ),
    issue(
        "[Tier 3] Gate mobile-only quick actions and IAP plugins at startup",
        "Tier 3 #6 / windows-runner-plan.md",
        "Completed in Phase 0",
        "Phase 0",
        "`budget/lib/widgets/navigationFramework.dart:430-433`, `budget/lib/pages/premiumPage.dart:623-627`",
        "- Gate `runQuickActionsPayLoads` and `in_app_purchase` `isAvailable()` on desktop with platform checks and `try/catch`",
        ["phase-0", "windows", "status:completed-phase0"],
        close_phase0=True,
    ),
    issue(
        "[Windows] Enable Windows Developer Mode for Flutter plugin symlinks",
        "implementation-plan.md Phase 0 / #20",
        "Missing (Host Blocked)",
        "Phase 0",
        "`budget/windows/` (`flutter build windows`)",
        "- Enable Developer Mode in Windows Settings on the build host\n"
        "- Verify `flutter build windows` completes with exit code 0",
        ["phase-0", "windows", "blocked-external"],
    ),

    # =========================================================================
    # TIER 1 MEMORY LEAKS (02-tier1-memory.md)
    # =========================================================================
    issue(
        "[Tier 1] Cap unbounded recentCapturedNotifications list",
        "docs/eval/02-tier1-memory.md #1",
        "Missing",
        "Phase 3",
        "`budget/lib/pages/autoTransactionsPageEmail.dart:62`",
        "- Replace discarded `.take(50)` with in-place `removeRange(50, length)` cap",
        ["phase-3", "performance"],
    ),
    issue(
        "[Tier 1] Cancel watchAllForAutoSync() Drift subscription on dispose",
        "docs/eval/02-tier1-memory.md #2",
        "Missing",
        "Phase 3",
        "`budget/lib/widgets/navigationFramework.dart:461`, `budget/lib/database/tables.dart:7383-7394`",
        "- Store `StreamSubscription`, cancel in `dispose()`, and subscribe only when autosync is enabled",
        ["phase-3", "performance", "database", "sync"],
    ),
    issue(
        "[Tier 1] Lazy-mount nav pages instead of keeping all 17 mounted",
        "docs/eval/02-tier1-memory.md #3",
        "Missing",
        "Phase 3",
        "`budget/lib/widgets/navigationFramework.dart:356-380,494-495`, `budget/lib/widgets/util/keepAliveClientMixin.dart:3`",
        "- Lazy-mount navigation tabs on first visit and gate home section streams behind visibility",
        ["phase-3", "performance", "ui-ux"],
    ),
    issue(
        "[Tier 1] Replace 5s TimerBuilder.periodic DB watchers in homePageUpcomingTransactions",
        "docs/eval/02-tier1-memory.md #4",
        "Missing",
        "Phase 3",
        "`budget/lib/pages/homePage/homePageUpcomingTransactions.dart:32,55`",
        "- Cache a single `watch()` stream in `State` and gate with visibility",
        ["phase-3", "performance", "database"],
    ),
    issue(
        "[Tier 1] Fix PageFramework.dispose double-disposing parent-owned ScrollController",
        "docs/eval/02-tier1-memory.md #5",
        "Missing",
        "Phase 3",
        "`budget/lib/widgets/framework/pageFramework.dart:140-141,304`",
        "- Dispose `_scrollController` only when created internally by `PageFramework`",
        ["phase-3", "performance", "ui-ux"],
    ),
    issue(
        "[Tier 1] Move global transaction PK caches into State and evict on DB change",
        "docs/eval/02-tier1-memory.md #6",
        "Missing",
        "Phase 3",
        "`budget/lib/widgets/transactionEntry/transactionEntry.dart:32-39`, `budget/lib/widgets/transactionEntries.dart:201`",
        "- Remove module-level `globalTransactionsListedOnPageID` / `globalSelectedID` retention across page lifetimes",
        ["phase-3", "performance"],
    ),
    issue(
        "[Tier 1] Cache heavyweight Drift queries in State in homePageLineGraph",
        "docs/eval/02-tier1-memory.md #7",
        "Missing",
        "Phase 3",
        "`budget/lib/pages/homePage/homePageLineGraph.dart:161-214`, `budget/lib/database/tables.dart:1379-1452`",
        "- Cache `watchTotalNetBeforeStartDate...` and range fetches in `State` instead of constructing inside `build()`",
        ["phase-3", "performance", "database"],
    ),
    issue(
        "[Tier 1] Dispose _animationControllerSearch in transactionsSearchPage",
        "docs/eval/02-tier1-memory.md #8",
        "Missing",
        "Phase 3",
        "`budget/lib/pages/transactionsSearchPage.dart:45,63,67-71`",
        "- Dispose `_animationControllerSearch` in `dispose()`",
        ["phase-3", "performance", "ui-ux"],
    ),
    issue(
        "[Tier 1] Replace watchForDayChange perpetual Future.delayed chain with cancellable Timer",
        "docs/eval/02-tier1-memory.md #9",
        "Missing",
        "Phase 3",
        "`budget/lib/widgets/util/watchForDayChange.dart:23-36`",
        "- Replace recursive `Future.delayed(1s)` with `Timer.periodic` cancelled on `dispose()`",
        ["phase-3", "performance"],
    ),
    issue(
        "[Tier 1] Cancel timers and check mounted in fadeIn and pinWheelReveal",
        "docs/eval/02-tier1-memory.md #10",
        "Missing",
        "Phase 3",
        "`budget/lib/widgets/fadeIn.dart:330-332`, `budget/lib/widgets/pinWheelReveal.dart:42-44`",
        "- Cancel pending timers in `dispose()` and guard `mounted` before calling `forward()`",
        ["phase-3", "performance", "ui-ux"],
    ),
    issue(
        "[Tier 1] Cancel HomeWidget.widgetClicked stream subscription on dispose",
        "docs/eval/02-tier1-memory.md #11",
        "Missing",
        "Phase 3",
        "`budget/lib/widgets/util/checkWidgetLaunch.dart:48`",
        "- Store and cancel `HomeWidget.widgetClicked` subscription in `dispose()`",
        ["phase-3", "performance", "android-only"],
    ),
    issue(
        "[Tier 1] Dispose ballisticController in sliding_sheet fling on route dispose",
        "docs/eval/02-tier1-memory.md #12",
        "Missing",
        "Phase 3",
        "`budget/packages/sliding_sheet-0.5.2-modified/lib/src/scrolling.dart:422-459`",
        "- Wrap `ballisticController.animateWith(...)` in `try/finally` to always dispose",
        ["phase-3", "performance", "ui-ux"],
    ),
    issue(
        "[Tier 1] Fix smaller animation controller and timer leaks batch",
        "docs/eval/02-tier1-memory.md #13",
        "Missing",
        "Phase 3",
        "`implicitly_animated_reorderable_list.dart`, `pageFramework.dart`, `ratingPopup.dart`, `selectCategoryImage.dart`, `sliding_sheet`, `globalSnackbar.dart`, `syncClient.dart`",
        "- Dispose `_itemTranslations`, replaced `_animationControllerShift`, `_feedbackController`, `GlobalSnackbar` controllers\n"
        "- Remove no-op drag timers and `_SheetExtent` listener leaks; await/cancel `syncClient.dart:540` delay",
        ["phase-3", "performance"],
    ),

    # =========================================================================
    # TIER 2 UI LAG (03-tier2-ui-lag.md)
    # =========================================================================
    issue(
        "[Tier 2] Replace whole-MaterialApp rebuilds (updateGlobalState: true) with scoped ChangeNotifiers",
        "docs/eval/03-tier2-ui-lag.md #1",
        "Missing",
        "Phase 3",
        "40 call sites across `debugPage.dart`, `settingsPage.dart`, `selectColor.dart`, `editWalletsPage.dart`, `homePage.dart`, etc.",
        "- Split `Settings` into per-domain `ChangeNotifier`s and update dependents via `Provider`/`ListenableBuilder`",
        ["phase-3", "performance", "ui-ux"],
    ),
    issue(
        "[Tier 2] Move 100+ inline Drift watch() streams out of build() into State",
        "docs/eval/03-tier2-ui-lag.md #2",
        "Missing",
        "Phase 3",
        "~25 files (`walletDetailsPage.dart`, `transactionEntries.dart`, `addTransactionPage.dart`, `pastBudgetsPage.dart`, etc.)",
        "- Cache `database.watch*` streams in `State` (`late final`) and memoize aggregates in `ValueNotifier`s",
        ["phase-3", "performance", "database"],
    ),
    issue(
        "[Tier 2] Move Drift SQL reads to background executor and add missing indexes",
        "docs/eval/03-tier2-ui-lag.md #3",
        "Missing",
        "Phase 3",
        "`budget/lib/database/platform/native.dart:19-21`, `budget/lib/database/tables.dart`",
        "- Switch `MultiExecutor(read: backgroundExecutor, write: backgroundExecutor)`\n"
        "- Add indexes on `transaction.dateCreated`, `transaction.walletFk`, and category FKs",
        ["phase-3", "performance", "database"],
    ),
    issue(
        "[Tier 2] Replace PieChart 70ms setState stagger loop with single AnimationController",
        "docs/eval/03-tier2-ui-lag.md #4",
        "Missing",
        "Phase 3",
        "`budget/lib/widgets/pieChart.dart:185-194`",
        "- Drive segment reveal with a single `AnimationController` and `Interval` curves",
        ["phase-3", "performance", "ui-ux"],
    ),
    issue(
        "[Tier 2] Add RepaintBoundary, const constructors, and shouldRepaint guards to charts and rows",
        "docs/eval/03-tier2-ui-lag.md #5",
        "Missing",
        "Phase 3",
        "`pieChart.dart`, `barGraph.dart`, `lineGraph.dart`, `budgetContainer.dart`",
        "- Wrap charts in `RepaintBoundary` and implement accurate `shouldRepaint`",
        ["phase-3", "performance", "ui-ux"],
    ),

    # =========================================================================
    # TIER 3 & WINDOWS RUNNER (04-tier3-desktop.md & windows-runner-plan.md)
    # =========================================================================
    issue(
        "[Tier 3 / Windows] Implement native save dialog via file_selector in saveFile.dart",
        "Tier 3 #4 / windows-runner-plan.md Phase A",
        "Missing",
        "Phase 1",
        "`budget/lib/widgets/util/saveFile.dart:130-178`",
        "- Use `file_selector` `getSaveLocation()` on desktop instead of silent `getApplicationDocumentsDirectory()` writes",
        ["phase-1", "windows", "ui-ux"],
    ),
    issue(
        "[Tier 3 / Windows] Hide or disable unsupported notification permission prompts on desktop",
        "Tier 3 #5 / windows-runner-plan.md Phase A",
        "Missing",
        "Phase 1",
        "`budget/lib/widgets/notificationsSettings.dart:502-546`, `budget/lib/pages/notificationsPage.dart:58`",
        "- Hide/disable mobile-only notification permission prompts and `AppSettings.openAppSettings` on desktop",
        ["phase-1", "windows", "ui-ux"],
    ),
    issue(
        "[Windows] Update Windows runner window title to Cashew and verify Runner.rc metadata",
        "windows-runner-plan.md Phase B",
        "Missing",
        "Phase 1",
        "`budget/windows/runner/main.cpp`, `budget/windows/runner/Runner.rc`",
        "- Update window title from `L\"budget\"` to `L\"Cashew\"` and verify product metadata in `Runner.rc`",
        ["phase-1", "windows", "ui-ux"],
    ),
    issue(
        "[Windows] Enforce minimum window size via WM_GETMINMAXINFO in Windows runner",
        "windows-runner-plan.md Phase B",
        "Missing",
        "Phase 1",
        "`budget/windows/runner/win32_window.cpp`, `budget/windows/runner/flutter_window.cpp`",
        "- Handle `WM_GETMINMAXINFO` (or `window_manager`) to prevent narrow resizing from breaking layout",
        ["phase-1", "windows", "ui-ux"],
    ),
    issue(
        "[Windows] Support single-instance WM_COPYDATA / protocol forwarding for app_links",
        "windows-runner-plan.md Phase B",
        "Missing",
        "Phase 2",
        "`budget/windows/runner/main.cpp`, `budget/windows/runner/flutter_window.cpp`",
        "- Forward protocol-activation / `app_links` deep links to the running Windows instance",
        ["phase-2", "windows"],
    ),
    issue(
        "[Windows] Handle WM_SETTINGCHANGE (ImmersiveColorSet) for dynamic dark titlebar",
        "windows-runner-plan.md Phase B",
        "Missing",
        "Phase 1",
        "`budget/windows/runner/win32_window.cpp`",
        "- Update `DWMWA_USE_IMMERSIVE_DARK_MODE` dynamically on `WM_SETTINGCHANGE` (`ImmersiveColorSet`)",
        ["phase-1", "windows", "ui-ux"],
    ),
    issue(
        "[Tier 3 / Windows] Wire CallbackShortcuts for navigation, numpad input, and delete",
        "Tier 3 #7 / windows-runner-plan.md Phase C",
        "Missing",
        "Phase 1",
        "`budget/lib/struct/keyboardIntents.dart`",
        "- Verify and complete `CallbackShortcuts` wiring for desktop keyboard navigation, numpad, and delete",
        ["phase-1", "windows", "ui-ux"],
    ),
    issue(
        "[Tier 3 / Windows] Add right-click (onSecondaryTapUp) context menu support alongside long-press",
        "Tier 3 #7 / windows-runner-plan.md Phase C",
        "Missing",
        "Phase 1",
        "`budget/lib/widgets/util/contextMenu.dart`, `budget/lib/widgets/util/longPressListener.dart`",
        "- Support secondary mouse button (`onSecondaryTapUp`) for context menus on desktop",
        ["phase-1", "windows", "ui-ux"],
    ),
    issue(
        "[Tier 3 / Windows] Audit wide-window breakpoints and desktop scrollbar/mouse-wheel behavior",
        "Tier 3 #8-9 / windows-runner-plan.md Phase C",
        "Missing",
        "Phase 1",
        "`fullPageDoubleColumnLayout.dart`, `navigation_bar.dart`, `scrollBehaviorOverride.dart`, `scrollbarWrap.dart`",
        "- Verify wide-window breakpoints, mouse-wheel scrolling, and visible desktop scrollbars",
        ["phase-1", "windows", "ui-ux"],
    ),

    # =========================================================================
    # CHANGELOG v5.3.5 (Partial & Missing)
    # =========================================================================
    issue(
        "[v5.3.5] Revamp All Spending page totals (average spending & remaining repetitive count)",
        "v5.3.5 / v6.0.0 audit (#7)",
        "Partial",
        "Phase 3",
        "`budget/lib/pages/walletDetailsPage.dart:114,285,426`",
        "- Add 6.0.0 average spending and remaining repetitive transaction count to All Spending summary",
        ["v5.3.5", "v6.0.0", "phase-3", "ui-ux", "status:partial"],
    ),
    issue(
        "[v5.3.5] Support archiving categories and auto-unpinning on unarchive",
        "v5.3.5 audit (#7)",
        "Partial",
        "Phase 2",
        "`budget/lib/database/tables.dart` (`Categories`), `budget/lib/pages/editCategoriesPage.dart`",
        "- Add `archived` column to `Categories` table with migration and unpin-on-unarchive behavior",
        ["v5.3.5", "phase-2", "database", "status:partial"],
    ),
    issue(
        "[v5.3.5] Restore keyboard focus animation performance in selectCategoryImage",
        "v5.3.5 audit (#7)",
        "Partial",
        "Phase 1",
        "`budget/lib/widgets/selectCategoryImage.dart:111-125`",
        "- Re-enable and verify `Focus(onFocusChange: ...)` snapping `bottomSheetControllerGlobal` smoothly",
        ["v5.3.5", "phase-1", "performance", "ui-ux", "status:partial"],
    ),
    issue(
        "[v5.3.5] Add Category Icons section in Settings (Android)",
        "v5.3.5 audit (#7)",
        "Missing",
        "Phase 4",
        "`budget/lib/pages/settingsPage.dart`, `budget/lib/widgets/selectCategoryImage.dart`",
        "- Add Android Category Icons settings section",
        ["v5.3.5", "phase-4", "android-only", "ui-ux"],
    ),
    issue(
        "[v5.3.5] Apply manual max/min range of spending graph on close",
        "v5.3.5 audit (#7)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/homePage/homePageLineGraph.dart`, `budget/lib/widgets/lineGraph.dart`",
        "- Persist and apply manual Y-axis min/max range immediately when closing the configuration popup",
        ["v5.3.5", "phase-1", "ui-ux"],
    ),

    # =========================================================================
    # CHANGELOG v6.0.0 (Partial 11 + Missing 40)
    # =========================================================================
    issue(
        "[v6.0.0] Support category icon packs & background shapes",
        "v6.0.0 / v6.5.0 / v6.7.2 (#7, #17)",
        "Partial",
        "Phase 2",
        "`budget/lib/pages/editCategoriesPage.dart:836`, upstream `widgets/selectCategoryIconPack.dart`",
        "- Implement `CategoryIconPack`, `CategoryIconPackSelection`, `PickCategoryIconPackSetting` and background shapes\n"
        "- Uncomment and wire `CategoryIconPackSelection()` in `editCategoriesPage.dart`",
        ["v6.0.0", "v6.5.0", "v6.7.2", "phase-2", "ui-ux", "status:partial"],
    ),
    issue(
        "[v6.0.0] Graduate custom transaction layouts (compact/large) from debug flags to Settings",
        "v6.0.0 / v6.5.0 (#7, #6)",
        "Partial",
        "Phase 2",
        "`budget/lib/struct/defaultPreferences.dart:36`, `budget/lib/pages/debugPage.dart:144`, `budget/lib/widgets/transactionEntry/transactionEntry.dart:436`",
        "- Expose `nonCompactTransactions` / custom transaction layout options in main Settings",
        ["v6.0.0", "v6.5.0", "phase-2", "ui-ux", "status:partial"],
    ),
    issue(
        "[v6.0.0] Custom add transaction flow and prompt ordering (promptsOrder)",
        "v6.0.0 / v6.5.0 / v6.7.2 (#7, #6, #17)",
        "Partial",
        "Phase 2",
        "`budget/lib/struct/defaultPreferences.dart:116-117`, upstream `pages/editAddTransactionOrderPage.dart`",
        "- Implement customizable `promptsOrder` and `EditAddTransactionOrderPage`",
        ["v6.0.0", "v6.5.0", "v6.7.2", "phase-2", "ui-ux", "status:partial"],
    ),
    issue(
        "[v6.0.0] Revamp instant/direct search in Search Transactions page",
        "v6.0.0 (#7)",
        "Partial",
        "Phase 1",
        "`budget/lib/pages/transactionsSearchPage.dart:48`",
        "- Enable instant/direct search updates in `TransactionsSearchPage` without stale filter delays",
        ["v6.0.0", "phase-1", "ui-ux", "status:partial"],
    ),
    issue(
        "[v6.0.0] Add dedicated debug logging export shortcut in About page",
        "v6.0.0 (#7)",
        "Partial",
        "Phase 1",
        "`budget/lib/pages/aboutPage.dart:63-68`",
        "- Add debug logging export/share shortcut in `AboutPage`",
        ["v6.0.0", "phase-1", "ui-ux", "status:partial"],
    ),
    issue(
        "[v6.0.0] Complete list hiding and filtering for archived budgets, goals, and long-term loans",
        "v6.0.0 (#7)",
        "Partial",
        "Phase 2",
        "`budget/lib/pages/editBudgetPage.dart:233`, `budget/lib/pages/editObjectivesPage.dart:208`",
        "- Hide/filter archived budgets, goals, and long-term loans consistently across list views",
        ["v6.0.0", "phase-2", "ui-ux", "status:partial"],
    ),
    issue(
        "[v6.0.0] Pinned transactions (long-press +) and merged frequent transactions",
        "v6.0.0 / v6.5.0 / v6.7.2 (#7, #6, #17)",
        "Partial",
        "Phase 2",
        "`budget/lib/widgets/fab.dart:41-47`, `budget/lib/database/tables.dart`, upstream `widgets/pinnedTransactions.dart`, `homePagePinnedTransactions.dart`",
        "- Add `pinned` column to `Transactions` table and implement pinned/merged frequent transactions UI",
        ["v6.0.0", "v6.5.0", "v6.7.2", "phase-2", "database", "ui-ux", "status:partial"],
    ),
    issue(
        "[v6.0.0] Accounts list page, decimal places flow, custom cycle per account, and grouped totals",
        "v6.0.0 / v6.7.2 (#7, #17)",
        "Partial",
        "Phase 2",
        "`budget/lib/pages/homePage/homePageWalletList.dart:105`, upstream `pages/walletsListPage.dart`",
        "- Implement dedicated `WalletsListPage` with decimal places flow, custom cycle per account, and grouped currency totals",
        ["v6.0.0", "v6.7.2", "phase-2", "ui-ux", "status:partial"],
    ),
    issue(
        "[v6.0.0] Overdue transactions warning banner on Home page",
        "v6.0.0 (#7)",
        "Partial",
        "Phase 1",
        "`budget/lib/pages/homePage/homePageUpcomingTransactions.dart:58-74`",
        "- Add dedicated overdue transactions warning banner on Home page",
        ["v6.0.0", "phase-1", "ui-ux", "status:partial"],
    ),
    issue(
        "[v6.0.0] Add all-transactions/search/calendar shortcuts and per-shortcut toggles on More page",
        "v6.0.0 / v6.5.0 / v6.7.2 (#7, #6, #17)",
        "Partial",
        "Phase 2",
        "`budget/lib/pages/settingsPage.dart:102,128,222`, upstream `widgets/reorderableEnabledDisabledSliverList.dart`",
        "- Replace hardcoded `MorePages` with customizable reorderable/toggleable shortcuts including All Transactions, Search, and Calendar",
        ["v6.0.0", "v6.5.0", "v6.7.2", "phase-2", "ui-ux", "status:partial"],
    ),
    issue(
        "[v6.0.0] New onboarding tutorial and feature discovery overlay",
        "v6.0.0 / v6.7.2 (#7, #17)",
        "Partial",
        "Phase 2",
        "`budget/lib/pages/onBoardingPage.dart`, `budget/pubspec.yaml:91`, upstream `pages/onBoardingHelpOverlay.dart`",
        "- Implement updated onboarding tutorial and `OnBoardingHelpOverlay`",
        ["v6.0.0", "v6.7.2", "phase-2", "ui-ux", "status:partial"],
    ),
    issue(
        "[v6.0.0] Significant UI/layout improvements & data sync algorithm/reliability",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 3",
        "`budget/lib/struct/syncClient.dart`",
        "- Improve sync reliability, conflict handling, and associated layout polish",
        ["v6.0.0", "phase-3", "sync", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Revamp Settings page layout and sections",
        "v6.0.0 / v6.5.0 (#7, #6)",
        "Missing",
        "Phase 2",
        "`budget/lib/pages/settingsPage.dart`",
        "- Reorganize Settings page into v6.0+/v6.5+ sections and improved visual hierarchy",
        ["v6.0.0", "v6.5.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Add Date format setting (dateFormat)",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 1",
        "`budget/lib/struct/defaultPreferences.dart`, `budget/lib/pages/settingsPage.dart`",
        "- Add `dateFormat` preference and Settings picker, applied across date formatting helpers",
        ["v6.0.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Add Date selector type setting (dateSelectorType)",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 1",
        "`budget/lib/struct/defaultPreferences.dart`, `budget/lib/pages/settingsPage.dart`",
        "- Add `dateSelectorType` setting for choosing date picker style",
        ["v6.0.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Add Automatic decimal placement setting (automaticDecimal)",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 1",
        "`budget/lib/struct/defaultPreferences.dart`, `budget/lib/widgets/selectAmount.dart`",
        "- Add `automaticDecimal` setting and support in `SelectAmount` numpad input",
        ["v6.0.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Biometrics auto-lock after app closed and unlocking flow",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 2",
        "`budget/lib/widgets/util/onAppResume.dart`, `budget/lib/struct/initializeBiometrics.dart`",
        "- Trigger biometric/PIN lock when app resumes after close/background timeout",
        ["v6.0.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Add Left-handed access setting (leftHanded)",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 1",
        "`budget/lib/struct/defaultPreferences.dart`, `budget/lib/pages/settingsPage.dart`",
        "- Add `leftHanded` preference and mirror relevant FAB/action controls",
        ["v6.0.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Add Font scale setting and custom font files",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 1",
        "`budget/lib/struct/defaultPreferences.dart`, `budget/lib/pages/settingsPage.dart`",
        "- Add `fontScale` setting and custom font selection support",
        ["v6.0.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Add Animated budget container setting (animatedBudget)",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 1",
        "`budget/lib/struct/defaultPreferences.dart`, `budget/lib/widgets/budgetContainer.dart`",
        "- Add `animatedBudget` toggle in Settings and respect it in `BudgetContainer`",
        ["v6.0.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Add Prompt for upcoming transaction amount when paid setting",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 1",
        "`budget/lib/struct/defaultPreferences.dart`, `budget/lib/struct/upcomingTransactionsFunctions.dart`",
        "- Add `promptUpcomingAmount` setting and prompt user for actual amount when paying upcoming transactions",
        ["v6.0.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Add Floating navigation bar option (Android)",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 4",
        "`budget/lib/widgets/framework/navigation_bar/navigation_bar.dart`",
        "- Add `floatingNavBar` option for Android bottom navigation bar",
        ["v6.0.0", "phase-4", "android-only", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Add Display transaction time in entry setting (showTransactionTime)",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 1",
        "`budget/lib/struct/defaultPreferences.dart`, `budget/lib/widgets/transactionEntry/transactionEntry.dart`",
        "- Add `showTransactionTime` setting and render time in transaction entry rows when enabled",
        ["v6.0.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Add Use subcategory icon instead of primary setting (subcategoryIcon)",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 1",
        "`budget/lib/struct/defaultPreferences.dart`, `budget/lib/widgets/transactionEntry/transactionEntry.dart`",
        "- Add `subcategoryIcon` setting to display subcategory icon instead of primary category icon",
        ["v6.0.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Group transfer transactions together (groupTransfer)",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 2",
        "`budget/lib/widgets/transactionEntry/transactionEntry.dart:160-265`",
        "- Finish WIP transfer grouping logic and expose `groupTransfer` setting",
        ["v6.0.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Add Transaction row entry interactions setting (rowEntryInteraction)",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 1",
        "`budget/lib/struct/defaultPreferences.dart`, `budget/lib/widgets/transactionEntry/transactionEntry.dart`",
        "- Add `rowEntryInteraction` setting for configurable tap/long-press row actions",
        ["v6.0.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Selectable items bottom sheet in Add Transaction (>3 items)",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 2",
        "`budget/lib/pages/addTransactionPage.dart`",
        "- Show selectable items in a bottom sheet when more than 3 items are available in Add Transaction",
        ["v6.0.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Swipe between dates in Add Transaction",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 2",
        "`budget/lib/pages/addTransactionPage.dart`",
        "- Support horizontal swipe gesture to step between dates in Add Transaction",
        ["v6.0.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Add Bi-weekly and quarterly repeat options to BudgetReoccurence",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 2",
        "`budget/lib/database/tables.dart:42` (`BudgetReoccurence`)",
        "- Extend `BudgetReoccurence` enum with `biweekly` and `quarterly`, run Drift codegen/migration, and update UI",
        ["v6.0.0", "phase-2", "database"],
    ),
    issue(
        "[v6.0.0] Add Excluded from totals filter",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/transactionFilters.dart`",
        "- Add filter option for transactions excluded from totals",
        ["v6.0.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Support advanced search operators (\"and\", \"&&\", \"or\", \"||\")",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/transactionFilters.dart`",
        "- Parse and evaluate boolean search operators (`and`/`&&`, `or`/`||`) in transaction search",
        ["v6.0.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Sort transactions in Search & monthly list",
        "v6.0.0 / v6.5.0 (#7, #6)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/transactionsSearchPage.dart`, `budget/lib/pages/transactionsListPage.dart`",
        "- Add sort order controls (date, amount, etc.) to Search and monthly transaction lists",
        ["v6.0.0", "v6.5.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Bulk edit include/exclude & note on selected transactions",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 2",
        "`budget/lib/widgets/selectedTransactionsAppBar.dart`",
        "- Add bulk edit actions for `income`/include-exclude and `note` in `SelectedTransactionsAppBar`",
        ["v6.0.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Evaluate partial calculation & copy/paste calculations in amount popup",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 1",
        "`budget/lib/widgets/selectAmount.dart`",
        "- Evaluate partial expressions and support copying/pasting full calculations in `SelectAmount`",
        ["v6.0.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Add dedicated Balance Transfer & Correct Total Balance pages",
        "v6.0.0 / v6.5.0 / v6.7.2 (#7, #6, #17)",
        "Missing",
        "Phase 2",
        "Upstream `pages/transferBalancePage.dart`, `pages/correctTotalBalancePage.dart`",
        "- Implement `TransferBalancePage` and `CorrectTotalBalancePage` replacing legacy popups",
        ["v6.0.0", "v6.5.0", "v6.7.2", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Implement Pages Framework & Page Info section",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 2",
        "`budget/lib/widgets/framework/pageFramework.dart`",
        "- Add `PageInfo` section and framework support across pages",
        ["v6.0.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Add Subscription page graph visual",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 2",
        "`budget/lib/pages/subscriptionsPage.dart`",
        "- Add visual spending graph to `SubscriptionsPage`",
        ["v6.0.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Add new progress bar style & goal percentage pill style",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 2",
        "`budget/lib/widgets/budgetContainer.dart`, `budget/lib/pages/objectivePage.dart`",
        "- Implement updated progress bar style and goal percentage pill style",
        ["v6.0.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Add Custom currency number format (symbol/code)",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 1",
        "`budget/lib/struct/currencyFunctions.dart`, `budget/lib/pages/settingsPage.dart`",
        "- Allow choosing currency symbol vs ISO code in custom number format settings",
        ["v6.0.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Account filter for all-transaction budgets (walletPks)",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 2",
        "`budget/lib/pages/addBudgetPage.dart`, `budget/lib/pages/budgetPage.dart`, `budget/lib/database/tables.dart`",
        "- Support `walletPks` account filtering on all-transaction budgets",
        ["v6.0.0", "phase-2", "database", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Ability to archive accounts (Wallets.archived)",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 2",
        "`budget/lib/database/tables.dart`, `budget/lib/pages/editWalletsPage.dart`, `budget/lib/pages/addWalletPage.dart`",
        "- Add `archived` column to `Wallets` table with migration and archive/unarchive UI",
        ["v6.0.0", "phase-2", "database", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Budget spending limit total type & sorting transactions",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 2",
        "`budget/lib/pages/addBudgetPage.dart`, `budget/lib/pages/budgetPage.dart`, `budget/lib/pages/editBudgetLimitsPage.dart`",
        "- Support spending limit total type and transaction sorting in budget views",
        ["v6.0.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Custom exchange rate on transfer",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 2",
        "`budget/lib/pages/addTransactionPage.dart`",
        "- Allow entering a custom exchange rate when creating/editing a multi-currency transfer",
        ["v6.0.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Transactions monthly list custom total header",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 2",
        "`budget/lib/pages/transactionsListPage.dart`",
        "- Add customizable total header to the monthly transactions list",
        ["v6.0.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Add dedicated Calendar page (daily/monthly totals, filters, search, quick-add, net/day toggle)",
        "v5.3.5 / v6.0.0 / v6.7.2 (#7, #17)",
        "Missing",
        "Phase 3",
        "Upstream `pages/calendarPage.dart` (`CalendarPage`, `CalendarPageState`)",
        "- Implement full `CalendarPage` with daily/monthly totals, filters, search, net/day toggle, and quick-add on selected date",
        ["v5.3.5", "v6.0.0", "v6.7.2", "phase-3", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Custom filters for monthly total banners",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 2",
        "`budget/lib/pages/transactionsListPage.dart`",
        "- Allow configuring custom filters for monthly total summary banners",
        ["v6.0.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Long-pressing heatmap opens All Spending page",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/homePage/homePageHeatmap.dart`",
        "- Open `WalletDetailsPage` (All Spending) with date filter on heatmap long-press",
        ["v6.0.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Primary account behavior setting",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 1",
        "`budget/lib/struct/defaultPreferences.dart`, `budget/lib/pages/settingsPage.dart`",
        "- Add primary account behavior setting in Settings",
        ["v6.0.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.0.0] CSV import upgrades: discard warning, preview column selection, Google Drive import, semicolon auto-detect",
        "v6.0.0 (#7)",
        "Missing",
        "Phase 3",
        "`budget/lib/widgets/importCSV.dart`",
        "- Add discard changes warning, interactive preview column selection, semicolon auto-detection, and Google Drive CSV import",
        ["v6.0.0", "phase-3", "sync", "ui-ux"],
    ),
    issue(
        "[v6.0.0] New Budget/Accounts/Income-Expense/Net Worth Android widgets with Material theme",
        "v6.0.0 / v6.5.0 / v6.7.0 / v6.7.2 (#7, #6, #17)",
        "Missing",
        "Phase 4",
        "`budget/android/app/src/main/kotlin/com/example/budget/` (`NetWorthWideWidgetProvider`, `AccountsListWidgetProvider`, `BudgetWidgetProvider`, `BudgetSquareCompactWidgetProvider`, `IncomeExpenseWidgetProvider`, `ShortcutsWidgetProvider`)",
        "- Implement the 6 new Android AppWidgetProviders and XML layouts with Material theming",
        ["v6.0.0", "v6.5.0", "v6.7.0", "v6.7.2", "phase-4", "android-only", "ui-ux"],
    ),
    issue(
        "[v6.0.0] Experimental features section & App Automation (Cashew Intelligence)",
        "v6.0.0 / v6.5.0 / v6.7.2 (#7, #6, #17)",
        "Missing (Blocked/External)",
        "Phase 4",
        "Upstream `pages/experimentalFeaturesPage.dart`, `package:budget/nextGen/*`, `assets/icons/intelligence/*`",
        "- Add Experimental Features settings page\n"
        "- Cashew Intelligence (Gemini / Apple Intelligence) blocked on external API keys, LLM provider, and privacy review",
        ["v6.0.0", "v6.5.0", "v6.7.2", "phase-4", "blocked-external"],
    ),

    # =========================================================================
    # CHANGELOG v6.5.0 (Partial & Missing — distinct items from #6)
    # =========================================================================
    issue(
        "[v6.5.0] Force update all home screen widgets on general settings changes",
        "v6.5.0 (#6)",
        "Partial",
        "Phase 4",
        "`budget/lib/widgets/util/checkWidgetLaunch.dart:113-161` (`updateWidgetColorsAndText`)",
        "- Trigger widget updates on font, icon style, contrast, and all widget provider changes",
        ["v6.5.0", "phase-4", "android-only", "status:partial"],
    ),
    issue(
        "[v6.5.0] Bill Splitter UI layout polish",
        "v6.5.0 (#6)",
        "Partial",
        "Phase 1",
        "`budget/lib/pages/billSplitter.dart:118,551-558`",
        "- Apply 6.5.0 UI layout polish to `BillSplitter`",
        ["v6.5.0", "phase-1", "ui-ux", "status:partial"],
    ),
    issue(
        "[v6.5.0] Force delete all data and sync state on Preview Demo exit",
        "v6.5.0 (#6)",
        "Partial",
        "Phase 1",
        "`budget/lib/database/generatePreviewData.dart:18,844,920` (`deletePreviewData`)",
        "- Ensure exiting preview demo wipes all preview data and transient sync/app state",
        ["v6.5.0", "phase-1", "sync", "status:partial"],
    ),
    issue(
        "[v6.5.0] Home page performance improvements & VisibilityDetector unloading",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 3",
        "`budget/lib/widgets/transactionEntry/transactionEntry.dart:742-744`",
        "- Restore/implement `VisibilityDetector` unloading and home page scroll performance improvements",
        ["v6.5.0", "phase-3", "performance"],
    ),
    issue(
        "[v6.5.0] Optimize open/close navigation animations in pageFramework",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 2",
        "`budget/lib/widgets/framework/pageFramework.dart`",
        "- Optimize route open/close transitions for smoother frame times",
        ["v6.5.0", "phase-2", "performance", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Subcategory selection in TransferBalancePopup & CorrectBalancePopup",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/addWalletPage.dart` (`TransferBalancePopup`, `CorrectBalancePopup`)",
        "- Allow selecting subcategories in transfer and balance correction popups",
        ["v6.5.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Default initial landscape tab to first enabled tab",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/widgets/navigationFramework.dart:382-388`",
        "- Replace hardcoded `: 0` with the first enabled navigation tab when `widthSideNavigationBar > 0`",
        ["v6.5.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Fix transaction entry type selection popup row layout",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/addTransactionPage.dart`",
        "- Fix row alignment and spacing in transaction entry type selection popup",
        ["v6.5.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Fix back button behavior before exiting app (first enabled tab)",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/widgets/navigationFramework.dart:241-250` (`HandleWillPopScope`)",
        "- Navigate to first enabled tab instead of hardcoded `0` before exiting app",
        ["v6.5.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Add transaction prompts: prompt subcategory if main set / skip main if set",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 2",
        "`budget/lib/pages/addTransactionPage.dart:3862` (`selectCategorySequence`)",
        "- Prompt subcategory when main category is already set, and skip main category prompt when set",
        ["v6.5.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Category icons in change transfer transactions popup & category/subcategory popup height reset",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/addWalletPage.dart`, `budget/lib/widgets/selectCategory.dart`",
        "- Show category icons in change transfer transactions popup and reset popup height between category/subcategory steps",
        ["v6.5.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Keyboard autofocus Android, amount text input validation & bottom sheet resizing",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 4",
        "`budget/lib/widgets/selectAmount.dart`, `budget/lib/widgets/openBottomSheet.dart`",
        "- Fix Android keyboard autofocus, amount text input validation, and bottom sheet resizing/positioning",
        ["v6.5.0", "phase-4", "android-only", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Fix exchange rate opacity on transfer",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/addWalletPage.dart`",
        "- Fix exchange rate text/icon opacity on transfer UI",
        ["v6.5.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Add home screen widget configuration guide",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 4",
        "`budget/lib/widgets/util/checkWidgetLaunch.dart`",
        "- Add in-app guide for configuring Android home screen widgets",
        ["v6.5.0", "phase-4", "android-only", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Wire 100% check mark icon in ObjectivePercentTag",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/widgets/transactionEntry/transactionEntryTag.dart:235-263` (`ObjectivePercentTag`, `showObjectivePercentageCheck`)",
        "- Use `showObjectivePercentageCheck` to display check mark icon when loan/goal reaches 100%",
        ["v6.5.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Default naming scheme for partial one-time loan payment & auto switch loan tabs",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/creditDebtTransactionsPage.dart`",
        "- Add default naming scheme for partial one-time loan payments and auto-switch loan tabs",
        ["v6.5.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Fix archived subcategories edit status in addCategoryPage",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 2",
        "`budget/lib/pages/addCategoryPage.dart`",
        "- Fix edit status handling for archived subcategories",
        ["v6.5.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Homepage upcoming section filters (\"future days\" vs \"previous days\")",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/homePage/homePageUpcomingTransactions.dart`",
        "- Support separate \"future days\" vs \"previous days\" filters in Home upcoming transactions section",
        ["v6.5.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Fix line graph side labels overlapping & home page spending graph starting value",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/homePage/homePageLineGraph.dart`",
        "- Prevent side label overlap and fix home page spending graph starting value",
        ["v6.5.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Fix grouped transfers & decimal rounding discrepancies",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 2",
        "`budget/lib/widgets/transactionEntry/transactionEntry.dart`",
        "- Fix decimal rounding discrepancies in grouped transfers",
        ["v6.5.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Fix onboarding hints timing & importing/sorting long-term loans default selection",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 2",
        "`budget/lib/pages/onBoardingPage.dart`, `budget/lib/pages/objectivesListPage.dart`",
        "- Fix onboarding hints trigger timing and default selection when importing/sorting long-term loans",
        ["v6.5.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Fix subcategory selection contrast & chip contrast; Edit budget page scroll",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/editBudgetPage.dart`, `budget/lib/widgets/selectCategory.dart`",
        "- Improve subcategory/chip contrast and fix `EditBudgetPage` scrolling",
        ["v6.5.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Fix default font sizing, scaled text span, popup text centering & currency selector layout",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/widgets/textWidgets.dart`, `budget/lib/widgets/framework/popupFramework.dart`",
        "- Fix default font sizing, scaled text spans, popup text centering, and currency selector layout",
        ["v6.5.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Default selected account in transfer from edit account",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/editWalletsPage.dart:189`",
        "- Re-enable transfer entry in `EditWalletsPage` and pre-select the edited account",
        ["v6.5.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Reschedule upcoming notifications after settings update",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/widgets/notificationsSettings.dart:395`",
        "- Reschedule upcoming notifications immediately when notification settings change",
        ["v6.5.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Remove note tooltip timeout & fix padding; transaction entry animations background",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/widgets/transactionEntry/transactionEntryNote.dart:52-54`",
        "- Remove `showDuration: 10000ms/100ms` timeout, fix tooltip padding, and fix entry animation background",
        ["v6.5.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Auto payment setting info in TransactionTypeInfoEntry",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/addTransactionPage.dart:3585` (`TransactionTypeInfoEntry`)",
        "- Show auto-payment setting details inside `TransactionTypeInfoEntry`",
        ["v6.5.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Fix contrast of colors & flashing transaction background",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/colors.dart`, `budget/lib/widgets/transactionEntry/transactionEntry.dart`",
        "- Fix color contrast and flashing background on newly added/highlighted transactions",
        ["v6.5.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Check automatic backup date on app resume (onAppResume.dart)",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 2",
        "`budget/lib/widgets/util/onAppResume.dart`",
        "- Check last backup date on app resume and trigger automatic backup if due",
        ["v6.5.0", "phase-2", "sync"],
    ),
    issue(
        "[v6.5.0] Auto-apply filters to All Spending Summary from total amounts banner",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/walletDetailsPage.dart:155-165`",
        "- Ensure `allSpendingSetFiltersString` is applied even when `initialSearchFilters != null`",
        ["v6.5.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.5.0] Bottom padding safe area, remove bottom corner radius & tertiary color on bottom buttons; Preview demo banner spacing",
        "v6.5.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/widgets/button.dart:131-134`, `budget/lib/widgets/navigationFramework.dart`",
        "- Add `removeBottomBorderRadius` / tertiary color options on `Button`, fix safe area padding, and fix preview demo banner spacing",
        ["v6.5.0", "phase-1", "ui-ux"],
    ),

    # =========================================================================
    # CHANGELOG v6.6.0 (Partial 1 + Missing 10)
    # =========================================================================
    issue(
        "[v6.6.0] Filter changelog to display only major/minor versions",
        "v6.6.0 (#6)",
        "Partial",
        "Phase 1",
        "`budget/lib/widgets/showChangelog.dart:2452-2593` (`showChangelog`, `getChangelogPointsWidgets`)",
        "- Filter out patch versions consistently regardless of locale / `majorChangesOnly`",
        ["v6.6.0", "phase-1", "ui-ux", "status:partial"],
    ),
    issue(
        "[v6.6.0] Home screen page layout & resizing (Android)",
        "v6.6.0 (#6)",
        "Missing",
        "Phase 4",
        "`budget/lib/pages/homePage/homePage.dart`",
        "- Support Android home screen widget resizing and layout updates",
        ["v6.6.0", "phase-4", "android-only", "ui-ux"],
    ),
    issue(
        "[v6.6.0] Add TransactionTypeInfoEntry popup in addTransactionPage",
        "v6.6.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/addTransactionPage.dart` (`TransactionTypeInfoEntry`)",
        "- Add interactive info popup explaining transaction types",
        ["v6.6.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.6.0] Fix long-term loan/installment info spacing",
        "v6.6.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/homePage/homePageObjectives.dart`, `budget/lib/pages/homePage/homePageCreditDebts.dart`",
        "- Fix spacing in long-term loan and installment info cards",
        ["v6.6.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.6.0] Fix statistic totals when including income in spending budget or expense in savings budget",
        "v6.6.0 (#6)",
        "Missing",
        "Phase 3",
        "`budget/lib/pages/budgetPage.dart`, `budget/lib/database/tables.dart`",
        "- Correctly compute budget statistic totals when mixed income/expense transactions are included",
        ["v6.6.0", "phase-3", "database", "ui-ux"],
    ),
    issue(
        "[v6.6.0] Export selected transaction references with app links",
        "v6.6.0 (#6)",
        "Missing",
        "Phase 2",
        "`budget/lib/widgets/util/appLinks.dart`, `budget/lib/widgets/selectedTransactionsAppBar.dart`",
        "- Add outbound app-link export for selected transactions",
        ["v6.6.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.6.0] Restore AppSettings on first sync/login",
        "v6.6.0 (#6)",
        "Missing",
        "Phase 3",
        "`budget/lib/struct/syncClient.dart`",
        "- Sync and restore `AppSettings` on first login/sync",
        ["v6.6.0", "phase-3", "sync"],
    ),
    issue(
        "[v6.6.0] Message parsing automation template save changes & preview/debug view",
        "v6.6.0 (#6)",
        "Missing",
        "Phase 2",
        "`budget/lib/pages/autoTransactionsPageEmail.dart`, `budget/lib/pages/addEmailTemplate.dart`",
        "- Save template edits reliably and add preview/debug view for message parsing templates",
        ["v6.6.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.6.0] Skip setting time when bulk editing date of selected transactions",
        "v6.6.0 (#6)",
        "Missing",
        "Phase 2",
        "`budget/lib/widgets/selectedTransactionsAppBar.dart`",
        "- Add bulk date edit that preserves each transaction's existing time-of-day",
        ["v6.6.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.6.0] Ordering of categories in category spending/saving goals",
        "v6.6.0 (#6)",
        "Missing",
        "Phase 3",
        "`budget/lib/pages/addBudgetPage.dart`, `budget/lib/pages/editBudgetLimitsPage.dart`",
        "- Support custom ordering of categories in spending/saving goal limits",
        ["v6.6.0", "phase-3", "ui-ux"],
    ),
    issue(
        "[v6.6.0] Fix full screen sidebar navigation bar/button position",
        "v6.6.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/widgets/navigationSidebar.dart`, `budget/lib/widgets/framework/pageFramework.dart`",
        "- Fix sidebar navigation bar and action button positioning in full-screen/landscape mode",
        ["v6.6.0", "phase-1", "ui-ux"],
    ),

    # =========================================================================
    # CHANGELOG v6.7.0 (Partial 2 + Missing)
    # =========================================================================
    issue(
        "[v6.7.0] Update custom HEX color selection UI",
        "v6.7.0 (#6)",
        "Partial",
        "Phase 1",
        "`budget/lib/widgets/selectColor.dart:559-646` (`HexColorPicker`), `budget/lib/colors.dart:251-272`",
        "- Apply 6.7.0 HEX color selection UI improvements",
        ["v6.7.0", "phase-1", "ui-ux", "status:partial"],
    ),
    issue(
        "[v6.7.0] Wire discardChangesPopup when editing associated titles",
        "v6.7.0 (#6)",
        "Partial",
        "Phase 1",
        "`budget/lib/pages/addAssociatedTitlePage.dart`, `budget/lib/pages/editAssociatedTitlesPage.dart`, `budget/lib/widgets/openPopup.dart:517`",
        "- Wire `discardChangesPopup` into `AddAssociatedTitlePage` and `EditAssociatedTitlesPage`",
        ["v6.7.0", "phase-1", "ui-ux", "status:partial"],
    ),
    issue(
        "[v6.7.0] Generic page structure & app bar/overscroll consistency in pageFramework",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 2",
        "`budget/lib/widgets/framework/pageFramework.dart`",
        "- Standardize app bar and overscroll behavior across pages",
        ["v6.7.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Fix popup button/content layout in popupFramework",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/widgets/framework/popupFramework.dart`",
        "- Fix button and content spacing/alignment in `PopupFramework`",
        ["v6.7.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Add \"Do not skip\" / \"pay\" options in upcoming transaction popup",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/struct/upcomingTransactionsFunctions.dart`",
        "- Provide explicit \"Do not skip\" and \"Pay\" actions in upcoming transaction popup",
        ["v6.7.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Fix skipped transactions contributing toward upcoming percentage",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/struct/upcomingTransactionsFunctions.dart`",
        "- Exclude skipped transactions from upcoming percentage calculations",
        ["v6.7.0", "phase-1", "database", "ui-ux"],
    ),
    issue(
        "[v6.7.0] \"Added only\" custom time period budgets line graph & date ranges",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 3",
        "`budget/lib/pages/addBudgetPage.dart`, `budget/lib/pages/budgetPage.dart`",
        "- Support \"added only\" custom time period budgets with line graph and date ranges",
        ["v6.7.0", "phase-3", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Spending per day and total day range for custom budget period",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 3",
        "`budget/lib/pages/budgetPage.dart`",
        "- Display spending per day and total day range for custom budget periods",
        ["v6.7.0", "phase-3", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Hierarchical visual representation of category to subcategories in budgets",
        "v6.7.0 / v6.7.2 (#6, #17)",
        "Missing",
        "Phase 3",
        "`budget/lib/pages/budgetPage.dart:188,421`, upstream `widgets/categoryHierarchy.dart`",
        "- Replace TODOs in `budgetPage.dart` with hierarchical category-to-subcategory tree visualization",
        ["v6.7.0", "v6.7.2", "phase-3", "ui-ux"],
    ),
    issue(
        "[v6.7.0] \"All categories\" spending/saving goal banner totals & income/expense category entry colors",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 3",
        "`budget/lib/pages/budgetPage.dart`",
        "- Fix \"all categories\" goal banner totals and income/expense category entry value colors",
        ["v6.7.0", "phase-3", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Ensure overlay hints trigger only once",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/onBoardingPage.dart`",
        "- Persist hint-shown flags so overlay hints never re-trigger after dismissal",
        ["v6.7.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Improve sidebar collapse/expand performance & landscape floating app bar",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 2",
        "`budget/lib/widgets/navigationSidebar.dart`",
        "- Smooth sidebar collapse/expand animations and fix landscape/full-screen floating app bar",
        ["v6.7.0", "phase-2", "performance", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Direct edit flow when duplicating a transaction",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/addTransactionPage.dart:1627-1640`",
        "- Open the newly duplicated transaction directly for editing",
        ["v6.7.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Handle irregular spaces & configuration containers in message parser",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 2",
        "`budget/lib/pages/autoTransactionsPageEmail.dart:1101-1105`, `budget/lib/pages/addEmailTemplate.dart`",
        "- Normalize irregular whitespace in message parser and polish configuration containers",
        ["v6.7.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Show resulting account amount on transfer page",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/addWalletPage.dart:1022` (`TransferBalancePopup`)",
        "- Display resulting account balance preview before confirming a transfer",
        ["v6.7.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Option to show currency totals on account list page & account total row layout",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 2",
        "`budget/lib/pages/accountsPage.dart`, `budget/lib/pages/homePage/homePageWalletList.dart`",
        "- Add toggle for currency totals on account list page and update account total row layout",
        ["v6.7.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Fix decimal places for total balance on web",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/homePage/homePageNetWorth.dart`, `budget/lib/struct/currencyFunctions.dart`",
        "- Ensure total balance respects configured decimal places on Flutter Web",
        ["v6.7.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Numpad input/focus/navigation & bottom sheet keyboard focus",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/widgets/selectAmount.dart`, `budget/lib/widgets/openBottomSheet.dart`",
        "- Fix numpad focus/keyboard navigation and bottom sheet keyboard focus handling",
        ["v6.7.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Improve All Spending Summary background performance",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 3",
        "`budget/lib/pages/walletDetailsPage.dart`",
        "- Offload heavy All Spending Summary computations and reduce rebuild cost",
        ["v6.7.0", "phase-3", "performance"],
    ),
    issue(
        "[v6.7.0] Scroll to top on same-page sidebar navigation",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/widgets/navigationSidebar.dart:588-592` (compare `bottomNavBar.dart:46-62`)",
        "- Call `scrollToTop()` when tapping the active page in `NavigationSidebar`",
        ["v6.7.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Fix multi-select popup in landscape/full screen",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/widgets/selectedTransactionsAppBar.dart`",
        "- Fix positioning and layout of multi-select actions popup on wide/landscape screens",
        ["v6.7.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Support category order editing in add transaction prompt order",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 2",
        "`budget/lib/pages/addTransactionPage.dart`",
        "- Allow reordering category prompt step within custom add-transaction prompt order",
        ["v6.7.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Fix visual glitch when long-pressing date/time",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/addTransactionPage.dart`",
        "- Eliminate visual glitch on long-pressing date/time selector",
        ["v6.7.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Disable keyboard shortcuts when EditableText has focus",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/struct/keyboardIntents.dart:6-48`",
        "- Guard global keyboard shortcuts so they do not fire while typing in an `EditableText`",
        ["v6.7.0", "phase-1", "windows", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Export local link for transactions on web & repetitive transactions",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 2",
        "`budget/lib/widgets/util/appLinks.dart`, `budget/lib/widgets/selectedTransactionsAppBar.dart`",
        "- Support exporting local transaction links on web and for repetitive transactions",
        ["v6.7.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Allow disabling \"About\" shortcut on More page",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 2",
        "`budget/lib/pages/settingsPage.dart:193-200` (`MorePages`, `AboutPage`)",
        "- Allow toggling/hiding the \"About\" shortcut on the More page",
        ["v6.7.0", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Fix dropdown menu gestures & highlight overlay",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/widgets/dropdownSelect.dart`",
        "- Fix tap/drag gestures and highlight overlay in `DropdownSelect`",
        ["v6.7.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Persist pinned account filter across restarts on monthly transaction page",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/transactionsListPage.dart`",
        "- Save and restore pinned account filter on the monthly transaction page across app restarts",
        ["v6.7.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Fix edit budget page layout in full screen & auto-expand filters",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/pages/editBudgetPage.dart`, `budget/lib/pages/addBudgetPage.dart`",
        "- Fix full-screen layout on `EditBudgetPage` and auto-expand active filters",
        ["v6.7.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Large screen layout improvements",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 2",
        "`budget/lib/widgets/util/fullPageDoubleColumnLayout.dart`, `budget/lib/pages/`",
        "- Apply 6.7.0 large-screen / tablet / desktop responsive layout improvements",
        ["v6.7.0", "phase-2", "windows", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Update currency symbols in currencyFunctions and currencies.json",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 1",
        "`budget/lib/struct/currencyFunctions.dart`, `budget/assets/static/currencies.json`",
        "- Sync updated currency symbols and metadata from upstream v6.7.0+",
        ["v6.7.0", "phase-1", "ui-ux"],
    ),
    issue(
        "[v6.7.0] Add external configuration export dialog & info",
        "v6.7.0 (#6)",
        "Missing",
        "Phase 2",
        "`budget/lib/pages/settingsPage.dart`, `budget/lib/widgets/exportDB.dart`",
        "- Add dialog and informational UI for exporting/importing external configurations",
        ["v6.7.0", "phase-2", "sync", "ui-ux"],
    ),

    # =========================================================================
    # UPSTREAM v6.7.2 .apkm GAPS (#17)
    # =========================================================================
    issue(
        "[v6.7.2] Bundle NotoSans-Regular-Currency-Symbols-Fallback.otf as Fallback font family",
        "v6.7.2 .apkm (#17)",
        "Missing",
        "Phase 2",
        "`budget/pubspec.yaml`, `budget/assets/fonts/`",
        "- Bundle `NotoSans-Regular-Currency-Symbols-Fallback.otf` and register `Fallback` font family in `pubspec.yaml`",
        ["v6.7.2", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.7.2] Bundle MaterialSymbolsOutlined/Rounded/Sharp fonts and material_symbols_icons",
        "v6.7.2 .apkm (#17)",
        "Missing",
        "Phase 2",
        "`budget/pubspec.yaml`, `budget/assets/fonts/`",
        "- Add `material_symbols_icons` dependency and Outlined/Rounded/Sharp font assets",
        ["v6.7.2", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.7.2] Sync 612 missing translation keys from v6.7.2 en.json (1,719 vs 1,182)",
        "v6.7.2 .apkm (#17)",
        "Missing",
        "Phase 2",
        "`budget/assets/translations/generated/en.json`",
        "- Add missing translation keys from v6.7.2 `en.json` as new features are implemented",
        ["v6.7.2", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.7.2] Add Tags feature (addTagPage.dart & editTagsPage.dart)",
        "v6.7.2 .apkm (#17)",
        "Missing",
        "Phase 2",
        "Upstream `pages/addTagPage.dart`, `pages/editTagsPage.dart`, `budget/lib/database/tables.dart`",
        "- Implement transaction tags schema and `AddTagPage` / `EditTagsPage` UI",
        ["v6.7.2", "phase-2", "database", "ui-ux"],
    ),
    issue(
        "[v6.7.2] Add homePageStackedBarGraph & budgetHistoryLineGraph widgets",
        "v6.7.2 .apkm (#17)",
        "Missing",
        "Phase 3",
        "Upstream `pages/homePage/homePageStackedBarGraph.dart`, `widgets/stackedBarGraph.dart`, `widgets/budgetHistoryLineGraph.dart`",
        "- Implement stacked bar graph home widget and budget history line graph",
        ["v6.7.2", "phase-3", "ui-ux"],
    ),
    issue(
        "[v6.7.2] Add packages/reel_text and assets/icons/fun/{party-hat,santa-hat,shining}.png",
        "v6.7.2 .apkm (#17)",
        "Missing",
        "Phase 2",
        "`budget/packages/`, `budget/assets/icons/fun/`",
        "- Add `reel_text` package and fun icon assets used by v6.7.2 UI",
        ["v6.7.2", "phase-2", "ui-ux"],
    ),
    issue(
        "[v6.7.2] Refactor database/ into schema_versions.dart, base/*, and queries/*",
        "v6.7.2 .apkm (#17)",
        "Missing",
        "Phase 3",
        "`budget/lib/database/tables.dart` -> `schema_versions.dart`, `base/*`, `queries/*`",
        "- Modularize monolithic `tables.dart` into `schema_versions.dart`, `base/*`, and `queries/*`",
        ["v6.7.2", "phase-3", "database"],
    ),
]


def fetch_existing_issues() -> dict[str, dict]:
    raw = run_gh([
        "issue", "list", "-R", REPO,
        "--state", "all", "--limit", "500",
        "--json", "number,title,url,state,labels",
    ])
    items = json.loads(raw) if raw else []
    return {item["title"]: item for item in items}


def write_index(items: list[dict]) -> None:
    items_sorted = sorted(items, key=lambda x: x["number"])
    open_count = sum(1 for x in items_sorted if x["state"] == "OPEN")
    closed_count = sum(1 for x in items_sorted if x["state"] == "CLOSED")
    lines = [
        "# Cashew GitHub Issues Tracking Index",
        "",
        f"**Repository:** `{REPO}`  ",
        f"**Total Issues:** {len(items_sorted)} (**Open:** {open_count}, **Closed:** {closed_count})",
        "",
        "| # | State | Title | Labels | URL |",
        "|---:|:---:|---|---|---|",
    ]
    for item in items_sorted:
        num = item["number"]
        state = item["state"]
        title = item["title"].replace("|", "\\|")
        labels = ", ".join(f"`{lbl['name']}`" for lbl in item.get("labels", []))
        url = item["url"]
        lines.append(f"| #{num} | {state} | {title} | {labels} | [{url}]({url}) |")
    lines.append("")
    INDEX_PATH.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Create or update Cashew GitHub tracking issues.")
    parser.add_argument(
        "--update-existing",
        action="store_true",
        help="Update existing issues' bodies (and add clean-room label to open issues) via gh issue edit.",
    )
    args_ns = parser.parse_args()

    existing = fetch_existing_issues()
    created = 0
    updated = 0
    closed = 0

    for item in ISSUES:
        title = item["title"]
        if title in existing:
            cur = existing[title]
            num_str = str(cur["number"])
            if args_ns.update_existing:
                edit_args = [
                    "issue", "edit", num_str, "-R", REPO,
                    "--body", item["body"],
                ]
                if cur["state"] == "OPEN":
                    existing_labels = {lbl["name"] for lbl in cur.get("labels", [])}
                    if "clean-room" not in existing_labels:
                        edit_args.extend(["--add-label", "clean-room"])
                run_gh(edit_args)
                updated += 1
                print(f"[UPDATE] #{num_str} ({cur['state']}): {title}", flush=True)
                time.sleep(0.45)
            else:
                print(f"[SKIP] #{num_str} ({cur['state']}): {title}", flush=True)

            if item["close_phase0"] and cur["state"] == "OPEN":
                run_gh([
                    "issue", "close", num_str, "-R", REPO,
                    "--comment", PHASE0_CLOSE_COMMENT,
                ])
                closed += 1
                time.sleep(0.45)
            continue

        args = [
            "issue", "create", "-R", REPO,
            "--title", title,
            "--body", item["body"],
        ]
        labels = list(item["labels"])
        if not item["close_phase0"] and "clean-room" not in labels:
            labels.append("clean-room")
        for lbl in labels:
            args.extend(["--label", lbl])

        url = run_gh(args)
        created += 1
        num = url.rstrip("/").split("/")[-1]
        print(f"[CREATE] #{num}: {title}", flush=True)
        time.sleep(0.5)

        if item["close_phase0"]:
            run_gh([
                "issue", "close", num, "-R", REPO,
                "--comment", PHASE0_CLOSE_COMMENT,
            ])
            closed += 1
            print(f"[CLOSE] #{num} (Phase 0)", flush=True)
            time.sleep(0.5)

    all_issues = list(fetch_existing_issues().values())
    write_index(all_issues)
    print(
        f"DONE: created={created}, updated={updated}, closed={closed}, total={len(all_issues)}",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
