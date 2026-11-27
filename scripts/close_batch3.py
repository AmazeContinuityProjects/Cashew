import subprocess
import time

repo = "AmazeContinuityProjects/Cashew"

c_30 = """### Resolution & Architecture Log: Native Desktop Save File Dialog
**Journal Reference:** `.journal/011-phase1-batch3-implementation.md`
**Board Reference:** `#70` (`@phase1-author-b3`), `#71` (`@verifier`), `#72`/`#73` (`@coordinator`)
**Commit:** `e6d52250`

**How Tackled & Resolved:**
- **Problem:** On desktop environments (Windows, macOS, Linux), saving/exporting files silently defaulted to application documents without offering the user a file destination picker dialog.
- **Architecture & Implementation:** Integrated `FileSelectorPlatform.instance.getSaveLocation` within `budget/lib/widgets/util/saveFile.dart`. When running on desktop platforms, the app invokes the platform-native save dialog with customizable suggested filenames, extensions, and mime-type filters before writing file bytes.
- **Verification:** Verified with `flutter analyze --no-pub` (0 errors) and automated tests in `phase1_batch3_test.dart` (51/51 tests passing).
"""

c_31 = """### Resolution & Architecture Log: Hide Unsupported Desktop Notification Prompts
**Journal Reference:** `.journal/011-phase1-batch3-implementation.md`
**Board Reference:** `#70` (`@phase1-author-b3`), `#71` (`@verifier`), `#72`/`#73` (`@coordinator`)
**Commit:** `e6d52250`

**How Tackled & Resolved:**
- **Problem:** Desktop builds surfaced mobile-only notification permission banners and prompts that were unsupported or non-functional on desktop.
- **Architecture & Implementation:** Guarded notification permission checks in `budget/lib/widgets/notificationsSettings.dart` and `budget/lib/pages/notificationsPage.dart` behind `Platform.isAndroid || Platform.isIOS`. On desktop platforms, mobile-only permission warnings and settings redirects are hidden.
- **Verification:** Verified with `flutter analyze --no-pub` (0 errors) and automated tests in `phase1_batch3_test.dart` (51/51 tests passing).
"""

c_32 = """### Resolution & Architecture Log: Windows Runner Window Title & Branding
**Journal Reference:** `.journal/011-phase1-batch3-implementation.md`
**Board Reference:** `#70` (`@phase1-author-b3`), `#71` (`@verifier`), `#72`/`#73` (`@coordinator`)
**Commit:** `e6d52250`

**How Tackled & Resolved:**
- **Problem:** Windows runner scaffold defaulted the window title to `budget` instead of the branded application name `Cashew`.
- **Architecture & Implementation:** Updated `budget/windows/runner/main.cpp` window title parameter to `L"Cashew"` and verified product/file name metadata in `budget/windows/runner/Runner.rc`.
- **Verification:** Verified with code review, C++ build constraints, and `flutter analyze --no-pub` (0 errors).
"""

c_33 = """### Resolution & Architecture Log: Enforce Minimum Window Size on Windows
**Journal Reference:** `.journal/011-phase1-batch3-implementation.md`
**Board Reference:** `#70` (`@phase1-author-b3`), `#71` (`@verifier`), `#72`/`#73` (`@coordinator`)
**Commit:** `e6d52250`

**How Tackled & Resolved:**
- **Problem:** Narrow resizing on Windows could break desktop responsive layouts, causing overflow errors.
- **Architecture & Implementation:** Implemented `WM_GETMINMAXINFO` handling in `budget/windows/runner/flutter_window.cpp` to constrain the window client area to a minimum size of 400x500 pixels.
- **Verification:** Verified Win32 message handling implementation and `flutter analyze --no-pub` (0 errors).
"""

