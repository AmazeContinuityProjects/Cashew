import 'package:budget/database/tables.dart';
import 'package:budget/struct/upcomingTransactionsFunctions.dart';
import 'package:flutter_test/flutter_test.dart';

void main() {
  group('addRecurrencePeriod', () {
    test('monthly recurrence from Jan 31 clamps to Feb 28 (no overflow to March)', () {
      DateTime base = DateTime(2026, 1, 31, 10, 30);
      DateTime next = addRecurrencePeriod(
        base,
        yearOffset: 0,
        monthOffset: 1,
        dayOffset: 0,
      );
      expect(next.year, 2026);
      expect(next.month, 2);
      expect(next.day, 28);
      expect(next.hour, 10);
      expect(next.minute, 30);
    });

    test('monthly recurrence from Jan 31 in a leap year clamps to Feb 29', () {
      DateTime base = DateTime(2028, 1, 31);
      DateTime next = addRecurrencePeriod(
        base,
        yearOffset: 0,
        monthOffset: 1,
        dayOffset: 0,
      );
      expect(next.year, 2028);
      expect(next.month, 2);
      expect(next.day, 29);
    });

    test('monthly recurrence from Jan 31 lands on Mar 31 for +2 months', () {
      DateTime next = addRecurrencePeriod(
        DateTime(2026, 1, 31),
        yearOffset: 0,
        monthOffset: 2,
        dayOffset: 0,
      );
      expect(next.year, 2026);
      expect(next.month, 3);
      expect(next.day, 31);
    });

    test('yearly recurrence from Feb 29 clamps to Feb 28 in a non-leap year', () {
      DateTime next = addRecurrencePeriod(
        DateTime(2024, 2, 29),
        yearOffset: 1,
        monthOffset: 0,
        dayOffset: 0,
      );
      expect(next.year, 2025);
      expect(next.month, 2);
      expect(next.day, 28);
    });

    test('Dec 31 + 1 month wraps to Jan 31 next year', () {
      DateTime next = addRecurrencePeriod(
        DateTime(2026, 12, 31),
        yearOffset: 0,
        monthOffset: 1,
        dayOffset: 0,
      );
      expect(next.year, 2027);
      expect(next.month, 1);
      expect(next.day, 31);
    });

    test('month overflow beyond December normalizes the year', () {
      DateTime next = addRecurrencePeriod(
        DateTime(2026, 11, 15),
        yearOffset: 0,
        monthOffset: 3,
        dayOffset: 0,
      );
      expect(next.year, 2027);
      expect(next.month, 2);
      expect(next.day, 15);
    });

    test('weekly recurrence keeps fixed day steps across month boundaries', () {
      DateTime base = DateTime(2026, 1, 29);
      DateTime next = addRecurrencePeriod(
        base,
        yearOffset: 0,
        monthOffset: 0,
        dayOffset: 7,
      );
      expect(next.year, 2026);
      expect(next.month, 2);
      expect(next.day, 5);
    });

    test('daily recurrence keeps fixed day steps', () {
      DateTime base = DateTime(2026, 12, 30);
      DateTime next = addRecurrencePeriod(
        base,
        yearOffset: 0,
        monthOffset: 0,
        dayOffset: 2,
      );
      expect(next.year, 2027);
      expect(next.month, 1);
      expect(next.day, 1);
    });

    test('time of day is preserved', () {
      DateTime base = DateTime(2026, 1, 31, 23, 59, 58, 123);
      DateTime next = addRecurrencePeriod(
        base,
        yearOffset: 0,
        monthOffset: 1,
        dayOffset: 0,
      );
      expect(next.hour, 23);
      expect(next.minute, 59);
      expect(next.second, 58);
      expect(next.millisecond, 123);
    });
  });

  group('countTransactionOccurrences', () {
    test('monthly recurrence started on Jan 31 does not skip February', () {
      int? count = countTransactionOccurrences(
        type: TransactionSpecialType.repetitive,
        reoccurrence: BudgetReoccurence.monthly,
        periodLength: 1,
        dateCreated: DateTime(2026, 1, 31),
        endDate: DateTime(2026, 3, 31),
      );
      // Jan 31, Feb 28, Mar 31 -> three occurrences, no March 1st skipping.
      expect(count, 3);
    });

    test('daily recurrence counts every day', () {
      int? count = countTransactionOccurrences(
        type: TransactionSpecialType.subscription,
        reoccurrence: BudgetReoccurence.daily,
        periodLength: 1,
        dateCreated: DateTime(2026, 1, 1),
        endDate: DateTime(2026, 1, 3),
      );
      expect(count, 3);
    });

    test('non-recurring transactions return null', () {
      int? count = countTransactionOccurrences(
        type: null,
        reoccurrence: null,
        periodLength: null,
        dateCreated: DateTime(2026, 1, 1),
        endDate: null,
      );
      expect(count, isNull);
    });
  });
}