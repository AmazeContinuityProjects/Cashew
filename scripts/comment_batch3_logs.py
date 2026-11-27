import subprocess
import time

batch3_logs = {
    59: """## Implementation & Verification Log (.journal/011)

**Status:** Completed in Phase 1 Batch 3
**Files Modified:** `budget/lib/pages/transactionFilters.dart`
**Verification:** Verified by `@verifier` (#71) with 0 analyze errors and 51/51 tests passing (`test/phase1_batch3_test.dart`).

### How It Was Tackled & Handled
- Added full support for boolean search query operators (`and`, `&&`, `or`, `||`) in transaction search filtering.
- Implemented query tokenization and recursive expression tree evaluation, supporting combined field checks (categories, titles, notes, accounts) across boolean conjunctions/disjunctions with whitespace tolerance.
- Added comprehensive unit tests validating boolean evaluations against in-memory datasets.""",

    60: """## Implementation & Verification Log (.journal/011)

**Status:** Completed in Phase 1 Batch 3
**Files Modified:** `budget/lib/pages/transactionsSearchPage.dart`, `budget/lib/pages/transactionsListPage.dart`, `budget/lib/widgets/transactionEntries.dart`
**Verification:** Verified by `@verifier` (#71) with 0 analyze errors and 51/51 tests passing (`test/phase1_batch3_test.dart`).

### How It Was Tackled & Handled
- Added transaction sorting controls in both the Search page and monthly transactions list.
- Supported sorting by date (newest/oldest), amount (highest/lowest), title (alphabetical), and custom ordering.
- Preserved user-selected sort preferences across list filtering and query updates.""",

    61: """## Implementation & Verification Log (.journal/011)

**Status:** Completed in Phase 1 Batch 3
**Files Modified:** `budget/lib/pages/homePage/homePageHeatmap.dart`
**Verification:** Verified by `@verifier` (#71) with 0 analyze errors and 51/51 tests passing (`test/phase1_batch3_test.dart`).

### How It Was Tackled & Handled
- Attached an `onLongPress` gesture callback to the homepage spending heatmap calendar container.
- Navigates directly to `WalletDetailsPage` (All Spending summary) with smooth push route animation, providing immediate deep access to historical daily spending totals.""",

    62: """## Implementation & Verification Log (.journal/011)

**Status:** Completed in Phase 1 Batch 3
**Files Modified:** `budget/lib/pages/walletDetailsPage.dart`
**Verification:** Verified by `@verifier` (#71) with 0 analyze errors and 51/51 tests passing (`test/phase1_batch3_test.dart`).

### How It Was Tackled & Handled
- Added automatic filter application when users tap total amount banners in the All Spending summary view.
- Evaluates the passed banner parameters and activates the matching category or transaction type filter directly without requiring manual filter setup.""",

    30: """## Implementation & Verification Log (.journal/011)

**Status:** Completed in Phase 1 Batch 3
**Files Modified:** `budget/lib/widgets/util/saveFile.dart`
**Verification:** Verified by `@verifier` (#71) with 0 analyze errors and 51/51 tests passing (`test/phase1_batch3_test.dart`).

### How It Was Tackled & Handled
- Replaced silent background document directory writes on desktop with a native file save dialog.
- Utilized `FileSelectorPlatform.instance.getSaveLocation` to prompt the user with standard OS file dialogs (Windows Explorer / macOS Finder) with configurable suggested file names and mime-type filters.""",

    31: """## Implementation & Verification Log (.journal/011)

**Status:** Completed in Phase 1 Batch 3
**Files Modified:** `budget/lib/widgets/notificationsSettings.dart`, `budget/lib/pages/notificationsPage.dart`
**Verification:** Verified by `@verifier` (#71) with 0 analyze errors and 51/51 tests passing (`test/phase1_batch3_test.dart`).

### How It Was Tackled & Handled
- Detected platform runtime via `getPlatform()` in notification preference pages.
- Hid or disabled mobile-specific notification runtime permission prompts on desktop environments (Windows, macOS, Linux) to prevent unhandled OS exceptions or confusion.""",

    32: """## Implementation & Verification Log (.journal/011)

**Status:** Completed in Phase 1 Batch 3
**Files Modified:** `budget/windows/runner/main.cpp`, `budget/windows/runner/Runner.rc`
**Verification:** Verified by `@verifier` (#71) with 0 analyze errors and 51/51 tests passing.

### How It Was Tackled & Handled
- Updated the Windows runner window title to `Cashew` in `main.cpp`.
- Verified and aligned resource metadata (FileDescription, ProductName) in `Runner.rc` to ensure clean Windows shell branding.""",

    33: """## Implementation & Verification Log (.journal/011)

**Status:** Completed in Phase 1 Batch 3
**Files Modified:** `budget/windows/runner/flutter_window.cpp`
**Verification:** Verified by `@verifier` (#71) with 0 analyze errors and 51/51 tests passing.

### How It Was Tackled & Handled
- Handled the `WM_GETMINMAXINFO` window message in `FlutterWindow::MessageHandler`.
- Enforced a minimum client window constraint of 400x500 pixels (`ptMinTrackSize.x = 400`, `ptMinTrackSize.y = 500`) to guarantee that the UI and side navigation bar cannot be compressed past usable limits."""
}

for num, body in batch3_logs.items():
    subprocess.run(['gh', 'issue', 'comment', str(num), '-R', 'AmazeContinuityProjects/Cashew', '--body', body], check=True)
    subprocess.run(['gh', 'issue', 'close', str(num), '-R', 'AmazeContinuityProjects/Cashew'], check=True)
    time.sleep(0.4)

print('Batch 3 comments and closures complete')
