# Windows Runner & Desktop Bring-Up Plan

**Baseline:** `budget/windows/` (added in `f7716cca`)  
**Status:** Runner C++ scaffolding is in place; Dart startup crashes on Windows before `runApp()` per `docs/eval/04-tier3-desktop.md`.

## 1. Current Runner Inventory (`budget/windows/runner/`)

- `main.cpp`:
  - Console attach (`AttachConsole` / `CreateAndAttachConsole` under debugger).
  - COM initialization (`CoInitializeEx(nullptr, COINIT_APARTMENTTHREADED)`).
  - Window creation: `Win32Window::Point(10, 10)`, `Win32Window::Size(1280, 720)`, title `L"budget"`, `SetQuitOnClose(true)`.
- `flutter_window.cpp` / `flutter_window.h`:
  - Hosts `std::unique_ptr<flutter::FlutterViewController>`.
  - `OnCreate()`: creates controller, checks `engine()` and `view()`, calls `RegisterPlugins(...)`, `SetChildContent(...)`, `SetNextFrameCallback([&]() { this->Show(); })`, `ForceRedraw()`.
  - `MessageHandler()`: delegates to `HandleTopLevelWindowProc(...)`, handles `WM_FONTCHANGE` -> `ReloadSystemFonts()`.
  - `OnDestroy()`: resets `flutter_controller_` and calls `Win32Window::OnDestroy()`.
- `win32_window.cpp` / `win32_window.h`:
  - `WindowClassRegistrar` singleton registering `FLUTTER_RUNNER_WIN32_WINDOW` with `IDI_APP_ICON`.
  - `DWMWA_USE_IMMERSIVE_DARK_MODE` (attribute 20) dark titlebar support via `AppsUseLightTheme` registry key.
  - PerMonitor V1 DPI scaling fallback via `EnableNonClientDpiScaling`.
- `budget/windows/CMakeLists.txt`:
  - `CMAKE_POLICY_VERSION_MINIMUM 3.5` for CMake >= 4.0.
  - `_SILENCE_EXPERIMENTAL_COROUTINE_DEPRECATION_WARNINGS` for MSVC >= 14.50 (`local_auth_windows 1.x`).
  - `CMAKE_INSTALL_PREFIX` forced to `${BUILD_BUNDLE_DIR}`.

## 2. Current Status of Windows Boot Blockers (Dart Layer)

1. **Firebase Initialization (`budget/lib/main.dart:47-57`) — ALREADY GUARDED:**
   - `Firebase.initializeApp` is already wrapped in `try/catch` so unsupported desktop platforms do not crash before `runApp()`.
2. **Notifications & Timezone Initialization (`budget/lib/main.dart:61-68,74-84,242+`) — ALREADY GUARDED:**
   - `initializeNotifications()` and `FlutterTimezone.getLocalTimezone()` are already wrapped in `try/catch`, with `resolveIanaTimeZone` / `_windowsTimeZoneMap` handling Windows timezone names.
3. **Baseline Compile Blocker (`budget/lib/main.dart:166,178-237`) — ACTIVE BLOCKER:**
   - `f74c0cad` left structural/syntax errors in `App.build` and `SystemAnimationsWrapper` (8 `flutter analyze` errors, including undefined `timeDilation` and `child`), which prevent `flutter test` and `flutter build windows` from compiling.
4. **Biometrics Lockout (`budget/lib/struct/initializeBiometrics.dart:28-56`) — STILL UNGUARDED:**
   - Only `kIsWeb` is guarded; when `authAvailable` is false on desktop and `requireAuth` is set, users are locked out.
   - Fix: feature-detect desktop biometric availability and fall back to PIN/password or disabled auth.
5. **Mobile-only Launch Plugins (`budget/lib/widgets/navigationFramework.dart:430-433`, `budget/lib/pages/premiumPage.dart:623-627`) — STILL UNGUARDED:**
   - Guard `runQuickActionsPayLoads` and `in_app_purchase` `isAvailable()` on desktop with platform checks and `try/catch`.

## 3. Windows Runner & Desktop UX Improvements (Phased)

### Phase A — Boot & Core Desktop Functionality
- Verify `flutter build windows` and `flutter run -d windows` cleanly compile and launch after Dart startup guards.
- Fix native file save dialog (`budget/lib/widgets/util/saveFile.dart`) using `file_selector` `getSaveLocation()` instead of silent `getApplicationDocumentsDirectory()` writes.
- Gate or disable unsupported notification permission prompts (`budget/lib/widgets/notificationsSettings.dart`, `budget/lib/pages/notificationsPage.dart`).

### Phase B — Runner Polish (`budget/windows/runner/`)
- **Window Title & Branding:** Update `main.cpp` window title from `L"budget"` to `L"Cashew"` (or localized/app-branded title) and verify `Runner.rc` product metadata.
- **Minimum Window Size & Geometry:** Enforce a minimum client/window size (e.g. `WM_GETMINMAXINFO` in `win32_window.cpp` or `flutter_window.cpp`, or `window_manager` plugin) so narrow resizing doesn't break layout.
- **Single-Instance / App Links (Optional):** If `app_links` deep-linking is used on Windows (e.g. for 6.6.0 transaction app links), ensure single-instance WM_COPYDATA or protocol-activation forwarding works in `main.cpp` / `flutter_window.cpp`.
- **Dark Mode Dynamic Updates:** Handle `WM_SETTINGCHANGE` (`ImmersiveColorSet`) in `win32_window.cpp` if dynamic OS theme switching is desired.

### Phase C — Desktop Ergonomics (Dart Layer)
- Wire `CallbackShortcuts` (`budget/lib/struct/keyboardIntents.dart`) for navigation, numpad input, and delete.
- Add right-click (`onSecondaryTapUp`) support alongside long-press menus (`contextMenu.dart`, `longPressListener.dart`).
- Verify `scrollBehaviorOverride.dart` and `scrollbarWrap.dart` for mouse wheel + desktop scrollbars.
