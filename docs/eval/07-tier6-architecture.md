# Tier 6 — "Build Better" Architecture Recommendations

Not fixes, but structural changes that prevent this class of bugs from recurring.

---

## 1. Data-access layer: memoized streams + debounced aggregates

- Cache every `database.watchXyz(...)` stream in the owning `State` (`late final`), never in `build()`.
- Wrap expensive aggregates in `ValueNotifier`s fed by a single stream + debounce (e.g., 100-300 ms) so typing/scrolling doesn't re-run SQL.
- Expose a small `Repository`/`QueryCache` class per domain (transactions, budgets, wallets) so the DB API surface is testable.
- Add drift indexes on hot paths: `transaction.dateCreated`, `transaction.walletFk`, `transaction.categoryFk`, `transaction.reoccurrence`, budget/categoryBudgetLimit FKs.

## 2. Scoped state management

- Replace the single global `Settings` ChangeNotifier + 40 `updateGlobalState: true` sites with per-domain notifiers (theme/currency/budget/category/wallet/preferences) provided narrowly around the subtrees that need them.
- Keep `Provider.of(context, listen: false)` for actions; use selectors (`context.select`) or `ListenableBuilder` for values.
- Root `setState` becomes the exception, not the rule.

## 3. Testing

- **Current state:** zero meaningful tests — only `test/widget_test.dart` (placeholder).
- **Required coverage:**
  - Recurrence date math (clamping, end-dates, leap years) — unit
  - Currency conversion (rates, fallback parity, double-conversion regression) — unit
  - Sync chunking/encode (memory bounds) — unit
  - Spending summary aggregation — unit
  - Widget smoke tests for top-5 flows: add/edit/delete transaction, transfer, bill split, export/import DB, backup/restore
- Use drift's `NativeDatabase.memory()` for fast DB tests.

## 4. CI + hygiene

- `flutter analyze` with `flutter_lints` + `avoid_print` enforced in CI.
- `dependency_validator` (or `dart pub deps`) to catch unused/undeclared deps (`http` case).
- Pin git-fork deps to commit SHAs.
- Delete the 68 MB of demo GIFs from `packages/`.
- Add a `scripts/` build pipeline for: subset fonts → gzip translations → `flutter build` per platform → size report.

## 5. Platform strategy

- Treat desktop as a first-class target: guarded startup (Firebase/tz), `file_selector` dialogs, keyboard shortcuts, right-click menus, `window_manager`.
- Web: single Firebase init (Dart), clean `index.html`, move DB sync off the UI thread, consider local `canvaskit` hosting.

## 6. Dependency consolidation (long-term)

- 2 sticky-header packages + 3 reorderable implementations + 2 timer packages (`pausable_timer`, `timer_builder`) + custom charts AND `fl_chart` → pick one per concern.
- Migrate `universal_html` → `package:web`.
