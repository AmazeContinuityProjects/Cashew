# Tier 0 — Confirmed Bugs (Correctness)

7 items. Wrong money/date data or startup crash. Fix priority: highest.

---

## 1. Recurring transaction dates drift via DateTime normalization

- **Location:** `budget/lib/struct/upcomingTransactionsFunctions.dart:39-47` (mirror in `countTransactionOccurrences`)
- **Severity:** CRITICAL — recurring income/expense land on wrong dates; Jan-31 monthly recurrences silently become Mar-2; Feb-29 yearly becomes Mar-1; monthly cadence desyncs from the month strip.
- **Evidence:** `DateTime(year + yearOffset, month + monthOffset, day + dayOffset)` — Dart's `DateTime` normalizes overflow instead of clamping. Adding 1 month to Jan 31 yields Mar 2 (31-day overflow past Feb 28/29).
- **Fix:** helper `addMonthsClamped(base, months)` that clamps `day` to the target month's length (and handles year-end wrap), used in both recurrence paths.

## 2. "Duplicate more options" duplicates even on save failure, from stale pk

- **Location:** `budget/lib/pages/addTransactionPage.dart:1628-1640`
- **Severity:** CRITICAL — `duplicateTransaction(context, widget.transaction!.transactionPk)` runs even when `addTransaction()` returned `false` (save failed, page stays open) → user sees an error yet a duplicate silently appears. When the save path re-inserts with a new pk (paid/future conversion, shared-budget reinsert at `tables.dart:~3519`), the duplicate is created from the stale pk.
- **Fix:** only duplicate on `result == true`; re-read the fresh pk from DB before duplicating.

## 3. Transfer amount double currency conversion

- **Location:** `budget/lib/pages/addWalletPage.dart:1136-1157`
- **Severity:** CRITICAL — amount is converted to primary currency at L1137 **before** the `walletTo == null` early-return at L1145-1157. Tap "Transfer Amount" with no target wallet → converted once, pick wallet from popup, tap again → converted twice → transfer amount = amount × rate².
- **Fix:** move conversion after target-wallet selection.

## 4. Desktop startup crash: Firebase `UnsupportedError`

- **Location:** `budget/lib/main.dart:47-49` calling `DefaultFirebaseOptions.currentPlatform` (`budget/lib/firebase_options.dart:28-41`)
- **Severity:** CRITICAL — the getter throws `UnsupportedError` for windows/linux/macos; `Firebase.initializeApp` is awaited before `runApp()` with no try/catch → the desktop build can never boot.
- **Fix:** try/catch + skip Firebase on desktop (options: add real desktop config later; mobile/web keep current behavior).

## 5. Timezone init crash on Windows

- **Location:** `budget/lib/main.dart:58-60`
- **Severity:** CRITICAL (desktop) — `FlutterTimezone.getLocalTimezone()` returns Windows names like `W. Europe Standard Time`; `tz.getLocation(...)` throws on non-IANA names → startup crash.
- **Fix:** try/catch with Windows→IANA mapping + UTC fallback.

## 6. billSplitter state resets on rebuild (unstable uuid keys)

- **Location:** `budget/lib/pages/billSplitter.dart` — split rows keyed by freshly-regenerated `uuid` per row
- **Severity:** MAJOR — any `setState` (toggle, editing an earlier row, adding a row) regenerates keys for subsequent rows → entered amounts/payee selections lost, cursor/focus jumps.
- **Fix:** stable per-row keys fixed at row creation.

## 7. Exchange rates silently stale / never rebroadcast

- **Location:** `budget/lib/struct/currencyFunctions.dart:14-39`
- **Severity:** MAJOR — `getExchangeRates` returns `false` on fetch failure and leaves cache untouched; `updateSettings(updateGlobalState: cachedKeys.isEmpty)` means a successful refresh never notifies UI when the cache was already populated. Offline/first-launch multi-currency totals silently use 1:1 or stale rates with no warning.
- **Fix:** always rebroadcast after fetch; surface last-fetch status to UI.

---

## User-visible impact ranking

1. Recurring transactions drift (1)
2. Transfer amount = amount × rate² (3)
3. Duplicates on failed save / stale pk (2)
4. Silent 1:1 or stale exchange rates (7)
5. billSplitter incremental entry state loss (6)
6. Desktop cannot start (4, 5)
