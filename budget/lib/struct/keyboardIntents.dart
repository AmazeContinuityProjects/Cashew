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

VoidCallback? globalDeleteAction;
ValueChanged<String>? globalNumpadAction;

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
  BackIntent: GlobalKeyboardAction<BackIntent>(
    (BackIntent intent) {
      if (navigatorKey.currentState!.canPop()) {
        navigatorKey.currentState!.pop();
      }
      return null;
    },
  ),
  DeleteIntent: GlobalKeyboardAction<DeleteIntent>(
    (DeleteIntent intent) {
      if (globalDeleteAction != null) {
        globalDeleteAction!();
      }
      return null;
    },
  ),
  NumpadDigitIntent: GlobalKeyboardAction<NumpadDigitIntent>(
    (NumpadDigitIntent intent) {
      if (globalNumpadAction != null) {
        globalNumpadAction!(intent.digit);
      }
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

final Map<LogicalKeyboardKey, String> numpadKeyMap = {
  LogicalKeyboardKey.numpad0: "0",
  LogicalKeyboardKey.numpad1: "1",
  LogicalKeyboardKey.numpad2: "2",
  LogicalKeyboardKey.numpad3: "3",
  LogicalKeyboardKey.numpad4: "4",
  LogicalKeyboardKey.numpad5: "5",
  LogicalKeyboardKey.numpad6: "6",
  LogicalKeyboardKey.numpad7: "7",
  LogicalKeyboardKey.numpad8: "8",
  LogicalKeyboardKey.numpad9: "9",
  LogicalKeyboardKey.numpadDecimal: ".",
};

Map<ShortcutActivator, Intent> shortcuts = {
  LogicalKeySet(LogicalKeyboardKey.escape): const EscapeIntent(),
  LogicalKeySet(LogicalKeyboardKey.alt, LogicalKeyboardKey.arrowLeft):
      const BackIntent(),
  LogicalKeySet(LogicalKeyboardKey.control, LogicalKeyboardKey.keyW):
      const BackIntent(),
  LogicalKeySet(LogicalKeyboardKey.delete): const DeleteIntent(),
  LogicalKeySet(LogicalKeyboardKey.control, LogicalKeyboardKey.digit1):
      const Digit1Intent(),
  LogicalKeySet(LogicalKeyboardKey.control, LogicalKeyboardKey.digit2):
      const Digit2Intent(),
  LogicalKeySet(LogicalKeyboardKey.control, LogicalKeyboardKey.digit3):
      const Digit3Intent(),
  LogicalKeySet(LogicalKeyboardKey.control, LogicalKeyboardKey.digit4):
      const Digit4Intent(),
  for (final entry in numpadKeyMap.entries)
    LogicalKeySet(entry.key): NumpadDigitIntent(entry.value),
};

class EscapeIntent extends Intent {
  const EscapeIntent();
}

class BackIntent extends Intent {
  const BackIntent();
}

class DeleteIntent extends Intent {
  const DeleteIntent();
}

class NumpadDigitIntent extends Intent {
  final String digit;
  const NumpadDigitIntent(this.digit);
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

Map<ShortcutActivator, VoidCallback> getPageKeyboardShortcuts({
  required BuildContext context,
  VoidCallback? onBack,
  VoidCallback? onDelete,
  ValueChanged<String>? onNumpadInput,
}) {
  return {
    const SingleActivator(LogicalKeyboardKey.escape): () {
      if (isFocusedOnEditableText()) return;
      if (onBack != null) {
        onBack();
      } else if (Navigator.of(context).canPop()) {
        Navigator.of(context).pop();
      }
    },
    const SingleActivator(LogicalKeyboardKey.arrowLeft, alt: true): () {
      if (isFocusedOnEditableText()) return;
      if (onBack != null) {
        onBack();
      } else if (Navigator.of(context).canPop()) {
        Navigator.of(context).pop();
      }
    },
    const SingleActivator(LogicalKeyboardKey.keyW, control: true): () {
      if (isFocusedOnEditableText()) return;
      if (onBack != null) {
        onBack();
      } else if (Navigator.of(context).canPop()) {
        Navigator.of(context).pop();
      }
    },
    const SingleActivator(LogicalKeyboardKey.delete): () {
      if (isFocusedOnEditableText()) return;
      if (onDelete != null) onDelete();
    },
    for (final entry in numpadKeyMap.entries)
      SingleActivator(entry.key): () {
        final digit = entry.value;
        if (isFocusedOnEditableText()) return;
        if (onNumpadInput != null) {
          onNumpadInput(digit);
        } else if (globalNumpadAction != null) {
          globalNumpadAction!(digit);
        }
      },
  };
}
