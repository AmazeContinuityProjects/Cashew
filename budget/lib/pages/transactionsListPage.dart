import 'package:budget/colors.dart';
import 'package:budget/pages/editAddTransactionOrderPage.dart';
import 'package:budget/pages/transactionFilters.dart';
import 'package:budget/pages/upcomingOverdueTransactionsPage.dart';
import 'package:budget/struct/databaseGlobal.dart';
import 'package:budget/struct/defaultPreferences.dart';
import 'package:budget/struct/settings.dart';
import 'package:budget/widgets/button.dart';
import 'package:budget/widgets/framework/popupFramework.dart';
import 'package:budget/widgets/navigationSidebar.dart';
import 'package:budget/widgets/openBottomSheet.dart';
import 'package:budget/widgets/scrollbarWrap.dart';
import 'package:budget/database/tables.dart';
import 'package:budget/functions.dart';
import 'package:budget/pages/transactionsSearchPage.dart';
import 'package:budget/widgets/selectedTransactionsAppBar.dart';
import 'package:budget/widgets/monthSelector.dart';
import 'package:budget/widgets/framework/pageFramework.dart';
import 'package:budget/widgets/settingsContainers.dart';
import 'package:budget/widgets/textWidgets.dart';
import 'package:budget/widgets/transactionEntries.dart';
import 'package:easy_localization/easy_localization.dart';
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
import 'package:sliver_tools/sliver_tools.dart';
import 'package:budget/widgets/util/sliverPinnedOverlapInjector.dart';
import 'package:budget/widgets/util/multiDirectionalInfiniteScroll.dart';
import 'package:budget/widgets/sliverStickyHeaderIfTall.dart';
import 'package:budget/widgets/changePagesArrows.dart';

class TransactionsListPage extends StatefulWidget {
  const TransactionsListPage({Key? key}) : super(key: key);

  @override
  State<TransactionsListPage> createState() => TransactionsListPageState();
}

