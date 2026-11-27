import 'package:flutter/gestures.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:budget/database/tables.dart';
import 'package:budget/functions.dart';
import 'package:budget/struct/currencyFunctions.dart';
import 'package:budget/struct/defaultPreferences.dart';
import 'package:budget/struct/keyboardIntents.dart';
import 'package:budget/struct/navBarIconsData.dart';
import 'package:budget/struct/settings.dart';
import 'package:budget/widgets/tappable.dart';

void main() {
  setUp(() async {
    appStateSettings.clear();
    final defaults = await getDefaultPreferences();
    appStateSettings.addAll(defaults);
  });

  group('Issue #63: Navigation bar tabs setting & configuration', () {
    test('getSelectableNavBarShortcutKeys returns standard valid shortcut keys', () {
      final keys = getSelectableNavBarShortcutKeys();
      expect(keys.contains("home"), isTrue);
      expect(keys.contains("transactions"), isTrue);
      expect(keys.contains("budgets"), isTrue);
      expect(keys.contains("goals"), isTrue);
      expect(keys.contains("allSpending"), isTrue);
      expect(keys.contains("subscriptions"), isTrue);
      expect(keys.contains("scheduled"), isTrue);
      expect(keys.contains("loans"), isTrue);
    });

    test('getNavBarShortcutKey returns correct setting keys for slots', () {
      expect(getNavBarShortcutKey(0), equals("customNavBarShortcut0"));
      expect(getNavBarShortcutKey(1), equals("customNavBarShortcut1"));
      expect(getNavBarShortcutKey(2), equals("customNavBarShortcut2"));
    });

    test('getNavBarShortcutValue returns defaults or custom configured values', () {
      expect(getNavBarShortcutValue(0), equals("home"));
      expect(getNavBarShortcutValue(1), equals("transactions"));
      expect(getNavBarShortcutValue(2), equals("budgets"));

      appStateSettings["customNavBarShortcut1"] = "allSpending";
      expect(getNavBarShortcutValue(1), equals("allSpending"));
    });

    test('setNavBarShortcutValue updates appStateSettings', () {
      setNavBarShortcutValue(2, "goals");
      expect(appStateSettings["customNavBarShortcut2"], equals("goals"));
      expect(getNavBarShortcutValue(2), equals("goals"));
    });
  });

  group('Issue #64: Prompt for upcoming transaction amount when paid setting', () {
    test('default preferences contain promptForUpcomingTransactionAmountWhenPaid setting', () async {
      final defaults = await getDefaultPreferences();
      expect(defaults.containsKey("promptForUpcomingTransactionAmountWhenPaid"), isTrue);
      expect(defaults["promptForUpcomingTransactionAmountWhenPaid"], isFalse);
    });

    test('promptForUpcomingTransactionAmountWhenPaid can be toggled', () {
      expect(appStateSettings["promptForUpcomingTransactionAmountWhenPaid"], isFalse);
      appStateSettings["promptForUpcomingTransactionAmountWhenPaid"] = true;
      expect(appStateSettings["promptForUpcomingTransactionAmountWhenPaid"], isTrue);
    });
  });

  group('Issue #65: Net total style setting (colorful/simple)', () {
    test('default preferences contain netTotalsColorful setting', () async {
      final defaults = await getDefaultPreferences();
      expect(defaults.containsKey("netTotalsColorful"), isTrue);
      expect(defaults["netTotalsColorful"], isFalse);
    });

    test('netTotalsColorful can be toggled', () {
      appStateSettings["netTotalsColorful"] = true;
      expect(appStateSettings["netTotalsColorful"], isTrue);
      appStateSettings["netTotalsColorful"] = false;
      expect(appStateSettings["netTotalsColorful"], isFalse);
    });
  });

  group('Issue #66: Custom currency number format (symbol vs code)', () {
    test('default preferences contain useCurrencyCode and currencyNumberFormat', () async {
      final defaults = await getDefaultPreferences();
      expect(defaults.containsKey("useCurrencyCode"), isTrue);
      expect(defaults["useCurrencyCode"], isFalse);
      expect(defaults.containsKey("currencyNumberFormat"), isTrue);
      expect(defaults["currencyNumberFormat"], equals("symbol"));
    });

    test('getCurrencyCode returns uppercase currency code', () {
      expect(getCurrencyCode("usd"), equals("USD"));
      expect(getCurrencyCode("eur"), equals("EUR"));
      expect(getCurrencyCode("jpy"), equals("JPY"));
      expect(getCurrencyCode(null), equals(""));
    });

    test('getCurrencySymbol returns symbol from currenciesJSON', () {
      currenciesJSON = {
        "usd": {"Symbol": "\$"},
        "eur": {"Symbol": "€"},
        "gbp": {"Symbol": "£"},
      };
      expect(getCurrencySymbol("usd"), equals("\$"));
      expect(getCurrencySymbol("eur"), equals("€"));
      expect(getCurrencySymbol("gbp"), equals("£"));
      expect(getCurrencySymbol(null), equals(""));
    });

    test('getCurrencyString respects useCurrencyCode and currencyNumberFormat settings', () {
      currenciesJSON = {
        "usd": {"Symbol": "\$"},
      };
      AllWallets allWallets = AllWallets(list: [], indexedByPk: {});

      // By default, symbol is used
      appStateSettings["useCurrencyCode"] = false;
      appStateSettings["currencyNumberFormat"] = "symbol";
      expect(getCurrencyString(allWallets, currencyKey: "usd"), equals("\$"));

      // When useCurrencyCode is true, currency code is returned
      appStateSettings["useCurrencyCode"] = true;
      expect(getCurrencyString(allWallets, currencyKey: "usd"), equals("USD"));

      // When currencyNumberFormat is "code", currency code is returned
      appStateSettings["useCurrencyCode"] = false;
      appStateSettings["currencyNumberFormat"] = "code";
      expect(getCurrencyString(allWallets, currencyKey: "usd"), equals("USD"));
    });
  });

  group('Issue #67: Reworked number format settings (delimiter & decimal presets)', () {
    test('numberFormatPresets contains standard delimiter and decimal combinations', () {
      expect(numberFormatPresets.length, greaterThanOrEqualTo(6));
      final standard = numberFormatPresets.firstWhere((p) => p.label == "1,234.56");
      expect(standard.delimiter, equals(","));
      expect(standard.decimal, equals("."));

      final european = numberFormatPresets.firstWhere((p) => p.label == "1.234,56");
      expect(european.delimiter, equals("."));
      expect(european.decimal, equals(","));

      final spaceComma = numberFormatPresets.firstWhere((p) => p.label == "1 234,56");
      expect(spaceComma.delimiter, equals(" "));
      expect(spaceComma.decimal, equals(","));

      final swiss = numberFormatPresets.firstWhere((p) => p.label == "1'234.56");
      expect(swiss.delimiter, equals("'"));
      expect(swiss.decimal, equals("."));

      final noDelimiter = numberFormatPresets.firstWhere((p) => p.label == "1234.56");
      expect(noDelimiter.delimiter, equals(""));
      expect(noDelimiter.decimal, equals("."));
    });

    test('formatOutputWithNewDelimiterAndDecimal formats standard, european, space, and swiss formats', () {
      appStateSettings["numberFormatCurrencyFirst"] = true;

      // Standard 1,234.56
      String outStandard = formatOutputWithNewDelimiterAndDecimal(
        amount: 1234.56,
        input: "1,234.56",
        delimiter: ",",
        decimal: ".",
        symbol: "\$",
        currencyName: null,
      );
      expect(outStandard, equals("\$1,234.56"));

      // European 1.234,56
      String outEuropean = formatOutputWithNewDelimiterAndDecimal(
        amount: 1234.56,
        input: "1,234.56",
        delimiter: ".",
        decimal: ",",
        symbol: "€",
        currencyName: null,
      );
      expect(outEuropean, equals("€1.234,56"));

      // Space delimiter 1 234,56
      String outSpace = formatOutputWithNewDelimiterAndDecimal(
        amount: 1234.56,
        input: "1,234.56",
        delimiter: " ",
        decimal: ",",
        symbol: "€",
        currencyName: null,
      );
      expect(outSpace, equals("€1 234,56"));

      // Swiss delimiter 1'234.56
      String outSwiss = formatOutputWithNewDelimiterAndDecimal(
        amount: 1234.56,
        input: "1,234.56",
        delimiter: "'",
        decimal: ".",
        symbol: "CHF",
        currencyName: null,
      );
      expect(outSwiss, equals("CHF 1'234.56"));

      // No delimiter 1234.56
      String outNoDelim = formatOutputWithNewDelimiterAndDecimal(
        amount: 1234.56,
        input: "1,234.56",
        delimiter: "",
        decimal: ".",
        symbol: "\$",
        currencyName: null,
      );
      expect(outNoDelim, equals("\$1234.56"));
    });

    test('formatOutputWithNewDelimiterAndDecimal handles currency code spacing and position', () {
      // Currency first with code adds space
      appStateSettings["numberFormatCurrencyFirst"] = true;
      String outCodeFirst = formatOutputWithNewDelimiterAndDecimal(
        amount: 50.00,
        input: "50.00",
        delimiter: ",",
        decimal: ".",
        symbol: "USD",
        currencyName: null,
      );
      expect(outCodeFirst, equals("USD 50.00"));

      // Currency last
      appStateSettings["numberFormatCurrencyFirst"] = false;
      String outCodeLast = formatOutputWithNewDelimiterAndDecimal(
        amount: 50.00,
        input: "50.00",
        delimiter: ",",
        decimal: ".",
        symbol: "USD",
        currencyName: null,
      );
      expect(outCodeLast, equals("50.00 USD"));

      // Negative number formatting
      String outNegative = formatOutputWithNewDelimiterAndDecimal(
        amount: -50.00,
        input: "-50.00",
        delimiter: ",",
        decimal: ".",
        symbol: "\$",
        currencyName: null,
      );
      expect(outNegative, equals("-50.00  \$"));
    });
  });

  group('Issue #36: Wire CallbackShortcuts for navigation, numpad input, and delete', () {
    test('shortcuts and keyboardIntents contain DeleteIntent and BackIntent', () {
      expect(keyboardIntents.containsKey(DeleteIntent), isTrue);
      expect(keyboardIntents.containsKey(BackIntent), isTrue);
      expect(keyboardIntents.containsKey(NumpadDigitIntent), isTrue);
      expect(shortcuts.containsKey(LogicalKeySet(LogicalKeyboardKey.delete)), isTrue);
      expect(shortcuts.containsKey(LogicalKeySet(LogicalKeyboardKey.alt, LogicalKeyboardKey.arrowLeft)), isTrue);
      expect(shortcuts.containsKey(LogicalKeySet(LogicalKeyboardKey.control, LogicalKeyboardKey.keyW)), isTrue);
    });

    testWidgets('getPageKeyboardShortcuts provides callbacks for Escape, Back, Delete, and Numpad', (WidgetTester tester) async {
      bool backCalled = false;
      bool deleteCalled = false;
      String numpadInput = "";

      await tester.pumpWidget(
        MaterialApp(
          home: Builder(
            builder: (context) {
              final bindings = getPageKeyboardShortcuts(
                context: context,
                onBack: () => backCalled = true,
                onDelete: () => deleteCalled = true,
                onNumpadInput: (digit) => numpadInput = digit,
              );

              // Test Escape shortcut
              bindings[const SingleActivator(LogicalKeyboardKey.escape)]?.call();
              expect(backCalled, isTrue);

              // Test Delete shortcut
              bindings[const SingleActivator(LogicalKeyboardKey.delete)]?.call();
              expect(deleteCalled, isTrue);

              // Test Numpad shortcut (e.g. numpad5)
              final numpad5Key = bindings.keys.firstWhere(
                (k) => k is SingleActivator && k.trigger == LogicalKeyboardKey.numpad5,
              );
              bindings[numpad5Key]?.call();
              expect(numpadInput, equals("5"));

              return Container();
            },
          ),
        ),
      );
    });

    test('GlobalKeyboardAction invokes globalDeleteAction and globalNumpadAction', () {
      bool deleteInvoked = false;
      globalDeleteAction = () => deleteInvoked = true;
      final deleteAction = keyboardIntents[DeleteIntent];
      deleteAction?.invoke(const DeleteIntent());
      expect(deleteInvoked, isTrue);
      globalDeleteAction = null;

      String numpadDigit = "";
      globalNumpadAction = (d) => numpadDigit = d;
      final numpadAction = keyboardIntents[NumpadDigitIntent];
      numpadAction?.invoke(const NumpadDigitIntent("9"));
      expect(numpadDigit, equals("9"));
      globalNumpadAction = null;
    });
  });

  group('Issue #37: Right-click context menu and secondary tap support', () {
    testWidgets('Tappable supports onSecondaryTap and onSecondaryTapUp callbacks', (WidgetTester tester) async {
      bool secondaryTapCalled = false;
      bool secondaryTapUpCalled = false;

      await tester.pumpWidget(
        MaterialApp(
          home: Scaffold(
            body: Tappable(
              onSecondaryTap: () {
                secondaryTapCalled = true;
              },
              onSecondaryTapUp: (details) {
                secondaryTapUpCalled = true;
              },
              child: const Text('Right-Click Target'),
            ),
          ),
        ),
      );

      // Perform a right-click (secondary mouse button tap)
      final target = find.text('Right-Click Target');
      expect(target, findsOneWidget);

      final center = tester.getCenter(target);
      final TestGesture gesture = await tester.createGesture(
        kind: PointerDeviceKind.mouse,
        buttons: kSecondaryMouseButton,
      );

      await gesture.down(center);
      await gesture.up();
      await tester.pump();

      expect(secondaryTapCalled, isTrue);
      expect(secondaryTapUpCalled, isTrue);
    });
  });
}
