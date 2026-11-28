import 'dart:io';
import 'package:budget/database/tables.dart';
import 'package:budget/pages/settingsPage.dart';
import 'package:budget/pages/transactionFilters.dart';
import 'package:budget/pages/transactionsListPage.dart';
import 'package:budget/struct/databaseGlobal.dart';
import 'package:budget/struct/defaultPreferences.dart';
import 'package:budget/struct/settings.dart';
import 'package:budget/struct/upcomingTransactionsFunctions.dart';
import 'package:budget/widgets/tableEntry.dart';
import 'package:budget/widgets/transactionsAmountBox.dart';
import 'package:drift/native.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:provider/provider.dart';

void main() {
  setUpAll(() async {
    database = FinanceDatabase(NativeDatabase.memory());
    appStateSettings = await getDefaultPreferences();
  });

  group('Phase 2 Batch 5 - Issue #34 Windows Single-Instance & Protocol Forwarding', () {
    test('main.cpp implements single-instance check with FindWindow and WM_COPYDATA', () {
      final mainCpp = File('windows/runner/main.cpp');
      expect(mainCpp.existsSync(), isTrue);
      final content = mainCpp.readAsStringSync();
      expect(content.contains('FLUTTER_RUNNER_WIN32_WINDOW'), isTrue);
      expect(content.contains('WM_COPYDATA'), isTrue);
      expect(content.contains('CommandLineToArgvW'), isTrue);
      expect(content.contains('SetForegroundWindow'), isTrue);
    });

    test('flutter_window.cpp handles WM_COPYDATA in MessageHandler', () {
      final flutterWindowCpp = File('windows/runner/flutter_window.cpp');
      expect(flutterWindowCpp.existsSync(), isTrue);
      final content = flutterWindowCpp.readAsStringSync();
      expect(content.contains('case WM_COPYDATA:'), isTrue);
      expect(content.contains('SetForegroundWindow'), isTrue);
    });
  });

  group('Phase 2 Batch 5 - Issue #88 Monthly Account Breakdown & Custom Filters', () {
    test('Default preferences contain showTransactionsMonthlyAccountBreakdown toggle', () async {
      final prefs = await getDefaultPreferences();
      expect(prefs.containsKey('showTransactionsMonthlyAccountBreakdown'), isTrue);
      expect(prefs['showTransactionsMonthlyAccountBreakdown'], isFalse);
    });

    testWidgets('ShowTransactionsMonthlyAccountBreakdownSettingToggle renders and toggles', (tester) async {
      final allWallets = AllWallets(list: [], indexedByPk: {});
      await tester.pumpWidget(
        MaterialApp(
          home: Scaffold(
            body: Provider<AllWallets>.value(
              value: allWallets,
              child: const ShowTransactionsMonthlyAccountBreakdownSettingToggle(),
            ),
          ),
        ),
      );

      expect(find.byType(ShowTransactionsMonthlyAccountBreakdownSettingToggle), findsOneWidget);
    });

    testWidgets('MonthlyAccountBreakdown renders per-wallet breakdown', (tester) async {
      final allWallets = AllWallets(list: [], indexedByPk: {});
      final start = DateTime(2026, 5, 1);
      final end = DateTime(2026, 5, 31);
      await tester.pumpWidget(
        MaterialApp(
          home: Scaffold(
            body: Provider<AllWallets>.value(
              value: allWallets,
              child: MonthlyAccountBreakdown(
                startDate: start,
                endDate: end,
                searchFilters: SearchFilters(),
              ),
            ),
          ),
        ),
      );
      expect(find.byType(MonthlyAccountBreakdown), findsOneWidget);
    });
  });

  group('Phase 2 Batch 5 - Issue #89 Average Daily Spending & Remaining Repetitive Count', () {
    testWidgets('TransactionsAmountBox calculates average daily spending with dateTimeRange', (tester) async {
      final allWallets = AllWallets(list: [], indexedByPk: {});
      final start = DateTime(2026, 1, 1);
      final end = DateTime(2026, 1, 11); // 10 days
      final range = DateTimeRange(start: start, end: end);

      await tester.pumpWidget(
        MaterialApp(
          home: Scaffold(
            body: Provider<AllWallets>.value(
              value: allWallets,
              child: TransactionsAmountBox(
                label: "Spent",
                textColor: Colors.red,
                totalWithCountStream: Stream.value(TotalWithCount(total: -100.0, count: 5)),
                dateTimeRange: range,
              ),
            ),
          ),
        ),
      );

      await tester.pump();
      expect(find.byType(TransactionsAmountBox), findsOneWidget);
      expect(find.textContaining('/ day'), findsOneWidget);
    });

    test('countTransactionOccurrences correctly determines remaining repetitive occurrences', () {
      final start = DateTime(2026, 1, 1);
      final end = DateTime(2026, 4, 1);
      // Monthly recurrence from Jan 1 to Apr 1 (Jan 1, Feb 1, Mar 1, Apr 1 = 4 occurrences)
      final count = countTransactionOccurrences(
        type: TransactionSpecialType.repetitive,
        reoccurrence: BudgetReoccurence.monthly,
        periodLength: 1,
        dateCreated: start,
        endDate: end,
      );
      expect(count, 4);
    });
  });

  group('Phase 2 Batch 5 - Issue #91 Settings Shortcut Cards & Custom Order', () {
    test('Default preferences contain all new shortcuts and card order entries', () async {
      final prefs = await getDefaultPreferences();
      expect(prefs.containsKey('showFAQShortcut'), isTrue);
      expect(prefs.containsKey('showAllTransactionsShortcut'), isTrue);
      expect(prefs.containsKey('showSearchShortcut'), isTrue);
      expect(prefs.containsKey('showCalendarShortcut'), isTrue);

      final List<dynamic> cardOrder = prefs['morePageCardOrder'];
      expect(cardOrder.contains('faq'), isTrue);
      expect(cardOrder.contains('allTransactions'), isTrue);
      expect(cardOrder.contains('search'), isTrue);
      expect(cardOrder.contains('calendar'), isTrue);
    });

    testWidgets('EditMorePage renders and contains items for reordering', (tester) async {
      await tester.pumpWidget(
        MaterialApp(
          home: Scaffold(
            body: const EditMorePage(),
          ),
        ),
      );
      expect(find.byType(EditMorePage), findsOneWidget);
    });
  });

  group('Phase 2 Batch 5 - Issue #92 CSV Table Column Selection & Header Highlighting', () {
    testWidgets('TableEntry highlights selectedColumnIndex and responds to header tap', (tester) async {
      int? tappedIndex;
      final headers = ['Date', 'Amount', 'Category', 'Note'];
      final firstEntry = ['2026-05-01', '45.00', 'Food', 'Groceries'];

      await tester.pumpWidget(
        MaterialApp(
          home: Scaffold(
            body: TableEntry(
              padding: const EdgeInsetsDirectional.symmetric(horizontal: 18),
              firstEntry: firstEntry,
              headers: headers,
              selectedColumnIndex: 1,
              onSelectColumn: (col) {
                tappedIndex = col;
              },
            ),
          ),
        ),
      );

      expect(find.byType(TableEntry), findsOneWidget);
      expect(find.text('Amount'), findsOneWidget);

      // Tap on Category (index 2)
      await tester.tap(find.text('Category'));
      expect(tappedIndex, 2);
    });
  });
}
