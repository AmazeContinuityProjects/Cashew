import 'package:budget/main.dart';
import 'package:budget/widgets/navigationFramework.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';

bool isFocusedOnEditableText() {
  final focusContext = FocusManager.instance.primaryFocus?.context;
  if (focusContext == null) return false;
  return focusContext.widget is EditableText ||
      focusContext.findAncestorWidgetOfExactType<EditableText>() != null;
}

class GlobalKeyboardAction<T extends Intent> extends Action<T> {
  GlobalKeyboardAction(this.onInvokeCallback);
  final Object? Function(T intent) onInvokeCallback;

  @override
  bool isEnabled(T intent) {
    if (isFocusedOnEditableText()) return false;
    return true;
  }

  @override
  bool consumesKey(T intent) => isEnabled(intent);

  @override
  Object? invoke(T intent) {
    if (isFocusedOnEditableText()) return null;
    return onInvokeCallback(intent);
  }
}

Map<Type, Action<Intent>> keyboardIntents = {
  EscapeIntent: GlobalKeyboardAction<EscapeIntent>(
    (EscapeIntent intent) {
      if (navigatorKey.currentState!.canPop())
        navigatorKey.currentState!.pop();
      else
        pageNavigationFrameworkKey.currentState!
            .changePage(getFirstEnabledNavbarIndex(), switchNavbar: true);
      return null;
    },
  ),
  Digit1Intent: GlobalKeyboardAction<Digit1Intent>(
    (Digit1Intent intent) {
      // we are on the root of navigation pages
      if (!navigatorKey.currentState!.canPop())
        pageNavigationFrameworkKey.currentState!
            .changePage(0, switchNavbar: true);
      return null;
    },
  ),
  Digit2Intent: GlobalKeyboardAction<Digit2Intent>(
    (Digit2Intent intent) {
      // we are on the root of navigation pages
      if (!navigatorKey.currentState!.canPop())
        pageNavigationFrameworkKey.currentState!
            .changePage(1, switchNavbar: true);
      return null;
    },
  ),
  Digit3Intent: GlobalKeyboardAction<Digit3Intent>(
    (Digit3Intent intent) {
      // we are on the root of navigation pages
      if (!navigatorKey.currentState!.canPop())
        pageNavigationFrameworkKey.currentState!
            .changePage(2, switchNavbar: true);
      return null;
    },
  ),
  Digit4Intent: GlobalKeyboardAction<Digit4Intent>(
    (Digit4Intent intent) {
      // we are on the root of navigation pages
      if (!navigatorKey.currentState!.canPop())
        pageNavigationFrameworkKey.currentState!
            .changePage(3, switchNavbar: true);
      return null;
    },
  ),
};

Map<ShortcutActivator, Intent> shortcuts = {
  LogicalKeySet(LogicalKeyboardKey.escape): const EscapeIntent(),
  LogicalKeySet(LogicalKeyboardKey.control, LogicalKeyboardKey.digit1):
      const Digit1Intent(),
  LogicalKeySet(LogicalKeyboardKey.control, LogicalKeyboardKey.digit2):
      const Digit2Intent(),
  LogicalKeySet(LogicalKeyboardKey.control, LogicalKeyboardKey.digit3):
      const Digit3Intent(),
  LogicalKeySet(LogicalKeyboardKey.control, LogicalKeyboardKey.digit4):
      const Digit4Intent(),
};

class EscapeIntent extends Intent {
  const EscapeIntent();
}

class Digit1Intent extends Intent {
  const Digit1Intent();
}

class Digit2Intent extends Intent {
  const Digit2Intent();
}

class Digit3Intent extends Intent {
  const Digit3Intent();
}

class Digit4Intent extends Intent {
  const Digit4Intent();
}
