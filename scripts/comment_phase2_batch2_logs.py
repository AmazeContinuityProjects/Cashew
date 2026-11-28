import subprocess
import time

batch2_logs = {
    72: """## Implementation & Verification Log (.journal/014)

**Status:** Completed in Phase 2 Batch 2
**Files Created/Modified:** `budget/lib/pages/transferBalancePage.dart`, `budget/lib/pages/correctTotalBalancePage.dart`, `budget/lib/pages/editWalletsPage.dart`, `budget/lib/pages/walletDetailsPage.dart`
**Verification:** Verified by `@verifier` (#96) with 0 analyze errors and 72/72 tests passing (`test/phase2_batch2_test.dart`).

### How It Was Tackled & Handled
- Clean-room implemented dedicated full-page workflows for Balance Transfer (`TransferBalancePage`) and Correct Total Balance (`CorrectTotalBalancePage`).
- Supported source and destination wallet pickers, custom exchange rate overrides, live resulting balance previews, transfer note inputs, and date selection.
- Wired entry points cleanly from wallet detail pages, more options popups, and the home page wallet list.""",

    73: """## Implementation & Verification Log (.journal/014)

**Status:** Completed in Phase 2 Batch 2
**Files Modified:** `budget/lib/widgets/transactionEntry/transactionEntry.dart`, `budget/lib/pages/transactionsListPage.dart`, `budget/lib/struct/defaultPreferences.dart`, `budget/lib/pages/settingsPage.dart`
**Verification:** Verified by `@verifier` (#96) with 0 analyze errors and 72/72 tests passing (`test/phase2_batch2_test.dart`).

### How It Was Tackled & Handled
- Added `groupTransferTransactions` preference setting in Settings.
- When enabled, paired debit/credit transfer entries sharing the same `pairedTransactionFk` are grouped into a unified transfer row in transaction lists.
- Displays both source and destination account icons/names, transfer arrows, and unified tap actions to view or edit the paired transfer.""",

    74: """## Implementation & Verification Log (.journal/014)

**Status:** Completed in Phase 2 Batch 2
**Files Modified:** `budget/lib/pages/settingsPage.dart`, `budget/lib/struct/defaultPreferences.dart`, `budget/lib/widgets/transactionEntry/transactionEntry.dart`
**Verification:** Verified by `@verifier` (#96) with 0 analyze errors and 72/72 tests passing (`test/phase2_batch2_test.dart`).

### How It Was Tackled & Handled
- Graduated `nonCompactTransactions` from a debug-only flag into user Settings.
- Added visual layout preference options (Compact vs Expanded/Large transaction rows) under Appearance settings.
- In Expanded mode, provides larger typography, spacious category badge paddings, and secondary detail lines (account name and note preview).""",

    75: """## Implementation & Verification Log (.journal/014)

**Status:** Completed in Phase 2 Batch 2
**Files Created/Modified:** `budget/lib/widgets/reorderableEnabledDisabledSliverList.dart`, `budget/lib/pages/settingsPage.dart`, `budget/lib/struct/defaultPreferences.dart`
**Verification:** Verified by `@verifier` (#96) with 0 analyze errors and 72/72 tests passing (`test/phase2_batch2_test.dart`).

### How It Was Tackled & Handled
- Clean-room implemented `ReorderableEnabledDisabledSliverList` supporting drag-and-drop reordering, active/hidden item sections, and persistent ordering keys.
- Added 'Customize More Page' in Settings allowing users to reorder shortcut cards (FAQ, Splitter, Backup, Settings, All Transactions) and toggle their visibility.
- Added dedicated preference to hide/show the 'About App' shortcut card on the More page.""",

    76: """## Implementation & Verification Log (.journal/014)

**Status:** Completed in Phase 2 Batch 2
**Files Created/Modified:** `budget/lib/widgets/selectCategoryIconPack.dart`, `budget/lib/widgets/categoryIcon.dart`, `budget/lib/pages/editCategoriesPage.dart`, `budget/lib/struct/defaultPreferences.dart`
**Verification:** Verified by `@verifier` (#96) with 0 analyze errors and 72/72 tests passing (`test/phase2_batch2_test.dart`).

### How It Was Tackled & Handled
- Clean-room implemented `CategoryIconPackSelection` and category icon rendering architecture in `selectCategoryIconPack.dart`.
- Supported selectable icon packs (Material Outlined, Material Rounded, Material Sharp, and Default Cashew icons) and background shapes (circle, rounded rectangle, squircle).
- Integrated pack selection into `editCategoriesPage.dart` and ensured all category icon widgets across the app render using the active pack and shape.""",

    77: """## Implementation & Verification Log (.journal/014)

**Status:** Completed in Phase 2 Batch 2
**Files Modified:** `budget/lib/widgets/selectedTransactionsAppBar.dart`
**Verification:** Verified by `@verifier` (#96) with 0 analyze errors and 72/72 tests passing (`test/phase2_batch2_test.dart`).

### How It Was Tackled & Handled
- Added bulk editing actions in `SelectedTransactionsAppBar` when multi-selecting transactions:
  1. Bulk edit date with a clean date picker that updates the calendar date while preserving each transaction's original timestamp.
  2. Bulk edit note appending or replacing notes on all selected entries.
  3. Bulk toggle budget inclusion/exclusion (`skipPaid` / `skipBudget`).
- Executed database batch updates with UI toast confirmations and automatic selection clearing."""
}

for num, body in batch2_logs.items():
    subprocess.run(['gh', 'issue', 'comment', str(num), '-R', 'AmazeContinuityProjects/Cashew', '--body', body], check=True)
    subprocess.run(['gh', 'issue', 'close', str(num), '-R', 'AmazeContinuityProjects/Cashew'], check=True)
    time.sleep(0.4)

print('Phase 2 Batch 2 comments and closures complete')
