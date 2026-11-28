import 'package:budget/colors.dart';
import 'package:budget/database/tables.dart';
import 'package:budget/functions.dart';
import 'package:budget/struct/settings.dart';
import 'package:budget/widgets/button.dart';
import 'package:budget/widgets/framework/pageFramework.dart';
import 'package:budget/widgets/openPopup.dart';
import 'package:budget/widgets/reorderableEnabledDisabledSliverList.dart';
import 'package:budget/widgets/settingsContainers.dart';
import 'package:budget/widgets/textWidgets.dart';
import 'package:easy_localization/easy_localization.dart';
import 'package:flutter/material.dart';

class EditAddTransactionOrderPage extends StatefulWidget {
  const EditAddTransactionOrderPage({super.key});

  @override
  State<EditAddTransactionOrderPage> createState() =>
      _EditAddTransactionOrderPageState();
}

class _EditAddTransactionOrderPageState
    extends State<EditAddTransactionOrderPage> {
  late List<String> itemKeys;
  late Map<String, ReorderableEnabledDisabledItem> itemsMap;

  @override
  void initState() {
    super.initState();
    _loadItems();
  }

  void _loadItems() {
    List<dynamic> savedOrder = appStateSettings["promptsOrder"] ?? [];
    List<String> defaultKeys = ["title", "category", "amount"];

    List<String> merged = [];
    for (var k in savedOrder) {
      if (defaultKeys.contains(k.toString()) &&
          !merged.contains(k.toString())) {
        merged.add(k.toString());
      }
    }
    for (var k in defaultKeys) {
      if (!merged.contains(k)) {
        merged.add(k);
      }
    }

    itemKeys = merged;

    itemsMap = {
      "title": ReorderableEnabledDisabledItem(
        id: "title",
        name: "title".tr() == "title" ? "Title" : "title".tr(),
        icon: appStateSettings["outlinedIcons"]
            ? Icons.title_outlined
            : Icons.title_rounded,
        isEnabled: appStateSettings["askForTransactionTitle"] ?? true,
        onSwitched: (val) {
          updateSettings("askForTransactionTitle", val,
              updateGlobalState: true);
          setState(() {
            _loadItems();
          });
        },
      ),
      "category": ReorderableEnabledDisabledItem(
        id: "category",
        name: "category".tr() == "category" ? "Category" : "category".tr(),
        icon: appStateSettings["outlinedIcons"]
            ? Icons.category_outlined
            : Icons.category_rounded,
        isEnabled: appStateSettings["askForTransactionCategory"] ?? true,
        onSwitched: (val) {
          updateSettings("askForTransactionCategory", val,
              updateGlobalState: true);
          setState(() {
            _loadItems();
          });
        },
      ),
      "amount": ReorderableEnabledDisabledItem(
        id: "amount",
        name: "amount".tr() == "amount" ? "Amount" : "amount".tr(),
        icon: appStateSettings["outlinedIcons"]
            ? Icons.calculate_outlined
            : Icons.calculate_rounded,
        isEnabled: appStateSettings["askForTransactionAmount"] ?? true,
        onSwitched: (val) {
          updateSettings("askForTransactionAmount", val,
              updateGlobalState: true);
          setState(() {
            _loadItems();
          });
        },
      ),
    };
  }

  void _onReorder(int oldIndex, int newIndex) {
    setState(() {
      if (oldIndex < newIndex) {
        newIndex -= 1;
      }
      final String item = itemKeys.removeAt(oldIndex);
      itemKeys.insert(newIndex, item);
    });
    updateSettings("promptsOrder", itemKeys, updateGlobalState: true);
  }

  void _resetToDefault() {
    List<String> defaultKeys = ["title", "category", "amount"];
    updateSettings("promptsOrder", defaultKeys, updateGlobalState: true);
    updateSettings("askForTransactionTitle", true, updateGlobalState: true);
    updateSettings("askForTransactionCategory", true, updateGlobalState: true);
    updateSettings("askForTransactionAmount", true, updateGlobalState: true);
    setState(() {
      _loadItems();
    });
  }

  @override
  Widget build(BuildContext context) {
    return PageFramework(
      dragDownToDismiss: true,
      horizontalPaddingConstrained: true,
      title: "add-transaction-flow".tr() == "add-transaction-flow"
          ? "Add Transaction Flow"
          : "add-transaction-flow".tr(),
      actions: [
        IconButton(
          tooltip: "reset".tr() == "reset" ? "Reset" : "reset".tr(),
          icon: Icon(appStateSettings["outlinedIcons"]
              ? Icons.restart_alt_outlined
              : Icons.restart_alt_rounded),
          onPressed: _resetToDefault,
        ),
      ],
      slivers: [
        SliverToBoxAdapter(
          child: Padding(
            padding: const EdgeInsetsDirectional.only(
              start: 20,
              end: 20,
              top: 10,
              bottom: 14,
            ),
            child: TextFont(
              text: "customize-prompts-order-description".tr() ==
                      "customize-prompts-order-description"
                  ? "Reorder or disable prompts that appear when creating a new transaction."
                  : "customize-prompts-order-description".tr(),
              fontSize: 14,
              textColor: getColor(context, "textLight"),
              maxLines: 3,
            ),
          ),
        ),
        ReorderableEnabledDisabledSliverList(
          itemKeys: itemKeys,
          itemsMap: itemsMap,
          onReorder: _onReorder,
        ),
      ],
    );
  }
}
