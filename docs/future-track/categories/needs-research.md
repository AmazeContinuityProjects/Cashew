# 🟡 Needs Research (6)

Design decision or spike required before the work can be scoped. Details in the per-version files.

| Version | # | Effort | Item | What to research |
|---|---|---|---|---|
| 6.6.0 | 8 | M | On first sync/login of a device, settings now restored | Sync design: add `AppSettings` rows to the sync payload (conflict policy) vs per-device settings JSON on Drive applied at first login. `AppSettings` table exists (`tables.dart:478-486`); backup file already carries settings JSON. Options laid out in `6.6.0.md` #8. |
| 6.5.0 | 54 | S | Force delete all data when exiting preview demo | Define "all data": local DB only, or also Drive sync file (`sync-<clientID>.sqlite`) and Firestore shared budgets; wipe on explicit exit vs app lifecycle. `deletePreviewData` exists (`generatePreviewData.dart:18-75`). |
| 6.5.0 | 64 | M | Custom Transaction Layout (customize transaction list layout) | Scope of the customization system (preset layouts vs per-element toggles). `nonCompactTransactions` exists as debug flag (`defaultPreferences.dart:36`, `transactionEntry.dart:435-436`). |
| 6.0.0 | 18 | M | Support custom font files | Storage (app dir via path_provider), font loading (`FontLoader` vs `google_fonts`), licensing, per-locale fallback. `font` key exists for bundled fonts (`defaultPreferences.dart:174`). |
| 6.0.0 | 56 | M | Significantly improved search algorithm with multiple languages and Latin character conversion | Normalization approach: custom diacritic-folding table vs third-party lib (e.g. unidecode); performance on large DBs. |
| 6.0.0 | 89 | M | Merged common/frequent transactions feature with pinned transactions | Data model + auto-learn algorithm for "frequent" transactions; merge UX with pinned. Frequent transactions don't exist yet (zero matches in lib). |

Research outputs feed: `6.6.0.md` #8 → sync work; `6.0.0.md` #18/56/89 → tier-3 build order.
