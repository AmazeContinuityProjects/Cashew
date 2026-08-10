# ⛔ Blocked / External (2)

Require a third-party service, API keys, or store/Firebase console decisions before implementation.

| Version | # | Item | Blocker |
|---|---|---|---|
| 6.0.0 | 136 | Add transactions with AI (Cashew Intelligence) experimental feature (disabled by default) | No AI infrastructure in codebase. Needs: LLM provider choice + API keys/secret management, per-request cost strategy, privacy/consent flow, store data-usage disclosures. Could gate behind existing premium flag (`purchaseID`, `lib/pages/premiumPage.dart:45`). |
| 6.5.0 | 46 | Improve "Intelligence" settings layout and implementation | Depends on 6.0.0 #136 — no Intelligence feature exists to improve. Same external dependency. |

**Also blocked by Firebase console (config-only, not code):**
- 6.0.0 #119 (CSV import via Google Drive) needs the Drive `driveFileScope` granted at sign-in — already supported by the app (`accountAndBackup.dart:120-123`); no console change expected, but verify OAuth consent screen scopes.
- 6.6.0 #7 (export app-link references) publishes `cashewapp.web.app` URLs — domain/branding decision before rollout.
