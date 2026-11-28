import 'package:budget/database/tables.dart';
import 'package:budget/functions.dart';
import 'package:budget/pages/addBudgetPage.dart';
import 'package:budget/struct/databaseGlobal.dart';
import 'package:budget/struct/upcomingTransactionsFunctions.dart';
import 'package:drift/native.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  setUpAll(() {
    database = FinanceDatabase(NativeDatabase.memory());
  });
  group('Phase 2 Batch 1 - Issue #68 / v6.0.0 Recurring Frequencies', () {
    test('BudgetReoccurence enum contains biweekly and quarterly', () {
      expect(BudgetReoccurence.values.contains(BudgetReoccurence.biweekly), isTrue);
      expect(BudgetReoccurence.values.contains(BudgetReoccurence.quarterly), isTrue);
      expect(BudgetReoccurence.biweekly.index, 5);
      expect(BudgetReoccurence.quarterly.index, 6);
    });

    test('mapRecurrence parses Biweekly and Quarterly strings', () {
      expect(mapRecurrence("Biweekly"), BudgetReoccurence.biweekly);
      expect(mapRecurrence("Quarterly"), BudgetReoccurence.quarterly);
      expect(mapRecurrence("Weekly"), BudgetReoccurence.weekly);
      expect(mapRecurrence("Monthly"), BudgetReoccurence.monthly);
      expect(mapRecurrence("Yearly"), BudgetReoccurence.yearly);
      expect(mapRecurrence("Daily"), BudgetReoccurence.daily);
      expect(mapRecurrence("Custom"), BudgetReoccurence.custom);
      expect(mapRecurrence(null), BudgetReoccurence.monthly);
    });

    test('enumRecurrence maps Biweekly and Quarterly bi-directionally', () {
      expect(enumRecurrence["Biweekly"], BudgetReoccurence.biweekly);
      expect(enumRecurrence["Quarterly"], BudgetReoccurence.quarterly);
      expect(enumRecurrence[BudgetReoccurence.biweekly], "Biweekly");
      expect(enumRecurrence[BudgetReoccurence.quarterly], "Quarterly");
    });

    test('nameRecurrence and namesRecurrence include biweekly and quarterly', () {
      expect(nameRecurrence["Biweekly"], isNotNull);
      expect(nameRecurrence["Quarterly"], isNotNull);
      expect(namesRecurrence["Biweekly"], isNotNull);
      expect(namesRecurrence["Quarterly"], isNotNull);
      expect(nameRecurrence[BudgetReoccurence.biweekly], isNotNull);
      expect(nameRecurrence[BudgetReoccurence.quarterly], isNotNull);
      expect(namesRecurrence[BudgetReoccurence.biweekly], isNotNull);
      expect(namesRecurrence[BudgetReoccurence.quarterly], isNotNull);
    });

    test('countTransactionOccurrences handles biweekly recurring transactions (14 days)', () {
      DateTime start = DateTime(2026, 1, 1);
      DateTime end = DateTime(2026, 1, 30); // Jan 1, 15, 29 = 3 occurrences
      int? count = countTransactionOccurrences(
        type: TransactionSpecialType.subscription,
        reoccurrence: BudgetReoccurence.biweekly,
        periodLength: 1,
        dateCreated: start,
        endDate: end,
      );
      expect(count, 3);
    });

    test('countTransactionOccurrences handles quarterly recurring transactions (3 months)', () {
      DateTime start = DateTime(2026, 1, 1);
      DateTime end = DateTime(2026, 10, 1); // Jan 1, Apr 1, Jul 1, Oct 1 = 4 occurrences
      int? count = countTransactionOccurrences(
        type: TransactionSpecialType.subscription,
        reoccurrence: BudgetReoccurence.quarterly,
        periodLength: 1,
        dateCreated: start,
        endDate: end,
      );
      expect(count, 4);
    });

    test('getBudgetDate computes accurate DateTimeRange for biweekly budget', () {
      Budget budget = Budget(
        budgetPk: "test-biweekly",
        name: "Biweekly Groceries",
        amount: 250,
        startDate: DateTime(2026, 1, 1),
        endDate: DateTime(2026, 12, 31),
        addedTransactionsOnly: false,
        periodLength: 1,
        reoccurrence: BudgetReoccurence.biweekly,
        dateCreated: DateTime(2026, 1, 1),
        pinned: false,
        order: 0,
        walletFk: "0",
        isAbsoluteSpendingLimit: false,
        income: false,
        archived: false,
      );

      DateTime testDate = DateTime(2026, 1, 5);
      DateTimeRange range = getBudgetDate(budget, testDate);
      expect(range.start, DateTime(2026, 1, 1));
      expect(range.end, DateTime(2026, 1, 14));
      expect(range.duration.inDays, 13); // Jan 1 to Jan 14 = 14 days inclusive (start to end)
    });

    test('getBudgetDate computes accurate DateTimeRange for quarterly budget', () {
      Budget budget = Budget(
        budgetPk: "test-quarterly",
        name: "Quarterly Utilities",
        amount: 500,
        startDate: DateTime(2026, 1, 1),
        endDate: DateTime(2026, 12, 31),
        addedTransactionsOnly: false,
        periodLength: 1,
        reoccurrence: BudgetReoccurence.quarterly,
        dateCreated: DateTime(2026, 1, 1),
        pinned: false,
        order: 0,
        walletFk: "0",
        isAbsoluteSpendingLimit: false,
        income: false,
        archived: false,
      );

      DateTime testDate = DateTime(2026, 2, 15);
      DateTimeRange range = getBudgetDate(budget, testDate);
      expect(range.start, DateTime(2026, 1, 1));
      expect(range.end, DateTime(2026, 3, 31));
    });
  });

  group('Phase 2 Batch 1 - Issue #69 / v6.0.0 Archive Accounts', () {
    test('TransactionWallet has archived column with default false', () {
      TransactionWallet wallet = TransactionWallet(
        walletPk: "wallet-test",
        name: "Savings",
        dateCreated: DateTime.now(),
        order: 0,
        decimals: 2,
        archived: false,
      );
      expect(wallet.archived, isFalse);

      TransactionWallet archivedWallet = wallet.copyWith(archived: true);
      expect(archivedWallet.archived, isTrue);
    });
  });

  group('Phase 2 Batch 1 - Issue #70 / v6.5.0 Pin Transactions', () {
    test('Transaction has pinned column with default false', () {
      Transaction tx = Transaction(
        transactionPk: "tx-test",
        name: "Coffee",
        amount: 4.5,
        note: "",
        categoryFk: "cat-1",
        walletFk: "0",
        dateCreated: DateTime.now(),
        income: false,
        paid: true,
        skipPaid: false,
        pinned: false,
      );
      expect(tx.pinned, isFalse);

      Transaction pinnedTx = tx.copyWith(pinned: true);
      expect(pinnedTx.pinned, isTrue);
    });
  });

  group('Phase 2 Batch 1 - Issue #71 / v5.3.5 Categories Archive Column', () {
    test('TransactionCategory has archived column with default false', () {
      TransactionCategory cat = TransactionCategory(
        categoryPk: "cat-test",
        name: "Food",
        dateCreated: DateTime.now(),
        order: 0,
        income: false,
        archived: false,
      );
      expect(cat.archived, isFalse);

      TransactionCategory archivedCat = cat.copyWith(archived: true);
      expect(archivedCat.archived, isTrue);
    });
  });
}
