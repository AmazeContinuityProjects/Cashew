# Tier 4 — Flutter Web

Status: **the web build fundamentally works** — DB runs on drift `WebDatabase` + sql-wasm (files `web/sql-wasm.js` 52 KB, `web/sql-wasm.wasm` 1.1 MB, `web/worker.sql-wasm.js` 55 KB). Web platform code exists at `lib/database/platform/web.dart` with IndexedDB storage. Issues below are correctness/UX/perf.

---

## 1. Firebase SDK loaded twice on web

- **Location:** `web/index.html:69-90` (JS: `firebase-app.js`, `firebase-auth.js`, `firebase-firestore.js` from gstatic + manual `initializeApp` with hardcoded config) **AND** `main.dart:47` (Dart `firebase_core` with `firebase_options.dart` web config).
- **Impact:** MAJOR — both SDKs (JS ~100-200 KB + Dart) downloaded and initialized; config duplicated in two places (drift risk when keys rotate).
- **Fix:** keep the Dart `firebase_core` path; delete the JS block (or vice-versa). Verify Google Sign-In still works after removal (authDomain already in Dart config).

## 2. Broken favicon tag

- **Location:** `web/index.html:30` — `<link rel="icon" type="image/pg" href="favicon/png"/>` (malformed type, missing extension).
- **Impact:** MINOR — favicon 404.
- **Fix:** `<link rel="icon" type="image/png" href="favicon.png"/>` (file exists at `web/favicon.png`).

## 3. Right-click disabled globally

- **Location:** `web/index.html:61` — `<body oncontextmenu="return false;">`.
- **Impact:** MINOR — blocks web context menu + devtools inspection.
- **Fix:** remove attribute.

## 4. DB sync encodes entire DB on the UI thread

- **Location:** `lib/struct/syncClient.dart:313-323` — `dataStore.insertAll(dataStore.length, data)` chunk-by-chunk into `List<int>` (repeated re-allocation), then on web `bin2str.encode(Uint8List.fromList(dataStore))` encodes the whole database synchronously on the UI thread.
- **Impact:** MAJOR — UI freeze during sync on large datasets; memory spike (DB × ~2).
- **Fix:** chunked/streamed encode; run in background isolate (not available on web — use chunked async with `await` yields); throttle autosync.

## 5. Renderer/engine config untuned

- **Location:** `web/index.html:171-173` — `initializeEngine({ useColorEmoji: true })` only; no explicit `renderer` (defaults to CanvasKit), no `canvaskitSkipInit`.
- **Impact:** MINOR — default CanvasKit is fine; can reduce first-load cost later with `renderer: "canvaskit"` + `canvaskitSkipInit: true` (serve CanvasKit locally instead of downloading from gstatic).
- **Note:** loading screen (`#loading` div) + `flt-glass-pane` touchstart hack (index.html:186-192) is a workaround for edge-swipe navigation; verify it doesn't break desktop mouse on web.

## 6. Legacy `universal_html`

- **Location:** `lib/database/platform/web.dart` uses `package:universal_html/html.dart` (deprecated in favor of `package:web`/`dart:js_interop`).
- **Impact:** MINOR — maintenance; works today.
