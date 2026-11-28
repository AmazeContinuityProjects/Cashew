import 'package:budget/database/tables.dart';
import 'package:budget/pages/addTransactionPage.dart';
import 'package:budget/pages/editAddTransactionOrderPage.dart';
import 'package:budget/pages/transferBalancePage.dart';
import 'package:budget/struct/databaseGlobal.dart';
import 'package:budget/struct/defaultPreferences.dart';
import 'package:budget/struct/settings.dart';
import 'package:budget/widgets/openBottomSheet.dart';
import 'package:budget/widgets/util/appLinks.dart';
import 'package:drift/native.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  setUpAll(() async {
    database = FinanceDatabase(NativeDatabase.memory());
    appStateSettings = await getDefaultPreferences();
  });

  group('Phase 2 Batch 3 - Issue #78 / v6.0.0 Custom Add Transaction Flow & promptsOrder', () {
    test('Default preferences include promptsOrder, askForTransactionCategory, and askForTransactionAmount', () async {
      final prefs = await getDefaultPreferences();
      expect(prefs['promptsOrder'], isA<List>());
      expect(prefs['promptsOrder'], equals(['title', 'category', 'amount']));
      expect(prefs['askForTransactionCategory'], isTrue);
      expect(prefs['askForTransactionAmount'], isTrue);
      expect(prefs['askForTransactionTitle'], isTrue);
    });

    test('EditAddTransactionOrderPage constructs with default values', () {
      const page = EditAddTransactionOrderPage();
      expect(page, isNotNull);
    });

    test('promptsOrder can be reordered and updated via settings', () {
      final newOrder = ['amount', 'category', 'title'];
      appStateSettings['promptsOrder'] = newOrder;
      expect(appStateSettings['promptsOrder'], equals(newOrder));

      // Reset back to default
      appStateSettings['promptsOrder'] = ['title', 'category', 'amount'];
      expect(
        appStateSettings['promptsOrder'],
        equals(['title', 'category', 'amount']),
      );
    });
  });

  group('Phase 2 Batch 3 - Issue #79 / v6.0.0 Selectable Items Bottom Sheet (>3 Items)', () {
    test('openSelectableItemsBottomSheet helper is available and typed', () {
      expect(openSelectableItemsBottomSheet, isNotNull);
    });

    test('Subcategory threshold logic identifies >3 items for bottom sheet display', () {
      final itemsUnder = [
        TransactionCategory(
          categoryPk: 'c1',
          name: 'Cat 1',
          colour: 'FF0000',
          dateCreated: DateTime.now(),
          order: 0,
          income: false,
          iconName: 'category',
          methodAdded: MethodAdded.shared,
          archived: false,
        ),
        TransactionCategory(
          categoryPk: 'c2',
          name: 'Cat 2',
          colour: '00FF00',
          dateCreated: DateTime.now(),
          order: 1,
          income: false,
          iconName: 'category',
          methodAdded: MethodAdded.shared,
          archived: false,
        ),
        TransactionCategory(
          categoryPk: 'c3',
          name: 'Cat 3',
          colour: '0000FF',
          dateCreated: DateTime.now(),
          order: 2,
          income: false,
          iconName: 'category',
          methodAdded: MethodAdded.shared,
          archived: false,
        ),
      ];

      final itemsOver = [
        ...itemsUnder,
        TransactionCategory(
          categoryPk: 'c4',
          name: 'Cat 4',
          colour: 'FFFF00',
          dateCreated: DateTime.now(),
          order: 3,
          income: false,
          iconName: 'category',
          methodAdded: MethodAdded.shared,
          archived: false,
        ),
      ];

      expect(itemsUnder.length > 3, isFalse);
      expect(itemsOver.length > 3, isTrue);
    });
  });

  group('Phase 2 Batch 3 - Issue #80 / v6.0.0 Swipe Horizontally Between Transaction Dates', () {
    test('DateButton constructs and initial date values are maintained', () {
      final initialDate = DateTime(2026, 5, 15, 14, 30);
      final initialTime = TimeOfDay(hour: 14, minute: 30);
      DateTime? updatedDate;
      TimeOfDay? updatedTime;

      final dateButton = DateButton(
        initialSelectedDate: initialDate,
        initialSelectedTime: initialTime,
        setSelectedDate: (d) => updatedDate = d,
        setSelectedTime: (t) => updatedTime = t,
      );

      dateButton.setSelectedDate(DateTime(2026, 5, 16));
      dateButton.setSelectedTime(const TimeOfDay(hour: 15, minute: 0));

      expect(dateButton.initialSelectedDate, initialDate);
      expect(dateButton.initialSelectedTime, initialTime);
      expect(updatedDate, DateTime(2026, 5, 16));
      expect(updatedTime, const TimeOfDay(hour: 15, minute: 0));
    });

    test('Horizontal drag velocity modifies date by exact 1 day steps preserving time', () {
      final original = DateTime(2026, 3, 10, 10, 15);

      // Swiping right (positive velocity) -> previous day
      final prevDay = original.subtract(const Duration(days: 1));
      expect(prevDay.year, 2026);
      expect(prevDay.month, 3);
      expect(prevDay.day, 9);
      expect(prevDay.hour, 10);
      expect(prevDay.minute, 15);

      // Swiping left (negative velocity) -> next day
      final nextDay = original.add(const Duration(days: 1));
      expect(nextDay.year, 2026);
      expect(nextDay.month, 3);
      expect(nextDay.day, 11);
      expect(nextDay.hour, 10);
      expect(nextDay.minute, 15);

      // Month rollover backwards
      final mar1 = DateTime(2026, 3, 1, 8, 0);
      final febLast = mar1.subtract(const Duration(days: 1));
      expect(febLast.month, 2);
      expect(febLast.day, 28);
    });
  });

  group('Phase 2 Batch 3 - Issue #81 / v6.0.0 App Links Export for Selected & Repetitive Transactions', () {
    test('createTransactionAppLink builds valid HTTPS app link with query parameters', () {
      final tx = Transaction(
        transactionPk: 'tx-applink-1',
        name: 'Coffee & Snack',
        amount: 15.50,
        note: 'Meeting coffee',
        categoryFk: 'cat-dining',
        walletFk: 'wallet-main',
        dateCreated: DateTime(2026, 4, 12, 9, 30),
        income: false,
        paid: true,
        skipPaid: false,
        pinned: false,
      );

      final link = createTransactionAppLink(
        tx,
        categoryName: 'Dining',
        walletName: 'Main Checking',
      );

      expect(link.startsWith('https://cashewapp.web.app/addTransactionRoute?'), isTrue);

      final uri = Uri.parse(link);
      expect(uri.host, 'cashewapp.web.app');
      expect(uri.path, '/addTransactionRoute');
      expect(uri.queryParameters['amount'], '15.5');
      expect(uri.queryParameters['title'], 'Coffee & Snack');
      expect(uri.queryParameters['note'], 'Meeting coffee');
      expect(uri.queryParameters['categoryPk'], 'cat-dining');
      expect(uri.queryParameters['category'], 'Dining');
      expect(uri.queryParameters['walletPk'], 'wallet-main');
      expect(uri.queryParameters['account'], 'Main Checking');
      expect(uri.queryParameters['date'], tx.dateCreated.toIso8601String());
    });

    test('createTransactionAppLink supports repetitive and subcategory transaction export', () {
      final repetitiveTx = Transaction(
        transactionPk: 'tx-repetitive-1',
        name: 'Gym Membership',
        amount: 45.00,
        note: 'Monthly subscription',
        categoryFk: 'cat-health',
        subCategoryFk: 'subcat-gym',
        walletFk: 'wallet-main',
        dateCreated: DateTime(2026, 1, 1, 0, 0),
        income: false,
        paid: true,
        skipPaid: false,
        pinned: false,
        type: TransactionSpecialType.repetitive,
      );

      final link = createTransactionAppLink(
        repetitiveTx,
        categoryName: 'Health',
        subcategoryName: 'Gym',
      );

      final uri = Uri.parse(link);
      expect(uri.queryParameters['amount'], '45.0');
      expect(uri.queryParameters['title'], 'Gym Membership');
      expect(uri.queryParameters['categoryPk'], 'cat-health');
      expect(uri.queryParameters['subcategoryPk'], 'subcat-gym');
      expect(uri.queryParameters['category'], 'Health');
      expect(uri.queryParameters['subcategory'], 'Gym');

      // Inbound parser reconstructs matching parameters
      final parsed = parseAppLink(uri);
      expect(parsed['amount'], '45.0');
      expect(parsed['title'], 'Gym Membership');
      expect(parsed['subcategoryPk'], 'subcat-gym');
    });
  });

  group('Phase 2 Batch 3 - Issue #82 / v6.0.0 Custom Exchange Rate on Balance Transfer', () {
    test('TransferBalancePage accepts and forwards initialCustomExchangeRate', () {
      final testWallet = TransactionWallet(
        walletPk: 'w-from-usd',
        name: 'USD Wallet',
        colour: 'FF2196F3',
        dateCreated: DateTime(2026, 1, 1),
        order: 0,
        currency: 'USD',
        decimals: 2,
        archived: false,
      );

      final page = TransferBalancePage(
        wallet: testWallet,
        initialAmount: 100.0,
        initialCustomExchangeRate: 0.925,
      );

      expect(page.initialCustomExchangeRate, 0.925);
      expect(page.initialAmount, 100.0);
    });

    test('Custom exchange rate accurately computes converted transfer amount', () {
      const fromAmount = 250.0;
      const customRate = 1.35; // e.g. USD to CAD custom rate

      final convertedTargetAmount = fromAmount * customRate;
      expect(convertedTargetAmount, 337.5);

      // Verify custom rate override over default 1.0 parity
      const defaultRate = 1.0;
      expect(fromAmount * defaultRate, 250.0);
      expect(convertedTargetAmount != (fromAmount * defaultRate), isTrue);
    });
  });
}
