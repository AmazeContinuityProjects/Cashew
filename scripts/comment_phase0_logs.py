import subprocess
import time

phase0_logs = {
    1: """## Implementation & Verification Log (.journal/001, 003, 005)

**Status:** Completed in Phase 0
**Files Modified:** `budget/lib/main.dart`
**Verification:** Verified by `@verifier` (#20) with 0 analyze errors and 12/12 tests passing.

### Details
Fixed `f74c0cad` regression in `SystemAnimationsWrapper` and `App.build`. Corrected `child!` to `widget.child`, resolved syntax/structural errors, and ensured OS `disableAnimationsOf` does not overwrite `appStateSettings["animationSpeed"]`.""",

    2: """## Implementation & Verification Log (.journal/001, 003, 005)

**Status:** Completed in Phase 0
**Files Modified:** `budget/lib/database/tables.dart`, `budget/lib/struct/upcomingTransactionsFunctions.dart`
**Verification:** Verified by `@verifier` (#20) with 0 analyze errors and 12/12 tests passing.

### Details
Fixed recurring transaction date drift via `addMonthsClamped(base, months)` ensuring clean end-of-month clamping across recurrence cycles.""",

    3: """## Implementation & Verification Log (.journal/001, 003, 005)

**Status:** Completed in Phase 0
**Files Modified:** `budget/lib/pages/addTransactionPage.dart`
**Verification:** Verified by `@verifier` (#20) with 0 analyze errors and 12/12 tests passing.

### Details
Guarded transaction duplication on save failure by checking `if (!result) return;` and ensuring fresh transaction primary keys (`lastSavedTransactionPk`).""",

    4: """## Implementation & Verification Log (.journal/001, 003, 005)

**Status:** Completed in Phase 0
**Files Modified:** `budget/lib/pages/addWalletPage.dart`
**Verification:** Verified by `@verifier` (#20) with 0 analyze errors and 12/12 tests passing.

### Details
Fixed double currency conversion on wallet transfer amounts by sequencing conversion logic cleanly after target wallet validation.""",

    5: """## Implementation & Verification Log (.journal/001, 003, 005)

**Status:** Completed in Phase 0
**Files Modified:** `budget/lib/pages/billSplitter.dart`
**Verification:** Verified by `@verifier` (#20) with 0 analyze errors and 12/12 tests passing.

### Details
Prevented state resets on rebuild in billSplitter by assigning stable per-row UUID keys at row creation.""",

    6: """## Implementation & Verification Log (.journal/001, 003, 005)

**Status:** Completed in Phase 0
**Files Modified:** `budget/lib/struct/currencyFunctions.dart`, `budget/lib/pages/exchangeRatesPage.dart`
**Verification:** Verified by `@verifier` (#20) with 0 analyze errors and 12/12 tests passing.

### Details
Fixed exchange rates silently going stale by properly tracking `exchangeRateFetchSuccess` and rebroadcasting updates on refresh.""",

    7: """## Implementation & Verification Log (.journal/001, 003, 005)

**Status:** Completed in Phase 0
**Files Modified:** `budget/lib/main.dart`
**Verification:** Verified by `@verifier` (#20) with 0 analyze errors and 12/12 tests passing.

### Details
Guarded Firebase initialization with platform check and try/catch to ensure clean desktop/Windows startup.""",

    8: """## Implementation & Verification Log (.journal/001, 003, 005)

**Status:** Completed in Phase 0
**Files Modified:** `budget/lib/main.dart`
**Verification:** Verified by `@verifier` (#20) with 0 analyze errors and 12/12 tests passing.

### Details
Guarded timezone initialization on desktop platforms and mapped Windows timezone identifiers to standard IANA timezone names.""",

    9: """## Implementation & Verification Log (.journal/001, 003, 005)

**Status:** Completed in Phase 0
**Files Modified:** `budget/lib/struct/initializeBiometrics.dart`
**Verification:** Verified by `@verifier` (#20) with 0 analyze errors and 12/12 tests passing.

### Details
Prevented biometrics authentication lockout on desktop by providing safe non-biometric authentication fallback when `authAvailable` is false.""",

    10: """## Implementation & Verification Log (.journal/001, 003, 005)

**Status:** Completed in Phase 0
**Files Modified:** `budget/lib/widgets/navigationFramework.dart`, `budget/lib/struct/quickActions.dart`, `budget/lib/pages/premiumPage.dart`
**Verification:** Verified by `@verifier` (#20) with 0 analyze errors and 12/12 tests passing.

### Details
Gated mobile-only quick actions and in-app purchase plugins during startup when running on desktop or web."""
}

for num, body in phase0_logs.items():
    subprocess.run(['gh', 'issue', 'comment', str(num), '-R', 'AmazeContinuityProjects/Cashew', '--body', body], check=True)
    time.sleep(0.4)

print('Phase 0 comments complete')
