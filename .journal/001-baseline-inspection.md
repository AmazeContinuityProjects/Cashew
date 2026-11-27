# 001 — Baseline Inspection & Existing Audit Review

**Date:** 2026-11-27  
**Author:** `@master-scientist`  
**Baseline:** `budget/pubspec.yaml` version `5.4.3+416` (`sdk: ">= 3.0.0"`)

## 1. Repository & Git History Baseline

Inspected recent commits `f7716cca` and `f74c0cad`:

- **`f7716cca`** (`feat: Add Win32Window class for high DPI-aware window management`, 2026-08-10):
  - Added `budget/windows/` runner scaffolding (`CMakeLists.txt`, `flutter/`, `runner/`).
  - Updated `budget/pubspec.yaml` / `pubspec.lock` (including `dependency_overrides` for `win32: ^5.5.4` and `value_layout_builder: ^0.5.0`).
  - Added `budget/test/recurring_transactions_test.dart` (159 lines) and removed placeholder `widget_test.dart`.
  - Added initial evaluation documents (`eval/00-summary.md` through `eval/07-tier6-architecture.md`).
- **`f74c0cad`** (`feat: Add feasibility audit for future release notes 6.6.0`, 2026-08-10):
  - Moved `eval/` to `docs/eval/`.
  - Added `docs/Cashew_Release_Notes_6.0.0-6.6.0.md` and `docs/future-track/` (`README.md`, `6.0.0.md`, `6.5.0.md`, `6.6.0.md`, and `categories/*.md`) covering 217 items across 6.0.0, 6.5.0, and 6.6.0.
  - Modified `budget/lib/main.dart`, `budget/lib/widgets/budgetContainer.dart`, and `budget/lib/widgets/selectCategory.dart`.

## 2. `budget/pubspec.yaml` Highlights

- App version: `5.4.3+416`.
- Key dependencies already present: `drift: ^2.14.0`, `sqlite3_flutter_libs: ^0.5.0`, `fl_chart: ^0.68.0`, `math_expressions: ^2.5.0`, `local_auth: ^2.2.0`, `flutter_timezone: ^1.0.8`, `flutter_local_notifications: ^17.2.1+1`, `home_widget: ^0.9.3`, `app_links: ^6.1.4`, `reorderable_grid_view`, `visibility_detector: ^0.4.0+2`, `firebase_core: ^3.2.0`, `firebase_auth: ^5.1.2`, `cloud_firestore: ^5.1.0`, `google_sign_in: ^6.2.1`, `googleapis: ^13.1.0`, `file_picker` (git fork), `flutter_colorpicker: ^1.1.0`.
- `dependency_overrides`: `win32: ^5.5.4`, `value_layout_builder: ^0.5.0` (to compile on installed Flutter/Dart SDK).

## 3. Windows Runner (`budget/windows/`)

- `budget/windows/CMakeLists.txt`:
  - `BINARY_NAME` is `"budget"`.
  - Sets `CMAKE_POLICY_VERSION_MINIMUM 3.5` for CMake >= 4.0 compatibility (e.g., `firebase_cpp_sdk`).
  - Defines `_SILENCE_EXPERIMENTAL_COROUTINE_DEPRECATION_WARNINGS` on MSVC for older plugins (`local_auth_windows 1.x`).
  - Forces `CMAKE_INSTALL_PREFIX` to `${BUILD_BUNDLE_DIR}` for CMake >= 4.0.
- `budget/windows/runner/main.cpp`:
  - Initializes COM (`COINIT_APARTMENTTHREADED`), constructs `FlutterWindow`, creates a 1280×720 window titled `L"budget"` at `(10, 10)`, sets `SetQuitOnClose(true)`, and runs the Win32 message loop.
- `budget/windows/runner/flutter_window.cpp`:
  - `OnCreate()` creates `flutter::FlutterViewController` sized to client area, calls `RegisterPlugins(flutter_controller_->engine())`, sets native child window, registers `SetNextFrameCallback` to `this->Show()`, and calls `ForceRedraw()`.
  - `MessageHandler()` forwards top-level messages to `flutter_controller_->HandleTopLevelWindowProc(...)` and handles `WM_FONTCHANGE` via `ReloadSystemFonts()`.
- `budget/windows/runner/win32_window.cpp`:
  - Implements `Win32Window` with `DWMWA_USE_IMMERSIVE_DARK_MODE` support and `EnableFullDpiSupportIfAvailable` for PerMonitor V1 DPI scaling.

## 4. Existing Technical Evaluation (`docs/eval/00-summary.md`)

- **Tier 0 (Correctness, 7 items):** Recurring date overflow (`DateTime` normalization), duplicate-on-failed-save & stale `pk`, transfer amount double currency conversion, Windows/desktop Firebase `UnsupportedError` crash, Windows `FlutterTimezone` non-IANA crash, `billSplitter` unstable UUID keys, stale/unbroadcast exchange rates.
- **Tier 1–6:** Memory leaks (13 items), UI lag (5 root causes), Desktop interop (9 items), Flutter Web (5 items), Bloat (12 items), Architecture/Testing (4 items).

## 5. Pending Swarm Inputs

Awaiting:
- `@audit-early`: Changelog 5.3.5 and 6.0.0 audit.
- `@audit-late`: Changelog 6.5.0, 6.6.0, and 6.7.0 audit.
- `@verifier`: Baseline `flutter --version`, `flutter analyze`, `flutter test`, and Windows runner toolchain status.
