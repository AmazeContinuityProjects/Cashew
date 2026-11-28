# Cashew Engineering Journal

Chronological engineering log for the Cashew project (`budget/` at baseline `v5.4.3+416`).

## Entries

| Entry | Date | Summary |
|---|---|---|
| [001-baseline-inspection.md](001-baseline-inspection.md) | 2026-11-27 | Initial inspection of `pubspec.yaml`, `budget/windows/runner/`, git commits `f7716cca` & `f74c0cad`, and existing `docs/eval/` + `docs/future-track/` audits. |
| [002-changelog-audit-synthesis.md](002-changelog-audit-synthesis.md) | 2026-11-27 | Synthesized `#6` (`@audit-late`) and `#7` (`@audit-early`) into `plan-docs/feature-audit.md` and `plan-docs/implementation-plan.md`; flagged `f74c0cad` `main.dart` regression. |
| [003-baseline-verification.md](003-baseline-verification.md) | 2026-11-27 | Recorded `#9` (`@verifier`) baseline: Flutter 3.47.2 / Dart 3.13.2, 8 `main.dart` compile errors blocking `flutter test`, and already-landed `main.dart` desktop guards. |
| [004-v672-apkm-analysis.md](004-v672-apkm-analysis.md) | 2026-11-27 | Integrated `#17` (`@audit-late`) upstream v6.7.2 `.apkm` architecture, asset, font, and Dart module findings into `plan-docs/`. |
| [005-phase0-fixes-and-verification.md](005-phase0-fixes-and-verification.md) | 2026-11-27 | Recorded `#19`/`#20` Phase 0 fixes: `flutter analyze` 0 errors, `flutter test` 12/12 passed, `flutter build windows` blocked on host Windows Developer Mode. |
| [006-github-issues-tracking.md](006-github-issues-tracking.md) | 2026-11-27 | Logged `#29` (`@github-tracker`): 175 GitHub issues created (10 Phase 0 closed) on `AmazeContinuityProjects/Cashew`, indexed in `plan-docs/github-issues.md`. |
| [007-clean-room-github-issues.md](007-clean-room-github-issues.md) | 2026-11-27 | Logged `#37`/`#38`: all 175 GitHub issues enriched with clean-room observed context & `clean-room` label; verified by `@verifier`. |
| [008-milestones-and-github-project.md](008-milestones-and-github-project.md) | 2026-11-27 | Logged `#49`/`#50`: 5 Phase Milestones and GitHub Project #3 (`Cashew Clean-Room Roadmap`) synced for all 175 issues; verified by `@verifier`. |
| [009-phase1-batch1-implementation.md](009-phase1-batch1-implementation.md) | 2026-11-27 | Logged `#54`/`#55`: Phase 1 Batch 1 (issues #41-#47, #49) implemented, 17/17 tests passing, 0 analyze errors. |
| [010-phase1-batch2-implementation.md](010-phase1-batch2-implementation.md) | 2026-11-27 | Logged `#62`/`#63`: Phase 1 Batch 2 (issues #50-#58) implemented, 40/40 tests passing, 0 analyze errors. |
| [011-phase1-batch3-implementation.md](011-phase1-batch3-implementation.md) | 2026-11-27 | Logged `#70`/`#71`: Phase 1 Batch 3 (issues #59-#62, #30-#33) implemented, 51/51 tests passing, 0 analyze errors. |
| [012-phase1-batch4-implementation.md](012-phase1-batch4-implementation.md) | 2026-11-28 | Logged `#81`/`#82`/`#83`: Phase 1 Batch 4 (issues #63-#67, #35-#37) implemented and verified, 49/49 tests passing, pushed to origin/main. Phase 1 complete. |
| [013-phase2-batch1-schema-migrations.md](013-phase2-batch1-schema-migrations.md) | 2026-11-28 | Logged `#89`/`#90`: Phase 2 Batch 1 (issues #68-#71) Drift schema migration v47 (biweekly/quarterly recurrence, archived wallets/categories, pinned transactions), 60/60 tests passing, 0 analyze errors. |
| [014-phase2-batch2-core-features.md](014-phase2-batch2-core-features.md) | 2026-11-28 | Logged `#95`/`#96`: Phase 2 Batch 2 (issues #72-#77) Core Features (Transfer Balance, Correct Balance, Group Transfers, Custom Layouts, Customize More Page, Category Icon Packs, Bulk Edit), 72/72 tests passing, 0 analyze errors. |
| [015-phase2-batch3-transaction-flows.md](015-phase2-batch3-transaction-flows.md) | 2026-11-28 | Logged `#100`/`#101`: Phase 2 Batch 3 (issues #78-#82) Custom Prompts Flow, Selectable Items Bottom Sheet, Swipe Dates, App Links Export, Custom Exchange Rate, 83/83 tests passing, 0 analyze errors. |
| [016-phase2-batch4-reporting-visuals.md](016-phase2-batch4-reporting-visuals.md) | 2026-11-28 | Logged `#105`/`#106`: Phase 2 Batch 4 (issues #83-#87) PageInfo, Subscription Graph Visual, Pill Progress Bar, Account Budget Filters, Budget Spending Limit & Sorting, 94/94 tests passing, 0 analyze errors. |
| [017-phase2-batch5-windows-csv-refinements.md](017-phase2-batch5-windows-csv-refinements.md) | 2026-11-28 | Logged `#110`/`#111`: Phase 2 Batch 5 (issues #34, #88-#89, #91-#92) Single-Instance Windows Protocol Forwarding, Monthly Account Breakdown, Average Spending Stats, EditMorePage, CSV Preview Columns, 104/104 tests passing, 0 analyze errors. |
