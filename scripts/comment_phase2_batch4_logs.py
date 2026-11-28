import subprocess
import time

batch4_logs = {
    83: """## Implementation & Verification Log (.journal/016)

**Status:** Completed in Phase 2 Batch 4
**Files Modified:** `budget/lib/widgets/framework/pageFramework.dart`
**Verification:** Verified by `@verifier` (#106) with 0 analyze errors and 94/94 tests passing (`test/phase2_batch4_test.dart`).

### How It Was Tackled & Handled
- Added the `PageInfo` widget and collapsible info header architecture inside `PageFramework`.
- Provides context-aware overview banners explaining page functionality with customizable icons, titles, descriptive body text, and optional action buttons.""",

    84: """## Implementation & Verification Log (.journal/016)

**Status:** Completed in Phase 2 Batch 4
**Files Modified:** `budget/lib/pages/subscriptionsPage.dart`
**Verification:** Verified by `@verifier` (#106) with 0 analyze errors and 94/94 tests passing (`test/phase2_batch4_test.dart`).

### How It Was Tackled & Handled
- Clean-room implemented `SubscriptionGraphVisual` in `subscriptionsPage.dart`.
- Renders projected recurring monthly subscription commitments using interactive bar curves, interactive date-point tooltips, and calculated annualized commitments.""",

    85: """## Implementation & Verification Log (.journal/016)

**Status:** Completed in Phase 2 Batch 4
**Files Modified:** `budget/lib/widgets/progressBar.dart`, `budget/lib/widgets/transactionEntry/transactionEntryTag.dart`
**Verification:** Verified by `@verifier` (#106) with 0 analyze errors and 94/94 tests passing (`test/phase2_batch4_test.dart`).

### How It Was Tackled & Handled
- Added `ProgressBarStyle.pill` to `ProgressBar` with percentage overlays and smooth animated progress fills.
- Updated `ObjectivePercentTag` and budget indicator tags to render matching rounded pill badges showing completion progress.""",

    86: """## Implementation & Verification Log (.journal/016)

**Status:** Completed in Phase 2 Batch 4
**Files Modified:** `budget/lib/pages/editBudgetPage.dart`, `budget/lib/database/tables.dart`
**Verification:** Verified by `@verifier` (#106) with 0 analyze errors and 94/94 tests passing (`test/phase2_batch4_test.dart`).

### How It Was Tackled & Handled
- Added account selection filtering (`walletFks`) to all-transaction budgets in `editBudgetPage.dart`.
- Allows creating budgets that track all transactions across a specific subset of wallets or accounts without requiring category restrictions.""",

    87: """## Implementation & Verification Log (.journal/016)

**Status:** Completed in Phase 2 Batch 4
**Files Modified:** `budget/lib/pages/editBudgetPage.dart`, `budget/lib/pages/budgetPage.dart`
**Verification:** Verified by `@verifier` (#106) with 0 analyze errors and 94/94 tests passing (`test/phase2_batch4_test.dart`).

### How It Was Tackled & Handled
- Added budget spending limit total type support (fixed total vs categorized total) in `editBudgetPage.dart`.
- Added transaction sorting controls (newest, highest amount, category alphabetical) within `budgetPage.dart` detail views."""
}

for num, body in batch4_logs.items():
    subprocess.run(['gh', 'issue', 'comment', str(num), '-R', 'AmazeContinuityProjects/Cashew', '--body', body], check=True)
    subprocess.run(['gh', 'issue', 'close', str(num), '-R', 'AmazeContinuityProjects/Cashew'], check=True)
    time.sleep(0.4)

print('Phase 2 Batch 4 comments and closures complete')
