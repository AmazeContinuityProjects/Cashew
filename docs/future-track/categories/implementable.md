# 🟢 Implementable (183)

No external blockers; clear scope on existing infrastructure. **S** = <1 day, **M** = 1–3 days, **L** = 3+ days. Full detail (integration points, risks) in the per-version files.

## 6.6.0 (15)

| # | Effort | Item |
|---|---|---|
| 1 | M | Improve home screen page layout and resizing |
| 2 | S | Improve sizing of category icons in grid layout based on screen zoom |
| 3 | S | Improve transaction type information popup |
| 4 | S | Improve layout spacing of long-term loan/goal summary container |
| 5 | S | Fix incorrect statistic totals when including income in spending / expense in savings budget |
| 6 | S | Tap "Today" in budget page progress bar for period info |
| 7 | M | Export selected transaction references with app links |
| 9 | S | Improve message parsing automation template save changes |
| 10 | S | Improve message parsing automation setup feedback on selected amount |
| 11 | S | Skip setting the time when bulk editing the date of selected transactions |
| 12 | S | Fix ordering of categories when setting category spending/saving goals |
| 13 | S | Fix full screen sidebar navigation |
| 14 | S | Fix action button position when using full screen |
| 15 | S | System-level animation preference overrides Animations & Motion setting |
| 16 | S | Changelog display only for major/minor versions, not patch versions |

## 6.5.0 (56)

| # | Effort | Item |
|---|---|---|
| 1 | M | Significant home page performance improvements |
| 2 | S | Unload heavy animations when not visible (`visibility_detector` already a dep) |
| 3 | S | Improved performance of navigation animations |
| 4 | S | Subcategory selection for transfer and correct balance page |
| 5 | S | Full screen defaults to first enabled tab page if reordered |
| 6 | S | Row layout of transaction entry chips to fill remaining space |
| 7 | S | Back button navigates to first enabled tab before exiting |
| 8 | S | Prompt for subcategory if only main category set by title |
| 9 | S | Properly skip main category selection if set by title |
| 10 | S | Fix category icons in change transfer transactions popup |
| 11 | S | Fix category/subcategory popup not expanding to full height |
| 13 | M | Improve keyboard text input character detection for amounts/calculations |
| 14 | M | Improve bottom sheet resizing and keyboard dismissal |
| 15 | S | Exchange rate opacity depending on relevance when creating transfer |
| 17 | S | Force update home screen widgets when general settings changed (extend existing) |
| 19 | S | Check mark icon in long-term loan tag when fully paid |
| 20 | S | Improve default naming scheme for partial one-time loan payments |
| 21 | S | Improve Bill Splitter UI layout and global on-loan multiplier |
| 22 | S | Auto switch loan tabs on creation action |
| 23 | S | Fix editing archived subcategories defaulting to non-archived |
| 24 | S | Fix homepage upcoming filters to future days |
| 25 | S | Fix line graph side labels overlapping |
| 26 | S | Fix paired-transfer display and decimal precision for amounts |
| 27 | S | Fix onboarding hints appearing at incorrect times |
| 28 | S | Fix sorting long-term loans default selection |
| 29 | S | Fix subcategory selection contrast with category colors |
| 30 | S | Fix chip selector color contrast |
| 31 | S | Fix starting value of home spending graph |
| 32 | S | Fix default font sizing |
| 33 | S | Fix text span font sizing when scaled |
| 34 | S | Fix vertical layout text centering for inputs and headers |
| 35 | S | Fix currency selector layout |
| 36 | S | Fix default selected account when opening transfer page from edit account page |
| 37 | S | Fix upcoming notifications not rescheduled after updating scheduled transaction |
| 39 | S | Improve note tooltip background |
| 40 | S | Improve note tooltip padding |
| 41 | S | Remove note tooltip viewing timeout |
| 42 | S | Auto payment setting info in About Transaction Type |
| 43 | S | Improve animations when "Remove animations" OS setting enabled |
| 44 | S | Increase contrast of some colors and upcoming spending progress bar |
| 45 | S | Increase contrast of flashing transaction background |
| 47 | S | Automatic backup date check on app resume |
| 48 | S | Auto-apply filters after navigating to All Spending via totals banner |
| 49 | S | Improve bottom padding safe area for reserved-space devices |
| 50 | S | Fix bottom safe area with system bottom navigation buttons |
| 51 | S | Remove bottom corner radius on bottom buttons |
| 52 | S | Bottom buttons tertiary color if not final one |
| 53 | S | Improve preview demo banner UI spacing |
| 55 | M | Update translations |
| 56 | M | Category Icon Packs |
| 58 | M | Customize More Page (reorder/disable shortcuts) |
| 59 | M | Settings Revamp |
| 60 | M | Add Transaction Flow (customize order and prompts) |
| 61 | M | Balance Transfer Page |
| 62 | M | Pin Transactions |
| 63 | S | Sort Transactions in Search list |

