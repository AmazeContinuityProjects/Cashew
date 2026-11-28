import 'package:budget/database/tables.dart';
import 'package:budget/functions.dart';
import 'package:budget/pages/addWalletPage.dart';
import 'package:budget/widgets/framework/pageFramework.dart';
import 'package:easy_localization/easy_localization.dart';
import 'package:flutter/material.dart';

class CorrectTotalBalancePage extends StatelessWidget {
  const CorrectTotalBalancePage({
    required this.wallet,
    this.showAllEditDetails = true,
    super.key,
  });

  final TransactionWallet wallet;
  final bool showAllEditDetails;

  @override
  Widget build(BuildContext context) {
    return PageFramework(
      dragDownToDismiss: true,
      title: "correct-total-balance".tr(),
      listWidgets: [
        CorrectBalancePopup(
          wallet: wallet,
          showAllEditDetails: showAllEditDetails,
        ),
      ],
    );
  }
}

void openCorrectTotalBalancePage(
  BuildContext context, {
  required TransactionWallet wallet,
}) {
  pushRoute(
    context,
    CorrectTotalBalancePage(
      wallet: wallet,
    ),
  );
}
