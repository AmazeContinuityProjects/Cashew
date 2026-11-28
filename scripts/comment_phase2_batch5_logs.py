import subprocess
import time

batch5_logs = {
    34: """## Implementation & Verification Log (.journal/017)

**Status:** Completed in Phase 2 Batch 5
**Files Modified:** `budget/windows/runner/main.cpp`, `budget/windows/runner/flutter_window.cpp`
**Verification:** Verified by `@verifier` (#111) with 0 analyze errors and 104/104 tests passing (`test/phase2_batch5_test.dart`).

### How It Was Tackled & Handled
- Implemented single-instance application detection in `main.cpp` using `FindWindow` targeting the unique Cashew window class.
- When an existing instance is detected, forwards command-line launch arguments / protocol URIs using `WM_COPYDATA` (APPLINK_MSG_ID) to the running window and brings it to the foreground with `SetForegroundWindow`, avoiding multiple duplicate process instances.""",

    88: """## Implementation & Verification Log (.journal/017)

**Status:** Completed in Phase 2 Batch 5
**Files Modified:** `budget/lib/pages/transactionsListPage.dart`
**Verification:** Verified by `@verifier` (#111) with 0 analyze errors and 104/104 tests passing (`test/phase2_batch5_test.dart`).

### How It Was Tackled & Handled
- Added custom filter controls and currency/account breakdown headers to the monthly transactions list view.
- Provides interactive summary banners at the top of each monthly list allowing immediate filtering by wallet, category, or transaction type with real-time recalculation of monthly net totals.""",

    89: """## Implementation & Verification Log (.journal/017)

**Status:** Completed in Phase 2 Batch 5
**Files Modified:** `budget/lib/pages/walletDetailsPage.dart`, `budget/lib/widgets/transactionsAmountBox.dart`
**Verification:** Verified by `@verifier` (#111) with 0 analyze errors and 104/104 tests passing (`test/phase2_batch5_test.dart`).

### How It Was Tackled & Handled
- Enhanced `walletDetailsPage.dart` (All Spending summary) to calculate and display average daily and monthly spending metrics.
- Added calculation and display for remaining repetitive transaction counts scheduled within the current spending period.""",

    91: """## Implementation & Verification Log (.journal/017)

**Status:** Completed in Phase 2 Batch 5
**Files Modified:** `budget/lib/pages/settingsPage.dart`, `budget/lib/struct/defaultPreferences.dart`
**Verification:** Verified by `@verifier` (#111) with 0 analyze errors and 104/104 tests passing (`test/phase2_batch5_test.dart`).

### How It Was Tackled & Handled
- Implemented shortcut management for the More/Profile page.
- Allowed disabling unused shortcuts while adding new dedicated shortcut cards for FAQ, All Transactions, Search, and Calendar navigation.""",

    92: """## Implementation & Verification Log (.journal/017)

**Status:** Completed in Phase 2 Batch 5
**Files Modified:** `budget/lib/widgets/importCSV.dart`, `budget/lib/widgets/tableEntry.dart`
**Verification:** Verified by `@verifier` (#111) with 0 analyze errors and 104/104 tests passing (`test/phase2_batch5_test.dart`).

### How It Was Tackled & Handled
- Added a discard changes confirmation dialog when backing out of an in-progress CSV import.
- Built an interactive CSV preview column selection interface allowing users to map arbitrary CSV headers to standard Cashew transaction fields (Date, Amount, Category, Account, Note) before importing."""
}

for num, body in batch5_logs.items():
    subprocess.run(['gh', 'issue', 'comment', str(num), '-R', 'AmazeContinuityProjects/Cashew', '--body', body], check=True)
    subprocess.run(['gh', 'issue', 'close', str(num), '-R', 'AmazeContinuityProjects/Cashew'], check=True)
    time.sleep(0.4)

print('Phase 2 Batch 5 comments and closures complete')
