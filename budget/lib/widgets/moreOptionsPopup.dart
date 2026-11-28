import 'package:budget/database/tables.dart';
import 'package:budget/functions.dart';
import 'package:budget/pages/addTransactionPage.dart';
import 'package:budget/struct/databaseGlobal.dart';
import 'package:budget/struct/settings.dart';
import 'package:budget/widgets/framework/popupFramework.dart';
import 'package:budget/widgets/openBottomSheet.dart';
import 'package:budget/widgets/openPopup.dart';
import 'package:budget/widgets/settingsContainers.dart';
import 'package:easy_localization/easy_localization.dart';
import 'package:flutter/material.dart';

Future<dynamic> openTransactionMoreOptionsPopup(
  BuildContext context, {
  required Transaction transaction,
}) {
  return openBottomSheet(
    context,
    TransactionMoreOptionsPopup(transaction: transaction),
  );
}

class TransactionMoreOptionsPopup extends StatelessWidget {
  const TransactionMoreOptionsPopup({
    required this.transaction,
    super.key,
  });

  final Transaction transaction;

  @override
  Widget build(BuildContext context) {
    return PopupFramework(
      title: "more-options".tr(),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          SettingsContainer(
            icon: transaction.pinned
                ? (appStateSettings["outlinedIcons"]
                    ? Icons.push_pin_outlined
                    : Icons.push_pin_rounded)
                : (appStateSettings["outlinedIcons"]
                    ? Icons.push_pin_outlined
                    : Icons.push_pin_rounded),
            title: transaction.pinned ? "unpin".tr() : "pin".tr(),
            description: transaction.pinned
                ? "unpin-transaction-description".tr()
                : "pin-transaction-description".tr(),
            onTap: () async {
              popRoute(context);
              await database.createOrUpdateTransaction(
                transaction.copyWith(pinned: !transaction.pinned),
              );
            },
          ),
          SettingsContainer(
            icon: appStateSettings["outlinedIcons"]
                ? Icons.edit_outlined
                : Icons.edit_rounded,
            title: "edit-transaction".tr(),
            onTap: () {
              popRoute(context);
              pushRoute(
                context,
                AddTransactionPage(
                  transaction: transaction,
                  routesToPopAfterDelete: RoutesToPopAfterDelete.One,
                ),
              );
            },
          ),
          SettingsContainer(
            icon: appStateSettings["outlinedIcons"]
                ? Icons.delete_outlined
                : Icons.delete_rounded,
            title: "delete-transaction".tr(),
            onTap: () {
              popRoute(context);
              deleteTransactionPopup(
                context,
                transaction: transaction,
                category: null,
                routesToPopAfterDelete: RoutesToPopAfterDelete.None,
              );
            },
          ),
        ],
      ),
    );
  }
}

// Alias for generic name referenced in requirements
typedef MoreOptionsPopup = TransactionMoreOptionsPopup;
