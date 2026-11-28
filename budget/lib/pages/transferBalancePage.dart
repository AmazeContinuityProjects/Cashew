import 'package:budget/database/tables.dart';
import 'package:budget/functions.dart';
import 'package:budget/pages/addWalletPage.dart';
import 'package:budget/widgets/framework/pageFramework.dart';
import 'package:easy_localization/easy_localization.dart';
import 'package:flutter/material.dart';

class TransferBalancePage extends StatelessWidget {
  const TransferBalancePage({
    this.wallet,
    this.allowEditWallet = true,
    this.showAllEditDetails = true,
    this.initialAmount,
    this.initialDate,
    this.initialTitle,
    this.initialObjectiveLoanPk,
    this.initialIsNegative,
    this.initialCustomExchangeRate,
    super.key,
  });

  final TransactionWallet? wallet;
  final bool allowEditWallet;
  final bool showAllEditDetails;
  final double? initialAmount;
  final DateTime? initialDate;
  final String? initialTitle;
  final String? initialObjectiveLoanPk;
  final bool? initialIsNegative;
  final double? initialCustomExchangeRate;

  @override
  Widget build(BuildContext context) {
    return PageFramework(
      dragDownToDismiss: true,
      title: "transfer-balance".tr(),
      listWidgets: [
        TransferBalancePopup(
          wallet: wallet,
          allowEditWallet: allowEditWallet,
          showAllEditDetails: showAllEditDetails,
          initialAmount: initialAmount,
          initialDate: initialDate,
          initialTitle: initialTitle,
          initialObjectiveLoanPk: initialObjectiveLoanPk,
          initialIsNegative: initialIsNegative,
          initialCustomExchangeRate: initialCustomExchangeRate,
        ),
      ],
    );
  }
}

void openTransferBalancePage(
  BuildContext context, {
  TransactionWallet? wallet,
  bool allowEditWallet = true,
  double? initialCustomExchangeRate,
}) {
  pushRoute(
    context,
    TransferBalancePage(
      wallet: wallet,
      allowEditWallet: allowEditWallet,
      initialCustomExchangeRate: initialCustomExchangeRate,
    ),
  );
}
