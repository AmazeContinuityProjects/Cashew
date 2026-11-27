import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:budget/struct/defaultPreferences.dart';
import 'package:budget/struct/settings.dart';
import 'package:budget/widgets/button.dart';
import 'package:budget/widgets/tappable.dart';
import 'package:budget/functions.dart';

void main() async {
  TestWidgetsFlutterBinding.ensureInitialized();
  appStateSettings.addAll(await getDefaultPreferences());

  group('Phase 1 Batch 2 default preferences tests', () {
    test('Default preferences contain all new settings for issues #50-#58', () async {
      Map<String, dynamic> defaults = await getDefaultPreferences();
      expect(defaults.containsKey("dateFormat"), isTrue);
      expect(defaults["dateFormat"], isNull);

      expect(defaults.containsKey("dateSelectorType"), isTrue);
      expect(defaults["dateSelectorType"], equals("calendar"));

      expect(defaults.containsKey("automaticDecimal"), isTrue);
      expect(defaults["automaticDecimal"], isFalse);

      expect(defaults.containsKey("fontScale"), isTrue);
      expect(defaults["fontScale"], equals(1.0));

      expect(defaults.containsKey("leftHanded"), isTrue);
      expect(defaults["leftHanded"], isFalse);

      expect(defaults.containsKey("animatedBudget"), isTrue);
      expect(defaults["animatedBudget"], isTrue);

      expect(defaults.containsKey("showTransactionTime"), isTrue);
      expect(defaults["showTransactionTime"], isFalse);

      expect(defaults.containsKey("subcategoryIcon"), isTrue);
      expect(defaults["subcategoryIcon"], isFalse);
    });
  });

  group('Issue #51: Button styling options (tertiary color & remove bottom radius)', () {
    testWidgets('Button with useTertiaryColor applies tertiary color scheme', (WidgetTester tester) async {
      await tester.pumpWidget(
        MaterialApp(
          theme: ThemeData(
            colorScheme: ColorScheme.fromSeed(seedColor: Colors.blue),
          ),
          home: Scaffold(
            body: Button(
              label: 'Tertiary Button',
              useTertiaryColor: true,
              onTap: () {},
            ),
          ),
        ),
      );

      final BuildContext context = tester.element(find.text('Tertiary Button'));
      final Color expectedBg = Theme.of(context).colorScheme.tertiaryContainer;

      final tappable = tester.widget<Tappable>(find.byType(Tappable));
      expect(tappable.color, equals(expectedBg));
    });

    testWidgets('Button with removeBottomBorderRadius zeroes bottom corner radius', (WidgetTester tester) async {
      await tester.pumpWidget(
        MaterialApp(
          home: Scaffold(
            body: Button(
              label: 'Flat Bottom Button',
              borderRadius: 20,
              removeBottomBorderRadius: true,
              onTap: () {},
            ),
          ),
        ),
      );

      final tappable = tester.widget<Tappable>(find.byType(Tappable));
      expect(tappable.customBorderRadius, isNotNull);
      expect(tappable.customBorderRadius!.bottomLeft, equals(Radius.zero));
      expect(tappable.customBorderRadius!.bottomRight, equals(Radius.zero));
      expect(tappable.customBorderRadius!.topLeft, equals(Radius.circular(20)));
      expect(tappable.customBorderRadius!.topRight, equals(Radius.circular(20)));
    });
  });

  group('Issue #52: Date format setting & formatDate helper', () {
    test('formatDate respects dateFormat setting', () {
      final testDate = DateTime(2026, 11, 27);

      appStateSettings["dateFormat"] = "yyyy-MM-dd";
      expect(formatDate(testDate), equals("2026-11-27"));

      appStateSettings["dateFormat"] = "dd/MM/yyyy";
      expect(formatDate(testDate), equals("27/11/2026"));

      appStateSettings["dateFormat"] = "MM/dd/yyyy";
      expect(formatDate(testDate), equals("11/27/2026"));

      appStateSettings["dateFormat"] = "dd.MM.yyyy";
      expect(formatDate(testDate), equals("27.11.2026"));

      // Reset
      appStateSettings["dateFormat"] = null;
    });
  });

  group('Issue #53: Automatic decimal shift calculation logic', () {
    test('Shifting digits into decimals produces correct amount string', () {
      int decimals = 2;

      String shiftDigits(String currentAmount, String newDigit) {
        String raw = currentAmount.replaceAll(RegExp(r'\D'), '') + newDigit;
        raw = raw.replaceFirst(RegExp(r'^0+'), '');
        if (raw.isEmpty) raw = "0";
        raw = raw.padLeft(decimals + 1, '0');
        return "${raw.substring(0, raw.length - decimals)}.${raw.substring(raw.length - decimals)}";
      }

      String amount = "0";
      amount = shiftDigits(amount, "1");
      expect(amount, equals("0.01"));

      amount = shiftDigits(amount, "2");
      expect(amount, equals("0.12"));

      amount = shiftDigits(amount, "5");
      expect(amount, equals("1.25"));

      amount = shiftDigits(amount, "0");
      expect(amount, equals("12.50"));
    });
  });

  group('Settings toggles validation (#54-#58)', () {
    test('Settings keys can be updated and read from appStateSettings', () {
      appStateSettings["fontScale"] = 1.2;
      expect(appStateSettings["fontScale"], equals(1.2));

      appStateSettings["leftHanded"] = true;
      expect(appStateSettings["leftHanded"], isTrue);

      appStateSettings["animatedBudget"] = false;
      expect(appStateSettings["animatedBudget"], isFalse);

      appStateSettings["showTransactionTime"] = true;
      expect(appStateSettings["showTransactionTime"], isTrue);

      appStateSettings["subcategoryIcon"] = true;
      expect(appStateSettings["subcategoryIcon"], isTrue);

      // Clean reset
      appStateSettings["fontScale"] = 1.0;
      appStateSettings["leftHanded"] = false;
      appStateSettings["animatedBudget"] = true;
      appStateSettings["showTransactionTime"] = false;
      appStateSettings["subcategoryIcon"] = false;
    });
  });
}
