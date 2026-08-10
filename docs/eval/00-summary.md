# Cashew Codebase Evaluation — Master Summary

> Audit date: 2026-08-10
> Scope: `budget/` app source (212 Dart files, ~3 MB), vendored packages, web/ and android/ config.
> Method: 6 parallel deep-dive audits (desktop interop, UI/UX + logic, bloat, state/rebuilds, memory, web). Every finding re-verified against source with `file:line` references.

## Verdict by concern

| Concern | Health | Worst item |
|---|---|---|
| Correctness (money/dates) | **BROKEN** | Recurring transactions drift dates (Jan 31 → Mar 2); transfer amount × rate² |
| Memory / heap | **LEAKING** | `recentCapturedNotifications` grows forever; 8 full-table drift watchers never cancelled; 17 pages always mounted |
| UI lag | **LAGGY** | 40 call sites trigger whole-app rebuild; 100+ drift streams constructed inside `build()`; SQL reads on UI thread |
| Desktop interop | **CANNOT BOOT** | Firebase `UnsupportedError` + timezone crash at startup on Windows/Linux/macOS |
| Flutter web | **WORKING BUT HACKY** | DB works via drift+sql-wasm; duplicate Firebase JS; broken favicon; right-click disabled |
| Bloat | **FAT** | Material Symbols variable font untrimmed (~1.5 MB); 3.4 MB translations; 68 MB demo GIFs in repo; 401 `print()` in release |
| Testing | **NONE** | Single placeholder widget test |

## Tier ladder (priority order)

- **Tier 0 — Confirmed bugs** (7 items): wrong money/date data or crash. Fix first.
- **Tier 1 — Memory leaks** (13 items): unbounded growth, uncancelled subscriptions, double-dispose.
- **Tier 2 — UI lag** (5 root causes): whole-app rebuilds, build-time streams, UI-thread SQL, chart frame storms.
- **Tier 3 — Desktop interop** (6 items): startup guards, biometrics fallback, native save dialog, notifications honesty, keyboard/mouse, window management.
- **Tier 4 — Flutter web** (5 items): duplicate Firebase SDK, favicon, right-click, sync on UI thread, renderer config.
- **Tier 5 — Bloat** (12 items): unused deps, dead assets, font subsetting, translation compression, release logging, dead code.
- **Tier 6 — Architecture** (4 items): scoped state, memoized data access, tests, CI.

## File map

| Doc | Contents |
|---|---|
| `00-summary.md` | This file |
| `01-tier0-correctness.md` | 7 confirmed bugs (money/date/crash) |
| `02-tier1-memory.md` | 13 memory/resource leaks |
| `03-tier2-ui-lag.md` | 5 lag root causes + call-site inventories |
| `04-tier3-desktop.md` | Desktop interop gaps |
| `05-tier4-flutter-web.md` | Web build/runtime issues |
| `06-tier5-bloat.md` | Size/bloat audit with numbers |
| `07-tier6-architecture.md` | Build-better recommendations |

## Non-findings (verified clean — don't re-investigate)

- `cachedCurrencyExchange` defaults to `{}` — no `.keys` null-crash at `currencyFunctions.dart:36`.
- Insert path generates fresh autoincrement pk — no duplicate-pk collisions.
- `getTimeAgo` / `getWordedDate` / `getBudgetSpentText` — sound.
- `determineBudgetPolarity` — sound.
- Discard-changes popups use drift-generated `==` — meaningful.
- `databaseGlobal` is a singleton by design; no unbounded transaction-list cache inside.
- `firebaseAuthGlobal` uses one-shot auth; `shareBudget` uses `.get()` — no Firestore listener leaks.
- `syncClient` closes temp sync DB in all paths.
