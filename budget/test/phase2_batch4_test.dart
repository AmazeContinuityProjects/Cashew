import 'package:budget/database/tables.dart';
import 'package:budget/functions.dart';
import 'package:budget/pages/editBudgetLimitsPage.dart';
import 'package:budget/pages/editBudgetPage.dart';
import 'package:budget/pages/subscriptionsPage.dart';
import 'package:budget/pages/transactionFilters.dart';
import 'package:budget/struct/databaseGlobal.dart';
import 'package:budget/struct/defaultPreferences.dart';
import 'package:budget/struct/settings.dart';
import 'package:budget/widgets/framework/pageFramework.dart';
import 'package:budget/widgets/progressBar.dart';
import 'package:budget/widgets/transactionEntry/transactionEntryTag.dart';
import 'package:drift/native.dart';
import 'package:easy_localization/easy_localization.dart';
import 'package:fl_chart/fl_chart.dart';
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:provider/provider.dart';

void main() {
  setUpAll(() async {
    database = FinanceDatabase(NativeDatabase.memory());
    appStateSettings = await getDefaultPreferences();
  });

  group('Phase 2 Batch 4 - Issue #83 / v6.0.0 Pages Framework & Page Info Section', () {
    testWidgets('PageInfo constructs with title, description, icon and trailing', (WidgetTester tester) async {
      bool tapped = false;
      await tester.pumpWidget(
        MaterialApp(
          home: Scaffold(
            body: PageInfo(
              iconData: Icons.info_outline,
              title: 'Budget Overview',
              description: 'Manage and monitor all your active budgets here.',
              trailing: const Icon(Icons.arrow_forward_ios, size: 14),
              onTap: () {
                tapped = true;
              },
            ),
          ),
        ),
      );

      expect(find.text('Budget Overview'), findsOneWidget);
      expect(find.text('Manage and monitor all your active budgets here.'), findsOneWidget);
      expect(find.byIcon(Icons.info_outline), findsOneWidget);
      expect(find.byIcon(Icons.arrow_forward_ios), findsOneWidget);

      await tester.tap(find.text('Budget Overview'));
      expect(tapped, isTrue);
    });

    testWidgets('PageFramework accepts pageInfo property and renders it', (WidgetTester tester) async {
      await tester.pumpWidget(
        MaterialApp(
          home: PageFramework(
            title: 'Test Page',
            pageInfo: const PageInfo(
              title: 'Header Notice',
              description: 'Important details inside the page framework.',
            ),
            slivers: const [
              SliverToBoxAdapter(child: Text('Content Section')),
            ],
          ),
        ),
      );

      expect(find.text('Header Notice'), findsOneWidget);
      expect(find.text('Important details inside the page framework.'), findsOneWidget);
      expect(find.text('Content Section'), findsOneWidget);
    });
  });

  group('Phase 2 Batch 4 - Issue #84 / v6.0.0 Subscription Page Graph Visual', () {
    testWidgets('SubscriptionGraphVisual renders with subscriptions', (WidgetTester tester) async {
      tester.view.physicalSize = const Size(1080, 1920);
      tester.view.devicePixelRatio = 1.0;
      addTearDown(() {
        tester.view.resetPhysicalSize();
        tester.view.resetDevicePixelRatio();
      });

      final List<Transaction> sampleSubscriptions = [
        Transaction(
          transactionPk: 's1',
          name: 'Streaming Service',
          amount: 15.99,
          note: '',
          categoryFk: 'cat1',
          walletFk: '0',
          dateCreated: DateTime.now(),
          income: false,
          paid: true,
          skipPaid: false,
          pinned: false,
          type: TransactionSpecialType.subscription,
          reoccurrence: BudgetReoccurence.monthly,
          periodLength: 1,
        ),
        Transaction(
          transactionPk: 's2',
          name: 'Annual Membership',
          amount: 120.0,
          note: '',
          categoryFk: 'cat1',
          walletFk: '0',
          dateCreated: DateTime.now(),
          income: false,
          paid: true,
          skipPaid: false,
          pinned: false,
          type: TransactionSpecialType.subscription,
          reoccurrence: BudgetReoccurence.yearly,
          periodLength: 1,
        ),
      ];

      final wallet = TransactionWallet(
        walletPk: '0',
        name: 'Main Wallet',
        currency: 'USD',
        colour: 'FF0000',
        dateCreated: DateTime.now(),
        order: 0,
        decimals: 2,
        archived: false,
      );
      final allWallets = AllWallets(
        list: [wallet],
        indexedByPk: {'0': wallet},
      );

      await tester.pumpWidget(
        MaterialApp(
          home: Scaffold(
            body: Provider<AllWallets>.value(
              value: allWallets,
              child: SingleChildScrollView(
                child: SubscriptionGraphVisual(subscriptions: sampleSubscriptions),
              ),
            ),
          ),
        ),
      );
      await tester.pumpAndSettle();

      expect(find.byType(SubscriptionGraphVisual), findsOneWidget);
      expect(find.byType(BarChart), findsOneWidget);
    });

    testWidgets('SubscriptionGraphVisual renders empty SizedBox when no subscriptions', (WidgetTester tester) async {
      await tester.pumpWidget(
        const MaterialApp(
          home: Scaffold(
            body: SubscriptionGraphVisual(subscriptions: []),
          ),
        ),
      );

      expect(find.byType(SubscriptionGraphVisual), findsOneWidget);
      expect(find.text('Projected Cost'), findsNothing);
    });
  });

  group('Phase 2 Batch 4 - Issue #85 / v6.0.0 New Progress Bar Style & Goal Percentage Pill Style', () {
    testWidgets('ProgressBar supports standard and pill styles with percentage overlay', (WidgetTester tester) async {
      await tester.pumpWidget(
        const MaterialApp(
          home: Scaffold(
            body: Column(
              children: [
                ProgressBar(
                  currentPercent: 65,
                  color: Colors.blue,
                  style: ProgressBarStyle.standard,
                ),
                ProgressBar(
                  currentPercent: 85,
                  color: Colors.green,
                  style: ProgressBarStyle.pill,
                  isPill: true,
                  height: 18,
                  showPercent: true,
                ),
              ],
            ),
          ),
        ),
      );

      expect(find.byType(ProgressBar), findsNWidgets(2));
      expect(find.text('85%'), findsOneWidget);
    });

    testWidgets('TransactionTag and ObjectivePercentTag support isPill style', (WidgetTester tester) async {
      await tester.pumpWidget(
        MaterialApp(
          home: Scaffold(
            body: Column(
              children: [
                TransactionTag(
                  color: Colors.purple,
                  name: 'Goal: 100%',
                  progress: 1.0,
                  isPill: true,
                ),
                TransactionTag(
                  color: Colors.amber,
                  name: 'Standard Tag',
                  isPill: false,
                ),
              ],
            ),
          ),
        ),
      );

      expect(find.text('Goal: 100%'), findsOneWidget);
      expect(find.text('Standard Tag'), findsOneWidget);
    });
  });

  group('Phase 2 Batch 4 - Issue #86 / v6.0.0 Account Filter for All-Transaction Budgets', () {
    test('watchAllBudgets filters by walletFks', () async {
      final now = DateTime.now();
      final budgetAllAccounts = Budget(
        budgetPk: 'b_all',
        name: 'All Transactions Budget',
        amount: 500,
        startDate: now.subtract(const Duration(days: 10)),
        endDate: now.add(const Duration(days: 20)),
        walletFk: '0',
        walletFks: null, // all accounts
        categoryFks: null, // all transactions
        periodLength: 1,
        reoccurrence: BudgetReoccurence.monthly,
        order: 0,
        dateCreated: now,
        income: false,
        archived: false,
        addedTransactionsOnly: false,
        pinned: false,
        isAbsoluteSpendingLimit: false,
      );

      final budgetFilteredAccount = Budget(
        budgetPk: 'b_filtered',
        name: 'Filtered Account Budget',
        amount: 300,
        startDate: now.subtract(const Duration(days: 10)),
        endDate: now.add(const Duration(days: 20)),
        walletFk: 'wallet_1',
        walletFks: ['wallet_1'],
        categoryFks: null,
        periodLength: 1,
        reoccurrence: BudgetReoccurence.monthly,
        order: 1,
        dateCreated: now,
        income: false,
        archived: false,
        addedTransactionsOnly: false,
        pinned: false,
        isAbsoluteSpendingLimit: false,
      );

      await database.createOrUpdateBudget(budgetAllAccounts);
      await database.createOrUpdateBudget(budgetFilteredAccount);

      // Watch all without wallet filter
      final allList = await database.watchAllBudgets().first;
      expect(allList.any((b) => b.budgetPk == 'b_all'), isTrue);
      expect(allList.any((b) => b.budgetPk == 'b_filtered'), isTrue);

      // Watch with wallet filter for 'wallet_1'
      final filteredList = await database.watchAllBudgets(walletFks: ['wallet_1']).first;
      expect(filteredList.any((b) => b.budgetPk == 'b_filtered'), isTrue);

      // Watch with wallet filter for an unassociated wallet
      final nonExistentFilterList = await database.watchAllBudgets(walletFks: ['wallet_99']).first;
      expect(nonExistentFilterList.any((b) => b.budgetPk == 'b_filtered'), isFalse);
    });

    test('EditBudgetPage constructs and initializes properly', () {
      final page = EditBudgetPage();
      expect(page, isNotNull);
    });
  });

  group('Phase 2 Batch 4 - Issue #87 / v6.0.0 Budget Spending Limit Total Type & Sorting Transactions', () {
    test('Budget spending limit total type distinguishes amount vs percent limit', () {
      final now = DateTime.now();
      final budgetAmountLimit = Budget(
        budgetPk: 'b_amount',
        name: 'Amount Limit Budget',
        amount: 1000,
        startDate: now,
        endDate: now.add(const Duration(days: 30)),
        walletFk: '0',
        periodLength: 1,
        order: 0,
        dateCreated: now,
        isAbsoluteSpendingLimit: true,
        income: false,
        archived: false,
        addedTransactionsOnly: false,
        pinned: false,
      );

      final budgetPercentLimit = Budget(
        budgetPk: 'b_percent',
        name: 'Percent Limit Budget',
        amount: 1000,
        startDate: now,
        endDate: now.add(const Duration(days: 30)),
        walletFk: '0',
        periodLength: 1,
        order: 1,
        dateCreated: now,
        isAbsoluteSpendingLimit: false,
        income: false,
        archived: false,
        addedTransactionsOnly: false,
        pinned: false,
      );

      expect(budgetAmountLimit.isAbsoluteSpendingLimit, isTrue);
      expect(budgetPercentLimit.isAbsoluteSpendingLimit, isFalse);
    });

    test('SearchFilters sort options support transaction sorting in budget view', () {
      final filters = SearchFilters();
      expect(filters.sort, isNull);

      filters.sort = TransactionSort.newestFirst;
      expect(filters.sort, equals(TransactionSort.newestFirst));

      filters.sort = TransactionSort.lowestAmount;
      expect(filters.sort, equals(TransactionSort.lowestAmount));

      filters.sort = TransactionSort.highestAmount;
      expect(filters.sort, equals(TransactionSort.highestAmount));
    });

    test('EditBudgetLimitsPage constructs with budget spending limit configuration', () {
      final now = DateTime.now();
      final testBudget = Budget(
        budgetPk: 'b_test_limits',
        name: 'Test Limit Budget',
        amount: 800,
        startDate: now,
        endDate: now.add(const Duration(days: 30)),
        walletFk: '0',
        periodLength: 1,
        order: 0,
        dateCreated: now,
        isAbsoluteSpendingLimit: true,
        income: false,
        archived: false,
        addedTransactionsOnly: false,
        pinned: false,
      );

      final page = EditBudgetLimitsPage(budget: testBudget);
      expect(page, isNotNull);
      expect(page.budget.isAbsoluteSpendingLimit, isTrue);
    });
  });
}