class TransactionsListPageState extends State<TransactionsListPage>
    with TickerProviderStateMixin {
  final pageId = "Transactions";
  ScrollController _scrollController = ScrollController();
  PageController _pageController = PageController(initialPage: 1000000);
  List<int> selectedTransactionIDs = [];
  GlobalKey<MonthSelectorState> monthSelectorStateKey = GlobalKey();
  SearchFilters searchFilters = SearchFilters();

  void refreshState() {
    setState(() {});
  }

  void scrollToTop({int duration = 1200}) {
    if (_scrollController.offset <= 0) {
      pushRoute(context, TransactionsSearchPage());
    } else {
      _scrollController.animateTo(0,
          duration: Duration(
              milliseconds: (getPlatform() == PlatformOS.isIOS
                      ? duration * 0.2
                      : duration)
                  .round()),
          curve: getPlatform() == PlatformOS.isIOS
              ? Curves.easeInOut
              : Curves.elasticOut);
    }
  }

  @override
  void initState() {
    super.initState();
    searchFilters.loadFilterString(
      appStateSettings["transactionsListPageSetFiltersString"],
      skipDateTimeRange: true,
      skipSearchQuery: true,
    );
  }

  @override
  void dispose() {
    _scrollController.dispose();
    _pageController.dispose();
    super.dispose();
  }

  Future<void> selectFilters(BuildContext context) async {
    await openBottomSheet(
      context,
      PopupFramework(
        title: "filters".tr(),
        hasPadding: false,
        child: TransactionFiltersSelection(
          setSearchFilters: setSearchFilters,
          searchFilters: searchFilters,
          clearSearchFilters: clearSearchFilters,
        ),
      ),
    );
    Future.delayed(Duration(milliseconds: 250), () {
      updateSettings(
        "transactionsListPageSetFiltersString",
        searchFilters.getFilterString(),
        updateGlobalState: false,
      );
      setState(() {});
    });
  }

  void setSearchFilters(SearchFilters searchFilters) {
    this.searchFilters = searchFilters;
  }

  void clearSearchFilters() {
    searchFilters.clearSearchFilters();
    updateSettings("transactionsListPageSetFiltersString", null,
        updateGlobalState: false);
    setState(() {});
  }

  void changePage(int difference) {
    _pageController.animateToPage(
      (_pageController.page ?? _pageController.initialPage).round() +
          difference,
      duration: Duration(milliseconds: 1000),
      curve: Curves.easeInOutCubicEmphasized,
    );
  }

  @override
  Widget build(BuildContext context) {
    return PageFramework(
      title: "transactions".tr(),
      listID: pageId,
      scrollController: _scrollController,
      selectedTransactionsAppBar: SelectedTransactionsAppBar(pageID: pageId),
      scrollbar: false,
      actions: [
        IconButton(
          tooltip: "sort".tr(),
          onPressed: () {
            openSortPopup(
              context,
              searchFilters: searchFilters,
              onSelected: (sort) {
                setState(() {
                  searchFilters.sort = sort;
                });
                updateSettings(
                  "transactionsListPageSetFiltersString",
                  searchFilters.getFilterString(),
                  updateGlobalState: false,
                );
              },
            );
          },
          padding: EdgeInsetsDirectional.all(15 - 8),
          icon: SelectedIconForIconButton(
            iconData: appStateSettings["outlinedIcons"]
                ? Icons.sort_outlined
                : Icons.sort_rounded,
            isSelected: searchFilters.sort != null &&
                searchFilters.sort != TransactionSort.newestFirst,
          ),
        ),
        IconButton(
          tooltip: "filters".tr(),
          onPressed: () {
            selectFilters(context);
          },
          padding: EdgeInsetsDirectional.all(15 - 8),
          icon: SelectedIconForIconButton(
            iconData: appStateSettings["outlinedIcons"]
                ? Icons.filter_alt_outlined
                : Icons.filter_alt_rounded,
            isSelected: searchFilters.isClear() == false,
          ),
        ),
        IconButton(
          padding: EdgeInsetsDirectional.all(15),
          tooltip: "search-transactions".tr(),
          onPressed: () {
            pushRoute(context, TransactionsSearchPage());
          },
          icon: Icon(
            appStateSettings["outlinedIcons"]
                ? Icons.search_outlined
                : Icons.search_rounded,
          ),
        ),
      ],
      customScrollViewBuilder: (_, scrollPhysics, sliverAppBar) {
        return ValueListenableBuilder(
          valueListenable: cancelParentScroll,
          builder: (context, value, widget) {
            return NestedScrollView(
              controller: _scrollController,
              physics: value ? NeverScrollableScrollPhysics() : scrollPhysics,
              headerSliverBuilder:
                  (BuildContext contextHeader, bool innerBoxIsScrolled) {
                return <Widget>[
                  SliverOverlapAbsorber(
                    handle: NestedScrollView.sliverOverlapAbsorberHandleFor(
                        contextHeader),
                    sliver: MultiSliver(
                      children: [
                        sliverAppBar,
                        SliverStickyHeaderIfTall(
                          child: MonthSelector(
                            key: monthSelectorStateKey,
                            setSelectedDateStart:
                                (DateTime currentDateTime, int index) {
                              if (((_pageController.page ?? 0) -
                                          index -
                                          _pageController.initialPage)
                                      .abs() ==
                                  1) {
                                _pageController.animateToPage(
                                  _pageController.initialPage + index,
                                  duration: Duration(milliseconds: 1000),
                                  curve: Curves.easeInOutCubicEmphasized,
                                );
                              } else {
                                _pageController.jumpToPage(
                                  _pageController.initialPage + index,
                                );
                              }
                            },
                          ),
                        ),
                        SliverToBoxAdapter(child: SizedBox(height: 5)),
                        SliverToBoxAdapter(
                          child: AppliedFilterChips(
                            searchFilters: searchFilters,
                            openFiltersSelection: () {
                              selectFilters(context);
                            },
                            clearSearchFilters: clearSearchFilters,
                            padding:
                                EdgeInsetsDirectional.symmetric(vertical: 5),
                          ),
                        ),
                      ],
                    ),
                  ),
                ];
              },
              body: ChangePagesArrows(
                onArrowLeft: () => changePage(-1),
                onArrowRight: () => changePage(1),
                child: Builder(
                  builder: (contextPageView) {
                    return PageView.builder(
                      controller: _pageController,
                      onPageChanged: (int index) {
                        final int pageOffset =
                            index - _pageController.initialPage;
                        DateTime startDate = DateTime.now()
                            .firstDayOfMonth()
                            .justDay(monthOffset: pageOffset);
                        monthSelectorStateKey.currentState
                            ?.setSelectedDateStart(startDate, pageOffset);
                        double middle = -(MediaQuery.sizeOf(context).width -
                                    getWidthNavigationSidebar(context)) /
                                2 +
                            100 / 2;
                        monthSelectorStateKey.currentState
                            ?.scrollTo(middle + (pageOffset - 1) * 100 + 100);
                      },
                      itemBuilder: (BuildContext context, int index) {
                        final int pageOffset =
                            index - _pageController.initialPage;
                        DateTime startDate = DateTime.now()
                            .firstDayOfMonth()
                            .justDay(monthOffset: pageOffset);

                        return ScrollbarWrap(
                          child: CustomScrollView(
                            slivers: [
                              SliverPinnedOverlapInjector(
                                handle: NestedScrollView
                                    .sliverOverlapAbsorberHandleFor(
                                        contextPageView),
                              ),
                              TransactionEntries(
                                searchFilters: searchFilters,
                                renderType: appStateSettings["appAnimations"] !=
                                        AppAnimations.all.index
                                    ? TransactionEntriesRenderType
                                        .sliversNotSticky
                                    : TransactionEntriesRenderType
                                        .implicitlyAnimatedSlivers,
                                startDate,
                                new DateTime(startDate.year,
                                    startDate.month + 1, startDate.day - 1),
                                listID: pageId,
                                noResultsMessage: "no-transactions-for".tr() +
                                    " " +
                                    getMonth(startDate,
                                        includeYear: startDate.year !=
                                            DateTime.now().year) +
                                    ".",
                                showTotalCashFlow: true,
                                totalCashFlowExtraWidget: appStateSettings[
                                            "showTransactionsMonthlyAccountBreakdown"] ==
                                        true
                                    ? MonthlyAccountBreakdown(
                                        startDate: startDate,
                                        endDate: DateTime(
                                            startDate.year,
                                            startDate.month + 1,
                                            startDate.day - 1),
                                        searchFilters: searchFilters,
                                      )
                                    : null,
                                enableSpendingSummary: true,
                                showSpendingSummary: appStateSettings[
                                    "showTransactionsMonthlySpendingSummary"],
                                onLongPressSpendingSummary: () {
                                  openBottomSheet(
                                    context,
                                    PopupFramework(
                                      hasPadding: false,
                                      child: Column(
                                        children: [
                                          Padding(
                                            padding: const EdgeInsetsDirectional
                                                .symmetric(horizontal: 8),
                                            child: TextFont(
                                              text:
                                                  "enabled-in-settings-at-any-time"
                                                      .tr(),
                                              fontSize: 14,
                                              maxLines: 5,
                                              textAlign: TextAlign.center,
                                            ),
                                          ),
                                          SizedBox(height: 5),
                                          ShowTransactionsMonthlySpendingSummarySettingToggle(),
                                        ],
                                      ),
                                    ),
                                  );
                                },
                              ),
                              SliverToBoxAdapter(
                                child: SizedBox(
                                  height: 40,
                                ),
                              ),
                            ],
                          ),
                        );
                      },
                    );
                  },
                ),
              ),
            );
          },
        );
      },
    );
  }
}