## 6.0.0 (112)

**S (~78):** 5 Date format setting · 6 Date selector type · 7 Extended number format settings · 8 Automatic decimal placement · 9 Biometrics auto lock after app closed · 10 Improved biometric unlocking flow · 11 Amount totals colored style · 14 Left-handed access · 15 Scroll behavior · 16 Gray theme color · 17 Font scale setting · 19 Animated budget container setting · 20 Prompt for upcoming transaction amount when paid · 25 Improved icon selection · 27 Fix default font vertical offset · 28 Default font for all languages · 29 Font/text layout and vertical spacing · 30 Fallback font for currency symbols · 31 Safe area performance/calculations · 32 Scroll to top/bottom in large lists · 33 Navigation bar layout rendering · 35 FAB rendering on all pages · 36 Tab bar selection UI · 37 Dropdown menu action selection · 38 Merge/convert info popup animations · 40 Category icon background shapes · 42 Display transaction entry setting in transaction · 43 Subcategory icon in transaction entry · 48 Selectable items bottom sheet in Add Transaction · 49 Swipe between dates in Add Transaction · 50 Scroll to selected horizontal list · 53 "and"/"or" operators for title/note filters · 54 Sort transactions in Search + monthly list · 55 Export transactions in Search · 58 Search titles by category name · 59 Improved editing of selected transactions · 60 Include/exclude toggle when editing selected amount · 61 Edit note on all selected transactions · 63 Copy/paste calculations · 65 Hard-exclude archived items from selectable lists · 68 Correct total balance page · 70 Pages Framework text overflow · 73 Improved overflow behavior for text · 74 Auto scrolling when rearranging · 77 New progress bar style · 78 New date/time picker style · 80 Currency symbol-vs-code format · 81 Subcategory filter for all transaction budgets · 84 Budget page sorting transactions · 85 Custom exchange rate when creating transfer · 87 Pinned transactions list layout type · 88 Pinned transactions home section · 90 Monthly list custom total type · 92 Calendar: add transaction on double press · 93 Calendar: net/day total toggle · 94 Improve calendar page performance and layouts · 97 Improved subcategory filters · 98 Expand all filters · 101 Subcategory spending summary · 102 Remaining-amount for repetitive transactions with end date · 104 Decimal places editing flow · 107 Homepage banner settings · 108 Overdue transactions warning banner · 109 Home page statistic totals UI · 110 Heatmap long-press → settings · 111 Primary account behavior setting · 112 Line graph settings · 114 More page shortcuts (FAQ/all/search/Bill Splitter) · 115 Edit-page settings popup · 117 CSV discard-changes warning · 118 CSV column selection · 120 CSV custom date format · 122 Dropdown settings UI · 128 Title recommendation algorithm · 129 Subcategories prioritized in auto titles · 130 UI for titles with subcategory relationships · 131 Notification tap → highlight in upcoming page · 132 Optimized notification scheduling · 135 Experimental features section

**M (32):** 4 Revamp/organize settings page · 21 App loading performance · 22 Transaction list interaction performance · 23 Resizing performance · 39 Category icon packs · 41 Custom transaction layouts (compact/large) · 44 Group transfer transactions together · 45 Transaction row entry interactions setting · 46 Custom add transaction flow · 47 Disable/reorder add-transaction prompts · 51 Bi-weekly/quarterly repeat options + tutorial · 52 Excluded-from-totals filter · 67 New balance transfer page · 72 Help/guide text throughout app · 75 Bottom sheet interaction + onboarding overlay hints · 76 Subscription page graph visual · 82 Archive accounts · 86 Pinned transactions (long press + button) · 95 Custom filters in monthly total banners · 99 All Spending Summary improvements · 100 Average spending statistics · 103 Accounts list page · 105 Per-account custom cycle · 106 Group accounts by color with grouped totals · 113 Reorder/disable More page + sidebar shortcuts · 116 Category grid drag-and-drop · 119 CSV import through Google Drive · 121 Unstandardized CSV auto-detection (semicolons) · 123 New onboarding tutorial + highlight overlay · 124 FAQ/Guide links

**L (3):** 3 Improved data sync algorithm and reliability · 91 Calendar page (daily/monthly totals, banner, filter, search) · 137 Calendar Page (headline — same feature as 91)
