import 'package:flutter_test/flutter_test.dart';
import 'package:budget/widgets/showChangelog.dart';
import 'package:budget/widgets/navigationFramework.dart';
import 'package:budget/struct/keyboardIntents.dart';
import 'package:budget/struct/settings.dart';
import 'package:budget/struct/defaultPreferences.dart';

void main() async {
  TestWidgetsFlutterBinding.ensureInitialized();
  appStateSettings.addAll(await getDefaultPreferences());
  group('Changelog version parsing and major/minor filtering tests', () {
    test('isMajorOrMinorVersion correctly identifies major, minor, and patch versions', () {
      expect(isMajorOrMinorVersion('6.0.0'), isTrue);
      expect(isMajorOrMinorVersion('6.6.0'), isTrue);
      expect(isMajorOrMinorVersion('5.3.0'), isTrue);
      expect(isMajorOrMinorVersion('v6.5.0'), isTrue);

      // Patch versions
      expect(isMajorOrMinorVersion('5.3.5'), isFalse);
      expect(isMajorOrMinorVersion('5.3.2'), isFalse);
      expect(isMajorOrMinorVersion('6.7.2'), isFalse);
    });

    test('isPatchOnlyUpdate correctly identifies whether an update is patch-only', () {
      // Patch-only update: major and minor stay same, patch changes
      expect(isPatchOnlyUpdate('5.3.0', '5.3.5'), isTrue);
      expect(isPatchOnlyUpdate('6.5.0', '6.5.1'), isTrue);
      expect(isPatchOnlyUpdate('v6.6.0', 'v6.6.2'), isTrue);

      // Major or minor bump: not patch-only
      expect(isPatchOnlyUpdate('5.3.5', '5.4.0'), isFalse);
      expect(isPatchOnlyUpdate('5.4.3', '6.0.0'), isFalse);
      expect(isPatchOnlyUpdate('6.5.0', '6.6.0'), isFalse);
      expect(isPatchOnlyUpdate('', '6.6.0'), isFalse);
    });

    test('parseVersionInt parses version triples properly for ordering', () {
      expect(parseVersionInt('5.3.0'), equals(50300));
      expect(parseVersionInt('5.3.5'), equals(50305));
      expect(parseVersionInt('5.4.0'), equals(50400));
      expect(parseVersionInt('6.0.0'), equals(60000));
      expect(parseVersionInt('5.3.5') < parseVersionInt('5.4.0'), isTrue);
      expect(parseVersionInt('5.3.0') < parseVersionInt('5.3.5'), isTrue);
    });
  });

  group('Navigation first enabled tab tests', () {
    test('getFirstEnabledNavbarIndex defaults to home (0) or configured shortcut', () {
      appStateSettings["customNavBarShortcut0"] = "home";
      expect(getFirstEnabledNavbarIndex(), equals(0));

      appStateSettings["customNavBarShortcut0"] = "transactions";
      expect(getFirstEnabledNavbarIndex(), equals(1));

      appStateSettings["customNavBarShortcut0"] = "budgets";
      expect(getFirstEnabledNavbarIndex(), equals(2));

      // Reset to default
      appStateSettings["customNavBarShortcut0"] = "home";
    });
  });

  group('Keyboard focus test', () {
    test('isFocusedOnEditableText returns false when no primaryFocus exists', () {
      expect(isFocusedOnEditableText(), isFalse);
    });
  });
}
