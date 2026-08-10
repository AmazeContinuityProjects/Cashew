# Future Track — Feasibility Audit of Cashew_Release_Notes_6.0.0-6.6.0.md

Source: [`docs/Cashew_Release_Notes_6.0.0-6.6.0.md`](../Cashew_Release_Notes_6.0.0-6.6.0.md)
Audited codebase: `budget/` at version **5.4.3+416** (fork of Cashew; upstream 6.x features are not published in this repo).

This directory records, for every bullet in the future release notes, whether the feature already exists, can be built on the current codebase, needs research, is blocked by external dependencies, or is inherently platform-scoped — plus effort estimates and code integration points.

## Files

| File | Contents |
|---|---|
| `6.6.0.md` | All 16 items of the 6.6.0 notes, annotated |
| `6.5.0.md` | All 64 items of the 6.5.0 notes (55 bullets + 9 feature blocks), annotated |
| `6.0.0.md` | All 137 items of the 6.0.0 notes, annotated |
| `categories/*.md` | Category indexes cross-referencing the per-version files |

## Legend (categories)

| Tag | Meaning |
|---|---|
| ✅ **Exists** | Already implemented in the codebase (cited), or an exact equivalent exists. |
| 🟢 **Implementable** | No blockers; clear scope on existing infrastructure. Effort suffix: S = <1 day, M = 1–3 days, L = 3+ days. |
| 🟡 **Needs research** | A design decision or spike is required before scoping (schema/UX/external-data questions). |
| ⛔ **Blocked/external** | Requires a third-party service, API key, Firebase console/OAuth config, or store policy. |
| 🔵 **Platform-only** | Inherently Android-only / iOS-only / web-only in nature. |
| ❓ **Ambiguous** | Wording too vague to scope; needs clarification before planning. |

Effort legend: **S** small (<1 day) · **M** medium (1–3 days) · **L** large (3+ days).

## Summary matrix

| Version | ✅ Exists | 🟢 Implementable | 🟡 Research | ⛔ Blocked | 🔵 Platform | ❓ Ambiguous | Total |
|---|---|---|---|---|---|---|---|
| 6.6.0 | 0 | 15 | 1 | 0 | 0 | 0 | 16 |
| 6.5.0 | 2 | 56 | 2 | 1 | 3 | 0 | 64 |
| 6.0.0 | 14 | 112 | 3 | 1 | 3 | 4 | 137 |
| **Total** | **16** | **183** | **6** | **2** | **6** | **4** | **217** |

## Key findings (cross-cutting)

1. **No settings sync exists.** The sync mechanism (`lib/struct/syncClient.dart`) syncs per-row entity changes (last-write-wins by `dateTimeModified`); settings JSON rides inside each device's backup file but is never applied (`getAllNewAppSettings` does not exist; `UpdateLogType`/`DeleteLogType` have no AppSettings member). The only settings-restore path is full DB import (`databaseJustImported`, `lib/struct/settings.dart:36`). This blocks the 6.6.0 "settings restored on first sync/login" item and limits "Settings Revamp" ambitions.
2. **Recurrence is fixed** at `BudgetReoccurence {custom, daily, weekly, monthly, yearly}` (`lib/database/tables.dart:42`). Bi-weekly/quarterly needs an enum + migration + UI.
3. **Pinning and archiving are partial**: pinned exists only for Budgets/Objectives; archived exists only for Budgets/Objectives (schema v46). No pinned transactions, no account archiving.
4. **Two dead enums** (`ExpenseIncome`, `PaidStatus` in `tables.dart:62-71`) are unused — useful hooks for future filter work.
5. **Android home-screen widgets exist** (NetWorth, NetWorth+, Plus, Transfer — `home_widget` 0.9.3, `lib/widgets/util/checkWidgetLaunch.dart`) with live updates (`RenderHomePageWidgets`) and theme-color pass-through. Budget/accounts/income-expense widgets do not exist yet.
6. **No AI/Intelligence of any kind** in the codebase (only an icon name). The AI feature and its "settings layout" bullet are external-service-blocked.
7. **`math_expressions` is already a dependency** and used (`lib/widgets/selectAmount.dart:21`) — partial-calculation evaluation exists.
8. **`visibility_detector` is already a dependency** — "unload heavy animations when not visible" is a small win.
9. **No calendar** anywhere (no `table_calendar`, no page) — the 6.0.0 Calendar page is the single largest new feature in these notes.
10. **`MediaQuery.disableAnimations` is never read** — the OS "remove animations" preference is not respected (in-app `animationSpeed` → `timeDilation` exists instead).
11. **Changelog** (`lib/widgets/showChangelog.dart:2501-2593`) shows everything above the `lastLoginVersion` bookmark, including patches; `majorChangesOnly` already exists (used for non-English locales) and is the hook for the 6.6.0 major/minor-only behavior.

