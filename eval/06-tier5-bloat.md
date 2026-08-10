# Tier 5 — Bloat & Build Size

Measured numbers. Order = biggest wins first.

---

## 1. Material Symbols variable font ships untrimmed (~1-1.5 MB)

- **Evidence:** `material_symbols_icons` used in 6+ files (`addWalletPage.dart:36`, `billSplitter.dart:31`, `editHomePage.dart:37`, `editWalletsPage.dart:32`, `settingsPage.dart:55`, `walletDetailsPage.dart:47`). The package's variable font is **not** declared in the app's `fonts:` section (pubspec.yaml:176-210), so Flutter's icon tree-shaker cannot strip unused glyphs — the full variable font ships.
- **Fix:** redeclare the font in `fonts:` with used weights (enables tree-shaking), or swap `Symbols.*` to the 5 KB custom `MoreIcons`/Material icons.

## 2. Translations — 3.4 MB uncompressed JSON, all 49 languages in every build

- **Evidence:** `assets/translations/generated/` = 3,488 KB (49 files; 12 files >90 KB each: ta.json 130.5, ml.json 126.4, te.json 117.6…).
- **Fix:** gzip at build (APK: compressed; web: served compressed), or lazy-load non-default locales.

## 3. Dead/unused assets — ~500 KB

| Asset | Size | Evidence |
|---|---|---|
| `assets/images/empty-old.png` + `empty-old-filter.png` | 166 KB | zero references repo-wide |
| `assets/landing/DepressedMan.png` | 122 KB | referenced only in a comment (`onBoardingPage.dart:204`) |
| `assets/icon/icon.png` | 152 KB | only used by `flutter_launcher_icons` config, never app code |
| `assets/static/*` extras (`Convert.py`, `README.md`, `countries.json`, `currencies.json`, `currenciesInfo*.json`) | ~77 KB | app only reads `language-names.json` + `static/generated/currencies.json` |

## 4. Fonts — 1,324.6 KB total (6 families × 2 weights, uncompressed)

| Family | KB | Used |
|---|---|---|
| Inter (Regular+Bold) | 598.9 | default fallback, ~74 sites, NOT user-selectable |
| RobotoCondensed | 283.6 | selectable |
| Inconsolata | 199.2 | selectable + `openPopup.dart:604` |
| DMSans | 143.5 | selectable + fallback locales |
| Avenir | 53.8 | default font |
| Metropolis | 45.7 | selectable — near-duplicate of Avenir |
| Icons.ttf | 5.0 | `MoreIcons` |

- **Fix:** subset each to used weights + latin/cyrillic/digits (~1 MB → ~300 KB). Consider dropping Metropolis.

## 5. Unused / mis-scoped dependencies

| Dependency | Verdict | Evidence |
|---|---|---|
| `simple_animations` | **UNUSED** | 0 imports app-wide |
| `recaptcha_enterprise_flutter` | **UNUSED** | 0 imports; no Android manifest key; dead |
| `flutter_launcher_icons` | **wrong scope** | build-time CLI in runtime deps (pubspec.yaml:60) → move to `dev_dependencies` |
| `device_preview` | **always-off** | `main.dart:40` `enableDevicePreview = false && kDebugMode`; still constructed in `runApp` (main.dart:64-73) → linked into release builds |
| `http` | **undeclared** | imported at `importCSV.dart:33`, not in pubspec (transitive only) |

## 6. 68 MB of demo GIFs in `packages/`

- **Evidence:** `packages/sliding_sheet-0.5.2-modified/assets/` ≈ 63 MB (non_dismissable_demo.gif 18.5 MB, parallax_demo.gif 14.5, example.gif 13.2, example_reflecting_changes.gif 10.9) + ~8.3 MB in the reorderable fork. Not bundled into APK (no `assets:` declared), but inflates repo/clone/build context massively.
- **Fix:** delete.

## 7. 401 `print()` calls run in release builds

- **Evidence:** `lib/struct/logging.dart:36-38` — `print(message)` executes unconditionally via `Zone.root.run(...)` regardless of the "Enable Logging" toggle (which only gates the in-memory buffer). `analysis_options.yaml:25` has `avoid_print` commented out → 401 raw `print(` calls unflagged.
- **Worst offenders:** `main.dart:104` `print("Rebuilt Material App")` inside `build()`; 50+ prints in `database/tables.dart` migrations; buggy `print(e.toString)` tear-offs (bare tear-off, `tables.dart:774-853`).
- **Production debug surface:** `main.dart:41` `allowDebugFlags = true || kIsWeb` → `DebugPage` reachable in release (long-press app name, `aboutPage.dart:63-68`).
- **Fix:** gate prints behind `kDebugMode`, enable `avoid_print`, fix tear-offs; re-evaluate `allowDebugFlags`.

## 8. Dead code

| Item | Evidence |
|---|---|
| `widgets/barGraph.dart` | zero importers anywhere |
| Duplicated sticky headers | `transactionEntries.dart:24` (flutter_sticky_header) + `:31` (sticky_and_expandable_list) + direct `src/` import `sliverStickyLabelDivider.dart:5` |
| 3 reorderable implementations | vendored fork (3 files), `lib/modified/reorderable_list.dart` (9 files), `reorderable_grid_view` (1 file) |

## 9. Android build config

- **Evidence:** `android/app/build.gradle` — no `shrinkResources`, no per-ABI splits, `multiDexEnabled true`, `checkReleaseBuilds false`.
- **Fix:** `shrinkResources true`, consider `splits`/`--split-per-abi` for store distribution.

## 10. Reproducibility

- **Evidence:** `file_picker` pinned to a git fork (`pubspec.yaml:44-47`, `melWiss`) — non-reproducible without lockfile + fork availability.
- **Fix:** consider upstream fix or vendored fork; pin commit SHA.

---

## Estimated size wins (APK native + web)

1. Material Symbols font: **~1-1.5 MB**
2. Translations: **~2-3 MB → <1 MB** (gzip)
3. Dead assets + dead code: **~500 KB**
4. Font subsetting: **~1 MB → ~300 KB**
5. Unused deps (recaptcha AAR, device_preview): **~300-500 KB**
6. Print-gating + lint: correctness/hygiene, not bytes
