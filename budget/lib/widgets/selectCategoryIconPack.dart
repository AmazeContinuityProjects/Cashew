import 'package:budget/database/tables.dart';
import 'package:budget/functions.dart';
import 'package:budget/struct/settings.dart';
import 'package:budget/widgets/categoryIcon.dart';
import 'package:budget/widgets/framework/popupFramework.dart';
import 'package:budget/widgets/openBottomSheet.dart';
import 'package:budget/widgets/settingsContainers.dart';
import 'package:easy_localization/easy_localization.dart';
import 'package:flutter/material.dart';

enum CategoryIconPack {
  materialSymbolsOutlined,
  materialSymbolsRounded,
  materialSymbolsSharp,
}

enum CategoryIconShape {
  rounded,
  circle,
  square,
}

class CategoryIconPackSelection extends StatefulWidget {
  const CategoryIconPackSelection({super.key});

  @override
  State<CategoryIconPackSelection> createState() =>
      _CategoryIconPackSelectionState();
}

class _CategoryIconPackSelectionState extends State<CategoryIconPackSelection> {
  @override
  Widget build(BuildContext context) {
    String currentPack =
        appStateSettings["categoryIconPack"] ?? "material_symbols_rounded";
    String currentShape =
        appStateSettings["categoryIconShape"] ?? "rounded";

    return Padding(
      padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        mainAxisSize: MainAxisSize.min,
        children: [
          Center(
            child: Padding(
              padding: const EdgeInsets.all(12),
              child: CategoryIcon(
                category: TransactionCategory(
                  categoryPk: "sample",
                  name: "Sample Category",
                  colour: "FF3F51B5",
                  iconName: "food.png",
                  dateCreated: DateTime.now(),
                  dateTimeModified: null,
                  order: 0,
                  income: false,
                  archived: false,
                ),
                size: 40,
                label: true,
              ),
            ),
          ),
          SettingsHeader(
            title: "icon-pack".tr() == "icon-pack"
                ? "Category Icon Pack"
                : "icon-pack".tr(),
          ),
          SettingsContainerDropdown(
            title: "icon-pack".tr() == "icon-pack"
                ? "Icon Pack"
                : "icon-pack".tr(),
            icon: appStateSettings["outlinedIcons"]
                ? Icons.palette_outlined
                : Icons.palette_rounded,
            initial: currentPack,
            items: const [
              "material_symbols_outlined",
              "material_symbols_rounded",
              "material_symbols_sharp",
            ],
            onChanged: (value) async {
              await updateSettings("categoryIconPack", value,
                  updateGlobalState: true);
              setState(() {});
            },
            getLabel: (item) {
              if (item == "material_symbols_outlined") {
                return "Outlined (Material Symbols)";
              }
              if (item == "material_symbols_sharp") {
                return "Sharp (Material Symbols)";
              }
              return "Rounded (Material Symbols)";
            },
          ),
          SettingsHeader(
            title: "background-shape".tr() == "background-shape"
                ? "Background Shape"
                : "background-shape".tr(),
          ),
          SettingsContainerDropdown(
            title: "shape".tr() == "shape" ? "Shape" : "shape".tr(),
            icon: appStateSettings["outlinedIcons"]
                ? Icons.crop_square_outlined
                : Icons.crop_square_rounded,
            initial: currentShape,
            items: const ["rounded", "circle", "square"],
            onChanged: (value) async {
              await updateSettings("categoryIconShape", value,
                  updateGlobalState: true);
              setState(() {});
            },
            getLabel: (item) {
              if (item == "circle") {
                return "circle".tr() == "circle" ? "Circle" : "circle".tr();
              }
              if (item == "square") {
                return "square".tr() == "square" ? "Square" : "square".tr();
              }
              return "rounded".tr() == "rounded"
                  ? "Rounded Rectangle"
                  : "rounded".tr();
            },
          ),
        ],
      ),
    );
  }
}

class PickCategoryIconPackSetting extends StatelessWidget {
  const PickCategoryIconPackSetting({super.key});

  @override
  Widget build(BuildContext context) {
    return SettingsContainer(
      title: "category-icon-pack".tr() == "category-icon-pack"
          ? "Category Icon Pack & Shape"
          : "category-icon-pack".tr(),
      icon: appStateSettings["outlinedIcons"]
          ? Icons.category_outlined
          : Icons.category_rounded,
      onTap: () {
        openBottomSheet(
          context,
          PopupFramework(
            title: "category-settings".tr() == "category-settings"
                ? "Category Icon Style"
                : "category-settings".tr(),
            child: const CategoryIconPackSelection(),
          ),
        );
      },
    );
  }
}