class TransactionsSettings extends StatelessWidget {
  const TransactionsSettings({super.key});

  @override
  Widget build(BuildContext context) {
    return Column(
      children: [
        AddTransactionFlowSetting(),
        TransactionLayoutSetting(),
        GroupTransferTransactionsSettingToggle(),
        AutoPayTransactionsSetting(),
        MarkAsPaidOnDaySetting(),
        NetSpendingDayTotalSetting(),
        ShowTransactionsMonthlySpendingSummarySettingToggle(),
        ShowTransactionsMonthlyAccountBreakdownSettingToggle(),
        ShowTransactionsBalanceTransferTabSettingToggle(),
        ShowTransactionTimeSettingToggle(),
        SubcategoryIconSettingToggle(),
        PromptUpcomingAmountSettingToggle(),
      ],
    );
  }
}

class AddTransactionFlowSetting extends StatelessWidget {
  const AddTransactionFlowSetting({super.key});

  @override
  Widget build(BuildContext context) {
    return SettingsContainerOpenPage(
      openPage: const EditAddTransactionOrderPage(),
      title: "add-transaction-flow".tr() == "add-transaction-flow"
          ? "Add Transaction Flow"
          : "add-transaction-flow".tr(),
      description: "customize-prompts-order-description".tr() ==
              "customize-prompts-order-description"
          ? "Reorder or disable prompts when creating a transaction"
          : "customize-prompts-order-description".tr(),
      icon: appStateSettings["outlinedIcons"]
          ? Icons.tune_outlined
          : Icons.tune_rounded,
    );
  }
}

