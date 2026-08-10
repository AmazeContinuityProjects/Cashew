# Changelog

## 6.6.0

- Improve home screen page layout and resizing Android
- Improve sizing of category icons in grid layout based on screen zoom
- Improve transaction type information popup
- Improve layout spacing of long-term loan/goal summary container
- Fix incorrect statistic totals when including income in a spending budget/including expense in a savings budget
- Tap "Today" in the budget page progress bar to view more information about the current period
- Add ability to export selected transaction references with app links
- On first sync/login of a device, settings now restored
- Improve message parsing automation template save changes
- Improve message parsing automation setup feedback on selected amount
- Add ability to skip setting the time when bulk editing the date of selected transactions
- Fix ordering of categories when setting category spending/saving goals
- Fix issue with full screen sidebar navigation
- Fix action button position too low when using full screen
- System level preference for animations longer overwrites Animations & Motion setting

### Changelog display
- Automatically displays only for major or minor versions, not patch versions

## 6.5.0

- Significant home page performance improvements
- Unload heavy animations when not visible to increase performance
- Improved performance of opening/closing navigation animations
- Add subcategory selection for transfer and correct balance page
- When in full screen (landscape), defaults to first enabled tab page if reordered
- Improve row layout of transaction entry chips to fill remaining space
- Fixed back button behavior before exiting app — now defaults to navigating to first enabled tab/page before exiting (instead of always home)
- Fix add transaction prompts: will now prompt for subcategory if only the main category is set by the title
- Fix add transaction prompts: properly skip the main category selection if set by the title
- Fix category icons not properly rendering in change transfer transactions popup
- Fix category/subcategory selection popup not fully expanding to full height initially
- Improve keyboard autofocus when app initially launched Android
- Improve keyboard text input character detection when entering amounts/calculations
- Improve general bottom sheet resizing and keyboard dismissal
- Change opacity of exchange rate when creating a transfer depending on the relevance
- Home screen widgets now always update when data changes
- Force update home screen widgets when general settings changed
- Add guide for configuring system home screen widgets when opening the app via a widget
- When long-term loan is fully paid, show check mark icon in tag if percentage is visible
- Improve default naming scheme for transactions when partially paying a one-time loan
- Improve Bill Splitter UI layout and global on-loan multiplier
- Auto switch loan tabs creation action
- Fixed editing archived subcategories always defaulted to non-archived status
- Fix homepage upcoming section filters to be "future days" rather than "previous days"
- Fix line graph side labels overlapping
- Fix grouped transfers and decimal precision for amounts
- Fix certain onboarding hints appearing at incorrect times
- Fix sorting long-term loans default selection
- Fix subcategory selection contrast when certain category colors are used
- Fix chip selector color contrast
- Fix starting value of home page spending graph to match all time net worth
- Fix default font sizing
- Fix text span font sizing when scaled
- Fix vertical layout text centering for inputs and headers
- Fix currency selector layout
- Fix default selected account when opening transfer page from edit account page
- Fix upcoming notifications not properly scheduled after updating scheduled transaction details
- Fix sync automatically after every change for web
- Improve background with transaction entry note tooltip
- Improve padding for note tooltip
- Remove note tooltip viewing timeout
- Add auto payment setting information in About Transaction Type
- Improve animations when "Remove animations" operating system setting enabled
- Increase contrast of some colors and upcoming spending progress bar
- Increase contrast of flashing transaction background color after edit/creation
- Improve "Intelligence" settings layout and implementation
- Automatic backup date check every time app is resumed, rather than just initial launch
- Automatically apply filters after navigating to the All Spending Summary page through the total amounts banner
- Improve bottom padding safe area and spacing for devices with reserved space
- Fix bottom safe area layout when using system bottom navigation buttons
- Remove bottom corner radius on bottom buttons
- Bottom buttons are tertiary color if not the final one (i.e. Select Category vs. Add Transaction)
- Improve preview demo banner UI spacing
- Force delete all data when exiting preview demo (to avoid any later sync issues)
- Update translations

### Category Icon Packs
- Customize the style of all category icons

### Home Screen Widgets
- Budget and accounts widgets

### Customize More Page
- Reorder and disable page shortcuts on the More page

### Settings Revamp
- Added and organized new app settings for extra customization

### Add Transaction Flow
- Customize the order and prompts when creating a transaction

### Balance Transfer Page
- New transfer balance page

### Pin Transactions
- Pin commonly used transactions for quick duplication (long press + button)

### Sort Transactions
- Sort transactions in the "Search" list by date created, date updated, amount, name

### Custom Transaction Layout
- Customize transaction list layout

## 6.0.0

