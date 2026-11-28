import subprocess
import time

batch1_logs = {
    68: """## Implementation & Verification Log (.journal/013)

**Status:** Completed in Phase 2 Batch 1
**Files Modified:** `budget/lib/database/tables.dart`, `budget/lib/database/tables.g.dart`, `budget/drift_schemas/drift_schema_v47.json`, `budget/lib/functions.dart`, `budget/lib/pages/addTransactionPage.dart`, `budget/lib/pages/addBudgetPage.dart`
**Verification:** Verified by `@verifier` (#90) with 0 analyze errors and 60/60 tests passing (`test/phase2_batch1_test.dart`).

### How It Was Tackled & Handled
- Extended the `BudgetReoccurence` enum with `biweekly` and `quarterly`.
- Bumped database schema version to 47 (`schemaVersionGlobal = 47`) and implemented clean Drift migration step `from46To47`.
- Regenerated Drift database code via build_runner and generated `drift_schema_v47.json`.
- Updated date recurrence calculation functions and UI frequency pickers to support bi-weekly and quarterly scheduling across budgets and recurring transactions.""",

    69: """## Implementation & Verification Log (.journal/013)

**Status:** Completed in Phase 2 Batch 1
**Files Modified:** `budget/lib/database/tables.dart`, `budget/lib/database/tables.g.dart`, `budget/lib/pages/editWalletsPage.dart`, `budget/lib/pages/homePage/homePageWalletList.dart`
**Verification:** Verified by `@verifier` (#90) with 0 analyze errors and 60/60 tests passing (`test/phase2_batch1_test.dart`).

### How It Was Tackled & Handled
- Added an `archived` boolean column (defaulting to `false`) to the `Wallets` table in Drift schema v47.
- Added wallet archiving and unarchiving actions in `editWalletsPage.dart`.
- Updated wallet query watchers (`watchAllWalletsWithDetails`) to support `hideArchived` and sorting archived wallets to the bottom.
- Filtered archived accounts out of standard home page wallet lists and account pickers while keeping historical balance records intact.""",

    70: """## Implementation & Verification Log (.journal/013)

**Status:** Completed in Phase 2 Batch 1
**Files Modified:** `budget/lib/database/tables.dart`, `budget/lib/database/tables.g.dart`, `budget/lib/widgets/transactionEntry/transactionEntry.dart`, `budget/lib/widgets/moreOptionsPopup.dart`, `budget/lib/widgets/selectedTransactionsAppBar.dart`
**Verification:** Verified by `@verifier` (#90) with 0 analyze errors and 60/60 tests passing (`test/phase2_batch1_test.dart`).

### How It Was Tackled & Handled
- Added a `pinned` boolean column (defaulting to `false`) to the `Transactions` table in Drift schema v47.
- Implemented `toggleTransactionPinned` in `FinanceDatabase`.
- Added pin/unpin toggles in single-transaction more options popups, selection app bars, and right-click desktop menus.
- Pinned transactions are surfaced with distinctive visual pin badges in transaction lists.""",

    71: """## Implementation & Verification Log (.journal/013)

**Status:** Completed in Phase 2 Batch 1
**Files Modified:** `budget/lib/database/tables.dart`, `budget/lib/database/tables.g.dart`, `budget/lib/pages/editCategoriesPage.dart`
**Verification:** Verified by `@verifier` (#90) with 0 analyze errors and 60/60 tests passing (`test/phase2_batch1_test.dart`).

### How It Was Tackled & Handled
- Added an `archived` boolean column (defaulting to `false`) to the `Categories` table in Drift schema v47.
- Added category archiving and unarchiving support in `editCategoriesPage.dart`.
- Wired clean-room behavior: when a category is unarchived, it automatically unpins itself (`archived: false, pinned: false`), resolving the changelog v5.3.5 requirement."""
}

for num, body in batch1_logs.items():
    subprocess.run(['gh', 'issue', 'comment', str(num), '-R', 'AmazeContinuityProjects/Cashew', '--body', body], check=True)
    subprocess.run(['gh', 'issue', 'close', str(num), '-R', 'AmazeContinuityProjects/Cashew'], check=True)
    time.sleep(0.4)

print('Phase 2 Batch 1 comments and closures complete')