class TransactionLayoutSetting extends StatelessWidget {
  const TransactionLayoutSetting({super.key});

  @override
  Widget build(BuildContext context) {
    return SettingsContainerSwitch(
      title: "transaction-layout".tr() == "transaction-layout"
          ? "Large Transaction Layout"
          : "transaction-layout".tr(),
      description: "transaction-layout-description".tr() ==
              "transaction-layout-description"
          ? "Show more information and larger spacing in transaction entries"
          : "transaction-layout-description".tr(),
      onSwitched: (value) {
        updateSettings("nonCompactTransactions", value,
            updateGlobalState: true, pagesNeedingRefresh: [0, 1, 2, 3]);
      },
      initialValue: appStateSettings["nonCompactTransactions"] == true,
      icon: appStateSettings["outlinedIcons"]
          ? Icons.view_agenda_outlined
          : Icons.view_agenda_rounded,
    );
  }
}

class GroupTransferTransactionsSettingToggle extends StatelessWidget {
  const GroupTransferTransactionsSettingToggle({super.key});

  @override
  Widget build(BuildContext context) {
    return SettingsContainerSwitch(
      title: "group-transfers".tr() == "group-transfers"
          ? "Group Transfer Transactions"
          : "group-transfers".tr(),
      description: "group-transfers-description".tr() ==
              "group-transfers-description"
          ? "Group transfer in and out transactions together in lists"
          : "group-transfers-description".tr(),
      onSwitched: (value) {
        updateSettings("groupTransferTransactions", value,
            updateGlobalState: true);
      },
      initialValue: appStateSettings["groupTransferTransactions"] ?? true,
      icon: appStateSettings["outlinedIcons"]
          ? Icons.compare_arrows_outlined
          : Icons.compare_arrows_rounded,
    );
  }
}

class PromptUpcomingAmountSettingToggle extends StatelessWidget {
  const PromptUpcomingAmountSettingToggle({super.key});

  @override
  Widget build(BuildContext context) {
    return SettingsContainerSwitch(
      title: "prompt-amount-when-paid".tr() == "prompt-amount-when-paid"
          ? "Prompt For Amount When Paid"
          : "prompt-amount-when-paid".tr(),
      description: "prompt-amount-when-paid-description".tr() ==
              "prompt-amount-when-paid-description"
          ? "Ask for the transaction amount when marking upcoming items paid"
          : "prompt-amount-when-paid-description".tr(),
      onSwitched: (value) {
        updateSettings("promptForUpcomingTransactionAmountWhenPaid", value,
            updateGlobalState: true);
        updateSettings("promptUpcomingAmount", value, updateGlobalState: false);
      },
      initialValue:
          appStateSettings["promptForUpcomingTransactionAmountWhenPaid"] ??
              appStateSettings["promptUpcomingAmount"] ??
              false,
      icon: appStateSettings["outlinedIcons"]
          ? Icons.price_change_outlined
          : Icons.price_change_rounded,
    );
  }
}

class ShowTransactionTimeSettingToggle extends StatelessWidget {
  const ShowTransactionTimeSettingToggle({super.key});

