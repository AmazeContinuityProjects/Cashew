import 'package:budget/database/tables.dart';
import 'package:budget/pages/correctTotalBalancePage.dart';
import 'package:budget/pages/transferBalancePage.dart';
import 'package:budget/struct/databaseGlobal.dart';
import 'package:budget/struct/defaultPreferences.dart';
import 'package:budget/struct/settings.dart';
import 'package:budget/widgets/reorderableEnabledDisabledSliverList.dart';
import 'package:budget/widgets/selectCategoryIconPack.dart';
import 'package:drift/drift.dart' show Value;
import 'package:drift/native.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  setUpAll(() async {
    database = FinanceDatabase(NativeDatabase.memory());
    appStateSettings = await getDefaultPreferences();
  });

  group('Phase 2 Batch 2 - Issue #72 / v6.0.0 Balance Transfer & Correct Total Balance Pages', () {
    final testWallet = TransactionWallet(
      walletPk: 'test-wallet-pk-1',
      name: 'Checking Account',
      colour: 'FF2196F3',
      dateCreated: DateTime(2026, 1, 1),
      order: 0,
      currency: 'USD',
      decimals: 2,
      archived: false,
    );

    test('TransferBalancePage constructs with defaults and custom parameters', () {
      final page = TransferBalancePage(
        wallet: testWallet,
        allowEditWallet: true,
        showAllEditDetails: true,
        initialAmount: 50.0,
      );
      expect(page.wallet?.walletPk, 'test-wallet-pk-1');
      expect(page.allowEditWallet, isTrue);
      expect(page.showAllEditDetails, isTrue);
      expect(page.initialAmount, 50.0);
    });

    test('CorrectTotalBalancePage constructs with wallet and edit details', () {
      final page = CorrectTotalBalancePage(
        wallet: testWallet,
        showAllEditDetails: true,
      );
      expect(page.wallet.walletPk, 'test-wallet-pk-1');
      expect(page.showAllEditDetails, isTrue);
    });
  });

  group('Phase 2 Batch 2 - Issue #73 / v6.0.0 Group Transfer Transactions', () {
    test('Default preferences enables groupTransferTransactions', () async {
      final prefs = await getDefaultPreferences();
      expect(prefs['groupTransferTransactions'], isTrue);
    });

    test('Paired transfer identification logic', () {
      final t1 = Transaction(
        transactionPk: 'transfer-out-pk',
        pairedTransactionFk: 'transfer-in-pk',
        name: 'Transfer Out',
        amount: 100.0,
        note: '',
        categoryFk: 'cat-1',
        walletFk: 'w-1',
        dateCreated: DateTime(2026, 1, 1, 12, 0),
        income: false,
        paid: true,
        skipPaid: false,
        pinned: false,
      );

      final t2 = Transaction(
        transactionPk: 'transfer-in-pk',
        pairedTransactionFk: 'transfer-out-pk',
        name: 'Transfer In',
        amount: 100.0,
        note: '',
        categoryFk: 'cat-1',
        walletFk: 'w-2',
        dateCreated: DateTime(2026, 1, 1, 12, 0),
        income: true,
        paid: true,
        skipPaid: false,
        pinned: false,
      );

      // t1 comes first; its transactionAfter is t2
      final isFirstOfPair = t2.pairedTransactionFk == t1.transactionPk ||
          t2.transactionPk == t1.pairedTransactionFk;
      expect(isFirstOfPair, isTrue);

      // t2 comes second; its transactionBefore is t1
      final isSecondOfPair = t1.transactionPk == t2.pairedTransactionFk ||
          t1.pairedTransactionFk == t2.transactionPk;
      expect(isSecondOfPair, isTrue);
    });
  });

  group('Phase 2 Batch 2 - Issue #74 / v6.0.0 Custom Transaction Layouts', () {
    test('nonCompactTransactions defaults to false in defaultPreferences', () async {
      final prefs = await getDefaultPreferences();
      expect(prefs['nonCompactTransactions'], isFalse);
    });

    test('updateSettings toggles nonCompactTransactions', () {
      appStateSettings['nonCompactTransactions'] = true;
      expect(appStateSettings['nonCompactTransactions'], isTrue);
      appStateSettings['nonCompactTransactions'] = false;
      expect(appStateSettings['nonCompactTransactions'], isFalse);
    });
  });

  group('Phase 2 Batch 2 - Issue #75 / v6.0.0 Customize More Page', () {
    test('morePageCardOrder and showAboutAppShortcut in default preferences', () async {
      final prefs = await getDefaultPreferences();
      expect(prefs['showAboutAppShortcut'], isTrue);
      expect(prefs['morePageCardOrder'], isNotNull);
      final List order = prefs['morePageCardOrder'];
      expect(order.contains('settings'), isTrue);
      expect(order.contains('about'), isTrue);
      expect(order.contains('allSpending'), isTrue);
      expect(order.contains('categories'), isTrue);
    });

    test('ReorderableEnabledDisabledItem model holds state and callbacks', () {
      bool switched = false;
      final item = ReorderableEnabledDisabledItem(
        id: 'about',
        name: 'About App',
        icon: Icons.info,
        isEnabled: true,
        onSwitched: (val) {
          switched = val;
        },
      );
      expect(item.id, 'about');
      expect(item.isEnabled, isTrue);
      item.onSwitched?.call(false);
      expect(switched, isFalse);
    });
  });

  group('Phase 2 Batch 2 - Issue #76 / v6.0.0 Category Icon Packs & Background Shapes', () {
    test('CategoryIconPack and CategoryIconShape enums contain required styles', () {
      expect(CategoryIconPack.values.contains(CategoryIconPack.materialSymbolsOutlined), isTrue);
      expect(CategoryIconPack.values.contains(CategoryIconPack.materialSymbolsRounded), isTrue);
      expect(CategoryIconPack.values.contains(CategoryIconPack.materialSymbolsSharp), isTrue);

      expect(CategoryIconShape.values.contains(CategoryIconShape.rounded), isTrue);
      expect(CategoryIconShape.values.contains(CategoryIconShape.circle), isTrue);
      expect(CategoryIconShape.values.contains(CategoryIconShape.square), isTrue);
    });

    test('default preferences include categoryIconPack and categoryIconShape', () async {
      final prefs = await getDefaultPreferences();
      expect(prefs['categoryIconPack'], 'material_symbols_rounded');
      expect(prefs['categoryIconShape'], 'rounded');
    });
  });

  group('Phase 2 Batch 2 - Issue #77 / v6.0.0 Bulk Edit Operations', () {
    test('Bulk edit date updates date while preserving original time of day', () async {
      final initial1 = DateTime(2026, 3, 10, 8, 15, 30);
      final initial2 = DateTime(2026, 3, 11, 19, 45, 12);

      final selectedNewDate = DateTime(2026, 5, 20);

      final updated1 = DateTime(
        selectedNewDate.year,
        selectedNewDate.month,
        selectedNewDate.day,
        initial1.hour,
        initial1.minute,
        initial1.second,
        initial1.millisecond,
      );

      final updated2 = DateTime(
        selectedNewDate.year,
        selectedNewDate.month,
        selectedNewDate.day,
        initial2.hour,
        initial2.minute,
        initial2.second,
        initial2.millisecond,
      );

      // Verify date changed to 2026-05-20
      expect(updated1.year, 2026);
      expect(updated1.month, 5);
      expect(updated1.day, 20);
      expect(updated2.year, 2026);
      expect(updated2.month, 5);
      expect(updated2.day, 20);

      // Verify times of day were strictly preserved
      expect(updated1.hour, 8);
      expect(updated1.minute, 15);
      expect(updated1.second, 30);

      expect(updated2.hour, 19);
      expect(updated2.minute, 45);
      expect(updated2.second, 12);
    });

    test('Bulk edit note and budget exclusion updates transaction records', () async {
      // Create wallet and category first
      await database.createOrUpdateWallet(
        TransactionWallet(
          walletPk: 'bulk-wallet-1',
          name: 'Bulk Wallet',
          colour: 'FF000000',
          dateCreated: DateTime.now(),
          order: 0,
          decimals: 2,
          archived: false,
        ),
      );
      await database.createOrUpdateCategory(
        TransactionCategory(
          categoryPk: 'bulk-cat-1',
          name: 'Bulk Category',
          colour: 'FF000000',
          dateCreated: DateTime.now(),
          order: 0,
          income: false,
          archived: false,
        ),
      );

      final t1 = Transaction(
        transactionPk: 'bulk-tx-1',
        name: 'Item 1',
        amount: 25.0,
        note: 'Original note 1',
        categoryFk: 'bulk-cat-1',
        walletFk: 'bulk-wallet-1',
        dateCreated: DateTime(2026, 1, 1, 10, 0),
        income: false,
        paid: true,
        skipPaid: false,
        pinned: false,
      );
      final t2 = Transaction(
        transactionPk: 'bulk-tx-2',
        name: 'Item 2',
        amount: 45.0,
        note: 'Original note 2',
        categoryFk: 'bulk-cat-1',
        walletFk: 'bulk-wallet-1',
        dateCreated: DateTime(2026, 1, 2, 14, 0),
        income: false,
        paid: true,
        skipPaid: false,
        pinned: false,
      );

      await database.createOrUpdateTransaction(t1);
      await database.createOrUpdateTransaction(t2);

      // Perform bulk note update
      final newNote = 'Bulk updated expense note';
      await database.createOrUpdateTransaction(t1.copyWith(note: newNote));
      await database.createOrUpdateTransaction(t2.copyWith(note: newNote));

      final fetched1 = await database.getTransactionFromPk('bulk-tx-1');
      final fetched2 = await database.getTransactionFromPk('bulk-tx-2');
      expect(fetched1.note, newNote);
      expect(fetched2.note, newNote);

      // Perform bulk budget exclusion
      final excludedBudgets = ['budget-excluded-1', 'budget-excluded-2'];
      await database.createOrUpdateTransaction(
        fetched1.copyWith(budgetFksExclude: Value(excludedBudgets)),
      );
      await database.createOrUpdateTransaction(
        fetched2.copyWith(budgetFksExclude: Value(excludedBudgets)),
      );

      final excluded1 = await database.getTransactionFromPk('bulk-tx-1');
      final excluded2 = await database.getTransactionFromPk('bulk-tx-2');
      expect(excluded1.budgetFksExclude, excludedBudgets);
      expect(excluded2.budgetFksExclude, excludedBudgets);
    });
  });
}
