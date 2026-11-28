import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:budget/database/tables.dart';
import 'package:budget/pages/transactionFilters.dart';
import 'package:budget/widgets/notificationsSettings.dart';

void main() {
  group('Issue #59: Search boolean operators ("and", "&&", "or", "||")', () {
    test('hasSearchBooleanOperators correctly detects boolean operators', () {
      expect(hasSearchBooleanOperators("coffee and tea"), isTrue);
      expect(hasSearchBooleanOperators("coffee AND tea"), isTrue);
      expect(hasSearchBooleanOperators("coffee && tea"), isTrue);
      expect(hasSearchBooleanOperators("coffee or tea"), isTrue);
      expect(hasSearchBooleanOperators("coffee OR tea"), isTrue);
      expect(hasSearchBooleanOperators("coffee || tea"), isTrue);
      expect(hasSearchBooleanOperators("coffee||tea"), isTrue);
      expect(hasSearchBooleanOperators("coffee&&tea"), isTrue);

      // Normal words that contain 'and' or 'or' should not be detected as operators
      expect(hasSearchBooleanOperators("candy"), isFalse);
      expect(hasSearchBooleanOperators("band"), isFalse);
      expect(hasSearchBooleanOperators("fork"), isFalse);
      expect(hasSearchBooleanOperators("groceries"), isFalse);
    });

    test('parseSearchQueryBooleanClauses correctly parses clauses and terms', () {
      // Single clause, multiple AND terms
      final andResult = parseSearchQueryBooleanClauses("groceries and milk && target");
      expect(andResult.length, equals(1));
      expect(andResult[0], equals(["groceries", "milk", "target"]));

      // Multiple OR clauses
      final orResult = parseSearchQueryBooleanClauses("coffee or tea || water");
      expect(orResult.length, equals(3));
      expect(orResult[0], equals(["coffee"]));
      expect(orResult[1], equals(["tea"]));
      expect(orResult[2], equals(["water"]));

      // Combined AND and OR clauses (OR separates clauses, AND separates terms)
      final combined = parseSearchQueryBooleanClauses("groceries and milk or coffee && tea");
      expect(combined.length, equals(2));
      expect(combined[0], equals(["groceries", "milk"]));
      expect(combined[1], equals(["coffee", "tea"]));
    });
  });

  group('Issue #60: Sort transactions option in SearchFilters and transaction list', () {
    test('SearchFilters sort property defaults, serialization, and clear', () {
      SearchFilters filters = SearchFilters();
      expect(filters.sort, isNull);
      expect(filters.isClear(), isTrue);

      // Setting sort to newestFirst is still considered clear
      filters.sort = TransactionSort.newestFirst;
      expect(filters.isClear(), isTrue);

      // Setting sort to highestAmount is considered not clear
      filters.sort = TransactionSort.highestAmount;
      expect(filters.isClear(), isFalse);

      // Serialization round-trip
      String filterStr = filters.getFilterString();
      expect(filterStr.contains("sort:-:2:-:"), isTrue);

      SearchFilters restored = SearchFilters();
      restored.loadFilterString(filterStr);
      expect(restored.sort, equals(TransactionSort.highestAmount));

      // clearSearchFilters resets sort
      restored.clearSearchFilters();
      expect(restored.sort, isNull);
      expect(restored.isClear(), isTrue);
    });

    test('sortTransactionsWithCategory sorts properly', () {
      final t1 = TransactionWithCategory(
        objectiveLoan: null,
        transaction: Transaction(
          transactionPk: '1',
          name: 'Coffee',
          amount: -5.0,
          note: '',
          categoryFk: 'cat1',
          walletFk: 'w1',
          dateCreated: DateTime(2026, 1, 1),
          dateTimeModified: null,
          income: false,
          paid: true,
          skipPaid: false,
          pinned: false,
        ),
        category: TransactionCategory(
          categoryPk: 'cat1',
          name: 'Food',
          colour: '#FF0000',
          iconName: 'food',
          dateCreated: DateTime(2026, 1, 1),
          dateTimeModified: null,
          order: 0,
          income: false,
          archived: false,
        ),
      );

      final t2 = TransactionWithCategory(
        objectiveLoan: null,
        transaction: Transaction(
          transactionPk: '2',
          name: 'Apple',
          amount: -150.0,
          note: '',
          categoryFk: 'cat1',
          walletFk: 'w1',
          dateCreated: DateTime(2026, 1, 5),
          dateTimeModified: null,
          income: false,
          paid: true,
          skipPaid: false,
          pinned: false,
        ),
        category: TransactionCategory(
          categoryPk: 'cat1',
          name: 'Food',
          colour: '#FF0000',
          iconName: 'food',
          dateCreated: DateTime(2026, 1, 1),
          dateTimeModified: null,
          order: 0,
          income: false,
          archived: false,
        ),
      );

      final t3 = TransactionWithCategory(
        objectiveLoan: null,
        transaction: Transaction(
          transactionPk: '3',
          name: 'Banana',
          amount: -25.0,
          note: '',
          categoryFk: 'cat1',
          walletFk: 'w1',
          dateCreated: DateTime(2026, 1, 3),
          dateTimeModified: null,
          income: false,
          paid: true,
          skipPaid: false,
          pinned: false,
        ),
        category: TransactionCategory(
          categoryPk: 'cat1',
          name: 'Food',
          colour: '#FF0000',
          iconName: 'food',
          dateCreated: DateTime(2026, 1, 1),
          dateTimeModified: null,
          order: 0,
          income: false,
          archived: false,
        ),
      );

      final List<TransactionWithCategory> list = [t1, t2, t3];

      // Highest amount: t2 (150), t3 (25), t1 (5)
      final highest = sortTransactionsWithCategory(list, TransactionSort.highestAmount);
      expect(highest.map((e) => e.transaction.transactionPk).toList(), equals(['2', '3', '1']));

      // Lowest amount: t1 (5), t3 (25), t2 (150)
      final lowest = sortTransactionsWithCategory(list, TransactionSort.lowestAmount);
      expect(lowest.map((e) => e.transaction.transactionPk).toList(), equals(['1', '3', '2']));

      // Oldest first: t1 (Jan 1), t3 (Jan 3), t2 (Jan 5)
      final oldest = sortTransactionsWithCategory(list, TransactionSort.oldestFirst);
      expect(oldest.map((e) => e.transaction.transactionPk).toList(), equals(['1', '3', '2']));

      // Name A-Z: Apple (t2), Banana (t3), Coffee (t1)
      final nameAZ = sortTransactionsWithCategory(list, TransactionSort.nameAZ);
      expect(nameAZ.map((e) => e.transaction.transactionPk).toList(), equals(['2', '3', '1']));

      // Name Z-A: Coffee (t1), Banana (t3), Apple (t2)
      final nameZA = sortTransactionsWithCategory(list, TransactionSort.nameZA);
      expect(nameZA.map((e) => e.transaction.transactionPk).toList(), equals(['1', '3', '2']));
    });
  });

  group('Issue #62: Auto-apply filters on SearchFilters', () {
    test('applyFilters merges filter criteria correctly', () {
      SearchFilters base = SearchFilters(
        walletPks: ['w1'],
        categoryPks: ['cat1'],
      );

      SearchFilters incoming = SearchFilters(
        categoryPks: ['cat2'],
        dateTimeRange: DateTimeRange(
          start: DateTime(2026, 1, 1),
          end: DateTime(2026, 1, 31),
        ),
        searchQuery: "dinner",
      );

      SearchFilters merged = base.applyFilters(incoming);
      expect(merged.walletPks, equals(['w1']));
      expect(merged.categoryPks, equals(['cat2']));
      expect(merged.dateTimeRange, isNotNull);
      expect(merged.searchQuery, equals("dinner"));
    });
  });

  group('Issue #31: Notifications platform permission check', () {
    test('checkNotificationsPermissionAll is safe and does not throw', () async {
      bool result = await checkNotificationsPermissionAll();
      // On test/desktop environment, it should cleanly return false without error
      expect(result, isFalse);
    });

    test('notificationsGlobalEnabled is false in non-mobile test environment', () {
      expect(notificationsGlobalEnabled, isFalse);
    });
  });
}