  @override
  Widget build(BuildContext context) {
    return SettingsContainerSwitch(
      title: "transaction-time".tr() == "transaction-time"
          ? "Display Transaction Time"
          : "transaction-time".tr(),
      description: "transaction-time-description".tr() ==
              "transaction-time-description"
          ? "Show timestamp in transaction entries"
          : "transaction-time-description".tr(),
      onSwitched: (value) {
        updateSettings("showTransactionTime", value, updateGlobalState: true);
      },
      initialValue: appStateSettings["showTransactionTime"] ?? false,
      icon: appStateSettings["outlinedIcons"]
          ? Icons.schedule_outlined
          : Icons.schedule_rounded,
    );
  }
}

class SubcategoryIconSettingToggle extends StatelessWidget {
  const SubcategoryIconSettingToggle({super.key});

  @override
  Widget build(BuildContext context) {
    return SettingsContainerSwitch(
      title: "subcategory-icon".tr() == "subcategory-icon"
          ? "Subcategory Icon In Entries"
          : "subcategory-icon".tr(),
      description: "subcategory-icon-description".tr() ==
              "subcategory-icon-description"
          ? "Use subcategory icon instead of main category icon"
          : "subcategory-icon-description".tr(),
      onSwitched: (value) {
        updateSettings("subcategoryIcon", value, updateGlobalState: true);
      },
      initialValue: appStateSettings["subcategoryIcon"] ?? false,
      icon: appStateSettings["outlinedIcons"]
          ? Icons.category_outlined
          : Icons.category_rounded,
    );
  }
}

class AutoPayTransactionsSetting extends StatelessWidget {
  const AutoPayTransactionsSetting({super.key});

  @override
  Widget build(BuildContext context) {
    return SettingsContainer(
      title: "auto-mark-transactions".tr(),
      description: "auto-mark-transactions-description".tr(),
      icon: appStateSettings["outlinedIcons"]
          ? Icons.check_circle_outlined
          : Icons.check_circle_rounded,
      onTap: () {
        openBottomSheet(
          context,
          PopupFramework(
            hasPadding: false,
            child: UpcomingOverdueSettings(),
          ),
        );
      },
    );
  }
}

class ShowTransactionsMonthlySpendingSummarySettingToggle
    extends StatelessWidget {
  const ShowTransactionsMonthlySpendingSummarySettingToggle({super.key});

  @override
  Widget build(BuildContext context) {
    return SettingsContainerSwitch(
      title: "monthly-spending-summary".tr(),
      description: "monthly-spending-summary-description".tr(),
      onSwitched: (value) {
        updateSettings("showTransactionsMonthlySpendingSummary", value,
            updateGlobalState: false, pagesNeedingRefresh: [1]);
      },
      initialValue: appStateSettings["showTransactionsMonthlySpendingSummary"],
      icon: appStateSettings["outlinedIcons"]
          ? Icons.balance_outlined
          : Icons.balance_rounded,
    );
  }
}

class ShowTransactionsBalanceTransferTabSettingToggle extends StatelessWidget {
  const ShowTransactionsBalanceTransferTabSettingToggle({super.key});

  @override
  Widget build(BuildContext context) {
    if (Provider.of<AllWallets>(context).indexedByPk.keys.length <= 1)
      return SizedBox.shrink();
    return SettingsContainerSwitch(
      title: "show-balance-transfer-tab".tr(),
      description: "show-balance-transfer-tab-description".tr(),
      onSwitched: (value) {
        updateSettings("showTransactionsBalanceTransferTab", value,
            updateGlobalState: false);
      },
      initialValue: appStateSettings["showTransactionsBalanceTransferTab"],
      icon: appStateSettings["outlinedIcons"]
          ? Icons.compare_arrows_outlined
          : Icons.compare_arrows_rounded,
    );
  }
}

class NetSpendingDayTotalSetting extends StatelessWidget {
  const NetSpendingDayTotalSetting({super.key});

