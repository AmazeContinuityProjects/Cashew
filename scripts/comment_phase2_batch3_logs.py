import subprocess
import time

batch3_logs = {
    78: """## Implementation & Verification Log (.journal/015)

**Status:** Completed in Phase 2 Batch 3
**Files Created/Modified:** `budget/lib/pages/editAddTransactionOrderPage.dart`, `budget/lib/pages/addTransactionPage.dart`, `budget/lib/struct/defaultPreferences.dart`
**Verification:** Verified by `@verifier` (#101) with 0 analyze errors and 83/83 tests passing (`test/phase2_batch3_test.dart`).

### How It Was Tackled & Handled
- Clean-room implemented `EditAddTransactionOrderPage` allowing users to configure and reorder entry steps (Title, Amount, Category, Account, Date, Note).
- Persisted `promptsOrder` preference list in default settings.
- Wired step-by-step automatic progression in `AddTransactionPage` respecting user-defined prompt sequence.""",

    79: """## Implementation & Verification Log (.journal/015)

**Status:** Completed in Phase 2 Batch 3
**Files Modified:** `budget/lib/widgets/openBottomSheet.dart`, `budget/lib/pages/addTransactionPage.dart`
**Verification:** Verified by `@verifier` (#101) with 0 analyze errors and 83/83 tests passing (`test/phase2_batch3_test.dart`).

### How It Was Tackled & Handled
- Added adaptive bottom sheet presentation in `openBottomSheet.dart` for selection flows containing more than 3 options.
- Automatically presents a draggable modal bottom sheet with search filtering and compact list tiles when selecting categories or accounts with extensive choices.""",

    80: """## Implementation & Verification Log (.journal/015)

**Status:** Completed in Phase 2 Batch 3
**Files Modified:** `budget/lib/pages/addTransactionPage.dart`
**Verification:** Verified by `@verifier` (#101) with 0 analyze errors and 83/83 tests passing (`test/phase2_batch3_test.dart`).

### How It Was Tackled & Handled
- Attached horizontal swipe gesture recognition (`onHorizontalDragEnd`) to the date selection header in `AddTransactionPage`.
- Swiping left increments the active transaction date by one day; swiping right decrements the active date by one day with smooth visual feedback.""",

    81: """## Implementation & Verification Log (.journal/015)

**Status:** Completed in Phase 2 Batch 3
**Files Modified:** `budget/lib/widgets/util/appLinks.dart`, `budget/lib/widgets/selectedTransactionsAppBar.dart`, `budget/lib/pages/addTransactionPage.dart`
**Verification:** Verified by `@verifier` (#101) with 0 analyze errors and 83/83 tests passing (`test/phase2_batch3_test.dart`).

### How It Was Tackled & Handled
- Added App Links URI serialization (`cashew://transaction/...`) in `appLinks.dart` supporting individual transactions, repetitive recurring templates, and bulk selections.
- Added 'Export as App Link' action in `SelectedTransactionsAppBar` and transaction share menus, allowing easy sharing or backup of structured transaction definitions.""",

    82: """## Implementation & Verification Log (.journal/015)

**Status:** Completed in Phase 2 Batch 3
**Files Modified:** `budget/lib/pages/transferBalancePage.dart`, `budget/lib/pages/addWalletPage.dart`
**Verification:** Verified by `@verifier` (#101) with 0 analyze errors and 83/83 tests passing (`test/phase2_batch3_test.dart`).

### How It Was Tackled & Handled
- Added custom exchange rate input and override support in `TransferBalancePage` and `AddWalletPage`.
- Automatically fetches and displays the live system rate while allowing users to enter custom negotiated rates with dynamic real-time target balance recalculation."""
}

for num, body in batch3_logs.items():
    subprocess.run(['gh', 'issue', 'comment', str(num), '-R', 'AmazeContinuityProjects/Cashew', '--body', body], check=True)
    subprocess.run(['gh', 'issue', 'close', str(num), '-R', 'AmazeContinuityProjects/Cashew'], check=True)
    time.sleep(0.4)

print('Phase 2 Batch 3 comments and closures complete')
