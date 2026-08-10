# Tier 3 — Desktop Interoperability (Windows / macOS / Linux)

Status: **the desktop build cannot boot at all** (items 1-2 crash before `runApp`). Fix priority: highest first.

---

## 1. Firebase init throws at startup on desktop

- **Location:** `budget/lib/main.dart:47-49` — `await Firebase.initializeApp(options: DefaultFirebaseOptions.currentPlatform)` with no try/catch; `firebase_options.dart:28-41` throws `UnsupportedError` for windows/linux/macos.
- **Impact:** CRITICAL — desktop app never reaches `runApp`.
- **Fix:** try/catch; skip Firebase (or load desktop config) on desktop platforms.

## 2. Timezone init crash on Windows

- **Location:** `budget/lib/main.dart:58-60` — `FlutterTimezone.getLocalTimezone()` returns Windows names (`W. Europe Standard Time`); `tz.getLocation()` throws on non-IANA names.
- **Impact:** CRITICAL — startup crash on Windows (most desktop users).
- **Fix:** try/catch + Windows→IANA mapping + UTC fallback.

## 3. Biometrics locks desktop users out

- **Location:** `budget/lib/struct/initializeBiometrics.dart:28-32` (only `kIsWeb` guarded), `:34-36` (`isDeviceSupported || canCheckBiometrics` → `authAvailable`), `:54-56` (`AuthResult.error` when unsupported + `requireAuth`).
- **Impact:** MAJOR — on desktop, `authAvailable` false but app still `requireAuth` → user locked out with no fallback.
- **Fix:** feature-detect; desktop fallback to password/off.

## 4. No native save dialog on desktop — silent Documents-dir write

- **Location:** `budget/lib/widgets/util/saveFile.dart:130-152` (silent write to `getApplicationDocumentsDirectory()`), `:155-178` (directory picker only after a *write error*), `:64` (share branch only for `shareFile || iOS`).
- **Impact:** MAJOR — export DB/CSV writes to an invisible location; no user choice, no confirmation.
- **Fix:** `file_selector` `getSaveLocation()` on desktop for a real dialog.

## 5. Notifications settings page lies on desktop

- **Location:** `budget/lib/widgets/notificationsSettings.dart:502-513` (returns false on `kIsWeb || Platform.isLinux`), `:537-546` (`checkNotificationsPermissionAll` false on all desktops); "fix" button at `pages/notificationsPage.dart:58` → `AppSettings.openAppSettings` (Android/iOS only; second site `settingsPage.dart:871`).
- **Impact:** MAJOR — page claims notifications are off and offers a fix that does nothing on desktop.
- **Fix:** hide/disable unsupported sections on desktop.

## 6. Mobile-only plugins invoked at every launch

- **Location:** `budget/lib/widgets/navigationFramework.dart:430` (`runQuickActionsPayLoads`), `:432-433` (`in_app_purchase` `isAvailable()` at `premiumPage.dart:623-627` with no try/catch; enabled at `premiumPage.dart:30` `tryStoreEnabled = kIsWeb == false && kDebugMode == false`).
- **Impact:** MAJOR — plugin platform channels may throw on desktop; unnecessary work per launch.
- **Fix:** gate to mobile; wrap in try/catch.

## 7. No keyboard/mouse/desktop window support

- **Location:** `budget/lib/struct/keyboardIntents.dart` (exists — verify wiring), `lib/widgets/util/contextMenu.dart`, `lib/widgets/util/longPressListener.dart`
- **Impact:** MINOR→MAJOR — no keyboard shortcuts, long-press-only menus (no right-click), touch-sized FABs, no window title/min-size control.
- **Fix:** `CallbackShortcuts` (navigation, numbers, delete); secondary-button `GestureDetector` for context menus; `window_manager` for window chrome.

## 8. Screen-size assumptions

- **Location:** `lib/widgets/util/fullPageDoubleColumnLayout.dart`, `sliverPinnedOverlapInjector.dart`, `widgets/framework/navigation_bar/navigation_bar.dart` (bottom bar on wide windows?)
- **Impact:** MINOR — verify wide-window layouts on desktop.
- **Fix:** breakpoints per platform default.

## 9. Scroll behavior

- **Location:** `lib/struct/scrollBehaviorOverride.dart`, `widgets/scrollbarWrap.dart`
- **Impact:** MINOR — verify mouse-wheel + always-visible scrollbars on desktop.