  @override
  Widget build(BuildContext context) {
    return SettingsContainerDropdown(
      title: "date-banner-total".tr(),
      icon: appStateSettings["outlinedIcons"]
          ? Icons.playlist_add_outlined
          : Icons.playlist_add_rounded,
      initial: appStateSettings["netSpendingDayTotal"].toString(),
      items: ["false", "true"],
      onChanged: (value) async {
        updateSettings("netSpendingDayTotal", value == "true" ? true : false,
            updateGlobalState: true, pagesNeedingRefresh: [1]);
      },
      getLabel: (item) {
        if (item == "false") return "day-total".tr().capitalizeFirst;
        if (item == "true") return "net-total".tr().capitalizeFirst;
      },
    );
  }
}

class ShowTransactionsMonthlyAccountBreakdownSettingToggle
    extends StatelessWidget {
  const ShowTransactionsMonthlyAccountBreakdownSettingToggle({super.key});

  @override
  Widget build(BuildContext context) {
    if (Provider.of<AllWallets>(context).indexedByPk.keys.length <= 1) {
      return const SizedBox.shrink();
    }
    return SettingsContainerSwitch(
      title: "account-breakdown".tr() == "account-breakdown"
          ? "Monthly Account Breakdown"
          : "account-breakdown".tr(),
      description: "monthly-account-breakdown-description".tr() ==
              "monthly-account-breakdown-description"
          ? "Display total spending breakdown by account in monthly summaries"
          : "monthly-account-breakdown-description".tr(),
      onSwitched: (value) {
        updateSettings("showTransactionsMonthlyAccountBreakdown", value,
            updateGlobalState: false, pagesNeedingRefresh: [1]);
      },
      initialValue:
          appStateSettings["showTransactionsMonthlyAccountBreakdown"] ?? false,
      icon: appStateSettings["outlinedIcons"]
          ? Icons.pie_chart_outline_rounded
          : Icons.pie_chart_rounded,
    );
  }
}

class MonthlyAccountBreakdown extends StatelessWidget {
  const MonthlyAccountBreakdown({
    required this.startDate,
    required this.endDate,
    required this.searchFilters,
    super.key,
  });

  final DateTime startDate;
  final DateTime endDate;
  final SearchFilters searchFilters;

  @override
  Widget build(BuildContext context) {
    AllWallets allWallets = Provider.of<AllWallets>(context);
    if (allWallets.list.length <= 1) return const SizedBox.shrink();

    return Padding(
      padding: EdgeInsetsDirectional.symmetric(
        horizontal: getHorizontalPaddingConstrained(context) + 13,
        vertical: 4,
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          for (TransactionWallet wallet in allWallets.list)
            StreamBuilder<TotalWithCount?>(
              stream: database.watchTotalWithCountOfWallet(
                isIncome: null,
                allWallets: allWallets,
                cycleSettingsExtension: "",
                followCustomPeriodCycle: false,
                searchFilters:
                    searchFilters.copyWith(walletPks: [wallet.walletPk]),
                forcedDateTimeRange:
                    DateTimeRange(start: startDate, end: endDate),
              ),
              builder: (context, snapshot) {
                double total = snapshot.data?.total ?? 0;
                int count = snapshot.data?.count ?? 0;
                if (count == 0 && total == 0) return const SizedBox.shrink();
                return Padding(
                  padding: const EdgeInsetsDirectional.symmetric(vertical: 2),
                  child: Row(
                    children: [
                      Container(
                        width: 8,
                        height: 8,
                        decoration: BoxDecoration(
                          shape: BoxShape.circle,
                          color: HexColor(wallet.colour,
                              defaultColor:
                                  Theme.of(context).colorScheme.primary),
                        ),
                      ),
                      const SizedBox(width: 8),
                      Expanded(
                        child: TextFont(
                          text: wallet.name,
                          fontSize: 13,
                          maxLines: 1,
                        ),
                      ),
                      TextFont(
                        text: convertToMoney(allWallets, total),
                        fontSize: 13,
                        fontWeight: FontWeight.bold,
                        textColor: total == 0
                            ? getColor(context, "black")
                            : total > 0
                                ? getColor(context, "incomeAmount")
                                : getColor(context, "expenseAmount"),
                      ),
                    ],
                  ),
                );
              },
            ),
        ],
      ),
    );
  }
}

