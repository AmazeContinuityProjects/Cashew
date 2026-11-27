import subprocess
import time

batch4_logs = {
    63: """## Implementation & Verification Log (.journal/012)

**Status:** Completed in Phase 1 Batch 4
**Files Modified:** `budget/lib/pages/settingsPage.dart`, `budget/lib/struct/navBarIconsData.dart`
**Verification:** Verified by `@verifier` (#82) with 0 analyze errors and 49/49 tests passing (`test/phase1_batch4_test.dart`).

### How It Was Tackled & Handled
- Added dedicated navigation bar tab reordering and customization controls in Settings.
- Supported selecting active tabs, toggling tab visibility, and persisted the custom order across app sessions.
- Validated that the first enabled tab is correctly reflected on launch and back navigation.""",

    64: """## Implementation & Verification Log (.journal/012)

**Status:** Completed in Phase 1 Batch 4
**Files Modified:** `budget/lib/pages/settingsPage.dart`, `budget/lib/widgets/transactionEntry/transactionEntry.dart`, `budget/lib/struct/upcomingTransactionsFunctions.dart`
**Verification:** Verified by `@verifier` (#82) with 0 analyze errors and 49/49 tests passing (`test/phase1_batch4_test.dart`).

### How It Was Tackled & Handled
- Added a preference toggle in Settings: 'Prompt for upcoming transaction amount when paid' (`promptUpcomingAmount`).
- When enabled and marking an upcoming transaction as paid from the entry or notification, prompts the user with an amount input dialog pre-filled with the scheduled amount, allowing adjustments before final record creation.""",

    65: """## Implementation & Verification Log (.journal/012)

**Status:** Completed in Phase 1 Batch 4
**Files Modified:** `budget/lib/pages/settingsPage.dart`, `budget/lib/functions.dart`, `budget/lib/pages/transactionsListPage.dart`
**Verification:** Verified by `@verifier` (#82) with 0 analyze errors and 49/49 tests passing (`test/phase1_batch4_test.dart`).

### How It Was Tackled & Handled
- Added a 'Net total style' toggle (`netTotalsColorful`) in Settings.
- When enabled, formats positive and negative balance headers with thematic color highlights (green/red income/expense accents); when simple, uses clean standard text styles.""",

    66: """## Implementation & Verification Log (.journal/012)

**Status:** Completed in Phase 1 Batch 4
**Files Modified:** `budget/lib/pages/settingsPage.dart`, `budget/lib/struct/currencyFunctions.dart`
**Verification:** Verified by `@verifier` (#82) with 0 analyze errors and 49/49 tests passing (`test/phase1_batch4_test.dart`).

### How It Was Tackled & Handled
- Added setting to choose between displaying currency symbols (e.g. '$', '€', '₹') vs ISO currency codes (e.g. 'USD', 'EUR', 'INR').
- Updated formatCurrency helper utilities across the entire app to dynamically respect the symbol/code preference.""",

    67: """## Implementation & Verification Log (.journal/012)

**Status:** Completed in Phase 1 Batch 4
**Files Modified:** `budget/lib/pages/settingsPage.dart`, `budget/lib/functions.dart`
**Verification:** Verified by `@verifier` (#82) with 0 analyze errors and 49/49 tests passing (`test/phase1_batch4_test.dart`).

### How It Was Tackled & Handled
- Reworked number formatting settings to support custom decimal separators ('.' or ',') and thousand grouping separators (',', '.', space, or apostrophe).
- Ensured currency, percentage, and general quantity number formatters apply the chosen separators consistently.""",

    35: """## Implementation & Verification Log (.journal/012)

**Status:** Completed in Phase 1 Batch 4
**Files Modified:** `budget/windows/runner/flutter_window.cpp`, `budget/windows/runner/win32_window.h`
**Verification:** Verified by `@verifier` (#82) with 0 analyze errors and 49/49 tests passing.

### How It Was Tackled & Handled
- Intercepted `WM_SETTINGCHANGE` messages in `FlutterWindow::MessageHandler` checking for `ImmersiveColorSet`.
- Dynamically synchronized the Win32 window titlebar theme with the OS dark/light mode preference using DwmSetWindowAttribute.""",

    36: """## Implementation & Verification Log (.journal/012)

**Status:** Completed in Phase 1 Batch 4
**Files Modified:** `budget/lib/struct/keyboardIntents.dart`, `budget/lib/widgets/framework/pageFramework.dart`
**Verification:** Verified by `@verifier` (#82) with 0 analyze errors and 49/49 tests passing.

### How It Was Tackled & Handled
- Wired `CallbackShortcuts` inside `PageFramework` for desktop keyboard navigation.
- Handled Escape/Back navigation, numeric keypad input routing, and Delete key shortcuts for selected items when not focused on editable text fields.""",

    37: """## Implementation & Verification Log (.journal/012)

**Status:** Completed in Phase 1 Batch 4
**Files Modified:** `budget/lib/widgets/tappable.dart`, `budget/lib/widgets/transactionEntry/transactionEntry.dart`, `budget/lib/widgets/contextMenu.dart`
**Verification:** Verified by `@verifier` (#82) with 0 analyze errors and 49/49 tests passing.

### How It Was Tackled & Handled
- Added native secondary tap (`onSecondaryTap` / `onSecondaryTapUp`) handlers in `Tappable` and `TransactionEntry`.
- Spawns the transaction action context menu directly at the cursor coordinates on desktop right-click, matching the long-press touch interaction on mobile."""
}

for num, body in batch4_logs.items():
    subprocess.run(['gh', 'issue', 'comment', str(num), '-R', 'AmazeContinuityProjects/Cashew', '--body', body], check=True)
    subprocess.run(['gh', 'issue', 'close', str(num), '-R', 'AmazeContinuityProjects/Cashew'], check=True)
    time.sleep(0.4)

print('Batch 4 comments and closures complete')
