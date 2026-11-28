import 'package:budget/colors.dart';
import 'package:budget/modified/reorderable_list.dart';
import 'package:budget/widgets/editRowEntry.dart';
import 'package:flutter/material.dart' hide SliverReorderableList, ReorderCallback;
import 'package:flutter/services.dart';

class ReorderableEnabledDisabledItem {
  final String id;
  final String name;
  final IconData icon;
  final bool isEnabled;
  final Function(bool value)? onSwitched;
  final VoidCallback? onTap;

  ReorderableEnabledDisabledItem({
    required this.id,
    required this.name,
    required this.icon,
    required this.isEnabled,
    this.onSwitched,
    this.onTap,
  });
}

class ReorderableEnabledDisabledSliverList extends StatefulWidget {
  final List<String> itemKeys;
  final Map<String, ReorderableEnabledDisabledItem> itemsMap;
  final Function(int oldIndex, int newIndex) onReorder;
  final Function(bool dragging)? onDragChange;

  const ReorderableEnabledDisabledSliverList({
    required this.itemKeys,
    required this.itemsMap,
    required this.onReorder,
    this.onDragChange,
    super.key,
  });

  @override
  State<ReorderableEnabledDisabledSliverList> createState() =>
      _ReorderableEnabledDisabledSliverListState();
}

class _ReorderableEnabledDisabledSliverListState
    extends State<ReorderableEnabledDisabledSliverList> {
  int currentReorder = -1;

  @override
  Widget build(BuildContext context) {
    return SliverReorderableList(
      itemCount: widget.itemKeys.length,
      onReorderStart: (index) {
        HapticFeedback.heavyImpact();
        setState(() {
          currentReorder = index;
        });
        widget.onDragChange?.call(true);
      },
      onReorderEnd: (_) {
        setState(() {
          currentReorder = -1;
        });
        widget.onDragChange?.call(false);
      },
      onReorder: (int oldIndex, int newIndex) async {
        widget.onReorder(oldIndex, newIndex);
        return true;
      },
      itemBuilder: (context, index) {
        if (index >= widget.itemKeys.length) {
          return SizedBox.shrink(key: ValueKey(index));
        }
        final key = widget.itemKeys[index];
        final item = widget.itemsMap[key];
        if (item == null) {
          return SizedBox.shrink(key: ValueKey(key));
        }

        return EditRowEntry(
          key: ValueKey(key),
          openPage: const SizedBox.shrink(),
          canReorder: widget.itemKeys.length > 1,
          currentReorder: currentReorder != -1 && currentReorder != index,
          index: index,
          onTap: item.onTap,
          padding: const EdgeInsetsDirectional.symmetric(
            vertical: 4,
            horizontal: 10,
          ),
          content: Row(
            children: [
              Icon(item.icon, size: 24),
              const SizedBox(width: 12),
              Expanded(
                child: Text(
                  item.name,
                  style: TextStyle(
                    fontSize: 16,
                    color: getColor(context, "textLight"),
                  ),
                ),
              ),
              if (item.onSwitched != null)
                Switch(
                  activeColor: Theme.of(context).colorScheme.primary,
                  value: item.isEnabled,
                  onChanged: item.onSwitched,
                ),
            ],
          ),
        );
      },
    );
  }
}