- Significant UI and layout improvements
- Many bug fixes
- Improved data sync algorithm and reliability
- Revamp and organize settings page
- Date format setting
- Date selector type setting
- Improved and added number format settings
- Automatic decimal placement setting
- Biometrics auto lock after app closed
- Improved biometric unlocking flow
- Amount totals colored style setting
- Haptic feedback interaction settings
- Edit navigation bar tab setting
- Left-handed access setting
- Scroll behavior setting
- Add gray theme color
- Font scale setting
- Support custom font files
- Animated budget container setting (can significantly increase performance if disabled)
- Prompt for upcoming transaction amount when paid setting
- Improved app loading performance
- Improved performance when interacting with transaction lists
- Improved performance resizing
- Improved UI colors
- Improved icon selection
- Improved keyboard
- Fixed default font vertical offset
- Support default font for all languages
- Improve font and text layout and vertical spacing
- Add fallback font for missing currency symbols
- Improved safe area performance and calculations
- Improved scroll to bottom/top in large lists
- Improved navigation bar layout rendering
- New floating navigation bar option Android
- Improved FAB rendering on all pages
- Improved and recreated tab bar selection UI component
- Improved and recreated dropdown menu action selection
- Added animations for merge/convert into subcategory info popups
- Category icon packs
- Category icon background shapes
- Custom transaction layouts: compact and large
- Display transaction entry setting in transaction
- Use subcategory icon instead of primary in transaction entry setting
- Group transfer transactions together
- Transaction row entry interactions setting: action button/tap to expand
- Custom add transaction flow and prompts
- Disable and reorder prompts when adding a transaction
- Selectable items bottom sheet list in Add Transaction page when more than listed
- Swipe between dates to quickly change when adding a transaction
- Fixed scroll to selected horizontal list when loaded
- Add bi-weekly and quarterly repeat options and tutorial for selecting recurrence
- Excluded from totals transactions filter
- Filter "Notes contains" and "Title contains" using "and" / "&&" or "or" / "||"
- Sort transactions in Search transactions page and monthly list page
- Export transactions directly in Search transactions page
- Significantly improved search algorithm with multiple languages and Latin character conversion
- Added debug logging shortcut in About app page
- Search titles by category name and title when editing
- Improved editing selected transactions
- Edit include/exclude toggle when editing the amount of selected transactions
- Edit note on all selected transactions
- Evaluate a partial calculation when entering amounts
- Support copying and pasting calculations when entering amounts
- Improved archiving/hiding of budgets, goals, long-term loans
- Completely removed archived items from selectable lists
- Improved UI when item is archived and editing full list
- New balance transfer page
- New correct total balance page
- Improved Pages Frame
- Pages Framework to better support text overflow
- Add Page Info section and page framework support
- Add help and guide text throughout application
- Improved overflow behavior for text
- Improved auto scrolling when rearranging items
- Improved bottom sheet interaction and onboarding UI guide and overlay hints
- Added subscription page graph visual
- New progress bar style
- New date and time picker style
- Net total style setting: colorful/simple
- Custom currency number format: symbol/currency code
- Subcategory filter support for all transaction budgets
- Ability to archive accounts
- Budget spending limit total type
- Budget page sorting transactions
- Custom exchange rate when creating a transfer
- Pinned transactions (long press + button)
- Pinned transactions UI layout list type
- Pinned transactions home page section
- Merged common/frequent transactions feature with pinned transactions
- Transactions monthly list page custom total type setting
- Calendar page daily total, monthly total banner, filter and search support
- Calendar page add transaction on selected day with a double press
- Calendar page net spending total / day total toggle
- Improve calendar page performance and layouts
- Custom filters of transactions to include in monthly total banners
- Range filters can be set to dates
- Improved subcategory filters
- Expand all filters to see all without scrolling horizontally
- Improve All Spending Summary page and interactions
- Add average spending statistics to All Spending Summary page
- Improve subcategory spending summary
- Show amount remaining repetitive transactions when an end date is provided
- Accounts list page
- Improved editing decimal places flow for accounts
- Account summary statistics page supports custom cycle for each account
- Ability to group accounts by color and view grouped totals in the home page accounts list
- Improve homepage banner settings
- Add homepage overdue transactions warning banner if there are transactions past due
- Improved UI of home page statistic totals
- Long pressing heatmap on homepage opens heatmap settings
- Set primary account behavior setting for accounts list home page section
- Improve line graph settings on homepage
- Reorder and disable shortcuts on More page and full screen sidebar navigation
- Add page shortcuts to More page: FAQ, all transaction page, search transaction page, Bill Splitter
- Moved edit page-specific settings to separate popup in More page
- Refactor category grid selection and drag and drop to rearrange grid
- Added discard changes warning when importing a CSV
- Improve column selection when importing a CSV
- Allow CSV files to be imported through Google Drive
- Improve custom date format when importing CSV
- Auto detection and support for unstandardized CSV formats, such as semicolon separated entries
- Improve dropdown settings UI component
- New onboarding tutorial and feature highlight overlay
- Add FAQ/Guide informational links throughout interface
- New budget, accounts, income/expense home screen widget Android
- New layout widgets to reflect custom theme color
- Custom theme color for home screen widgets Android
- Improve title recommendation algorithm
- Subcategories now prioritized over main categories when automatically creating titles
- Improve UI for titles with subcategory relationships
- When tapping upcoming transaction notification, it will highlight in the upcoming transaction page list
- Optimized notification scheduling
- Improved automatically pay upcoming, repetitive, subscription transactions queries
- App Link flow improvements
- Experimental features section
- Add transactions with AI (Cashew Intelligence) experimental feature (disabled by default)
- Calendar Page: View transactions on a calendar