## Suggested implementation order

**Tier 1 — Quick wins (S, no DB migration, no new settings infra)**
- 6.6.0: skip-time on bulk date edit · notification-tap highlight in upcoming page · changelog major/minor-only · OS animation-preference precedence · category icon sizing · "Today" tap in budget progress bar · transfer-rate opacity
- 6.5.0: subcategory selection in transfer & correct-balance popups · About Transaction Type auto-pay info row · note tooltip padding/timeout · chip/entry chip contrast fixes · back-button "first enabled tab" · autofocus-first-tab-in-fullscreen · default account when opening transfer from edit-account · archived-subcategory edit fix · future-days filter fix
- 6.0.0: date format setting · date selector type setting · automatic decimal placement · amount totals colored style · font scale · gray theme · scroll behavior · left-handed access · fallback font for currency symbols · search "and"/"or" operators · sort + export in Search · debug logging shortcut (exists) · partial calculation (exists) · expand filters without horizontal scroll · heatmap long-press settings · FAQ shortcuts on More page

**Tier 2 — Medium (M, mostly UI/settings work, a few schema changes)**
- 6.5.0: Category Icon Packs · Customize More Page · Custom Transaction Layout · Add Transaction Flow prompts · Pin Transactions (needs `Transactions.pinned` column) · Balance Transfer Page · Budget & accounts home widgets (Android) · demo-mode force-wipe on exit
- 6.0.0: bi-weekly/quarterly recurrence (schema migration v47) · group transfers (WIP block in `transactionEntry.dart:160-265`) · archive accounts (schema migration) · CSV import via Google Drive · unstandardized CSV detection · subscription page graph · accounts list page · grouped-accounts-by-color · custom per-account cycle · average spending stats · More/sidebar shortcut reordering · category grid drag-and-drop (`reorderable_grid_view` already a dep) · title recommendation improvements
- 6.6.0: export transaction references as app links (reuses `appLinks.dart`)

**Tier 3 — Needs research first**
- Settings restore on first sync/login (design: sync `AppSettings` rows vs per-device JSON; conflict policy) — 6.6.0
- Custom font files (bundled vs user-provided fonts; licensing) — 6.0.0
- Multi-language search with Latin-character conversion (normalization lib choice) — 6.0.0
- Merge "frequent transactions" with pinned (data model + algorithm) — 6.0.0
- Demo-mode force wipe (what counts as "all data": local DB + Drive sync file + Firestore shared budgets?) — 6.5.0

**Tier 4 — Blocked / platform-scoped (do not start without go-ahead)**
- Cashew Intelligence / AI transactions + its settings UI (needs LLM provider, API keys, privacy review) — 6.0.0/6.5.0
- Floating navigation bar (Android) · keyboard autofocus (Android) · widget-config guide (Android) · budget/accounts/income-expense widgets (Android) · widget layout/theme color work (Android)

**Tier 5 — Requires clarification (❓)**
- "Significant UI and layout improvements", "Many bug fixes", "Improved UI colors", "Improved keyboard" — 6.0.0

## Notes on method

- Every non-trivial claim in the per-version files carries a `budget/lib/...` file reference verified during this audit (grep + read). Items marked ❓ or with "verify" were not resolved to a code path.
- Effort estimates assume a single developer familiar with the codebase, excluding translation updates and release tooling.
- Translation updates (6.5.0 "Update translations") are tracked separately in `6.5.0.md`.