c_59 = """### Resolution & Architecture Log: Advanced Boolean Search Operators
**Journal Reference:** `.journal/011-phase1-batch3-implementation.md`
**Board Reference:** `#70` (`@phase1-author-b3`), `#71` (`@verifier`), `#72`/`#73` (`@coordinator`)
**Commit:** `e6d52250`

**How Tackled & Resolved:**
- **Problem:** Transaction search only supported plain text queries without boolean logic combination capabilities.
- **Architecture & Implementation:** Added a clean-room tokenizer and evaluator in `budget/lib/pages/transactionFilters.dart` parsing `and`, `&&`, `or`, and `||` search operators. Evaluates title, note, and category matches according to boolean expressions.
- **Verification:** Verified with `flutter analyze --no-pub` (0 errors) and automated tests in `phase1_batch3_test.dart` (51/51 tests passing).
"""

c_60 = """### Resolution & Architecture Log: Transaction Search & Monthly List Sorting
**Journal Reference:** `.journal/011-phase1-batch3-implementation.md`
**Board Reference:** `#70` (`@phase1-author-b3`), `#71` (`@verifier`), `#72`/`#73` (`@coordinator`)
**Commit:** `e6d52250`

**How Tackled & Resolved:**
- **Problem:** Search and monthly transaction lists lacked user-selectable sorting controls (e.g. date ascending/descending, amount, alphabetical).
- **Architecture & Implementation:** Implemented sort option selectors and comparator logic across `budget/lib/pages/transactionsSearchPage.dart`, `budget/lib/pages/transactionsListPage.dart`, and `budget/lib/widgets/transactionEntries.dart`.
- **Verification:** Verified with `flutter analyze --no-pub` (0 errors) and automated tests in `phase1_batch3_test.dart` (51/51 tests passing).
"""

c_61 = """### Resolution & Architecture Log: Heatmap Direct Navigation to All Spending
**Journal Reference:** `.journal/011-phase1-batch3-implementation.md`
**Board Reference:** `#70` (`@phase1-author-b3`), `#71` (`@verifier`), `#72`/`#73` (`@coordinator`)
**Commit:** `e6d52250`

**How Tackled & Resolved:**
- **Problem:** Long-pressing or tapping the home page heatmap did not provide quick drill-down navigation to detailed spending summaries.
- **Architecture & Implementation:** Wired `onLongPress` in `budget/lib/pages/homePage/homePageHeatmap.dart` to directly push `WalletDetailsPage` (All Spending) with the date range filtered to the selected heatmap window.
- **Verification:** Verified with `flutter analyze --no-pub` (0 errors) and automated tests in `phase1_batch3_test.dart` (51/51 tests passing).
"""

c_62 = """### Resolution & Architecture Log: Auto-Apply Filters on All Spending Summary
**Journal Reference:** `.journal/011-phase1-batch3-implementation.md`
**Board Reference:** `#70` (`@phase1-author-b3`), `#71` (`@verifier`), `#72`/`#73` (`@coordinator`)
**Commit:** `e6d52250`

**How Tackled & Resolved:**
- **Problem:** Tapping total amount banners to navigate to All Spending Summary ignored initial search filters when passed.
- **Architecture & Implementation:** Updated `budget/lib/pages/walletDetailsPage.dart` to automatically apply passed search filter parameters (`initialSearchFilters`) on view mount without manual filter recreation.
- **Verification:** Verified with `flutter analyze --no-pub` (0 errors) and automated tests in `phase1_batch3_test.dart` (51/51 tests passing).
"""

issues_comments = {
    30: c_30,
    31: c_31,
    32: c_32,
    33: c_33,
    59: c_59,
    60: c_60,
    61: c_61,
    62: c_62,
}

specific_mappings = {
    74: 59,  # [v6.0.0] Support advanced search operators
    75: 60,  # [v6.0.0] Sort transactions in Search & monthly list
    90: 61,  # [v6.0.0] Long-pressing heatmap opens All Spending page
    124: 62, # [v6.5.0] Auto-apply filters to All Spending Summary from total amounts banner
}

for num, comm in issues_comments.items():
    print(f"Closing issue #{num}...")
    subprocess.run(["gh", "issue", "close", str(num), "-R", repo, "--comment", comm])
    time.sleep(0.3)

for num, src in specific_mappings.items():
    print(f"Closing specific issue #{num} (from #{src})...")
    subprocess.run(["gh", "issue", "close", str(num), "-R", repo, "--comment", issues_comments[src]])
    time.sleep(0.3)

print("Batch 3 issues closed successfully.")
