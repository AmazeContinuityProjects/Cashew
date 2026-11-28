import 'package:budget/colors.dart';
import 'package:flutter/material.dart';

class TableEntry extends StatelessWidget {
  final List<String> headers;
  final List<String> firstEntry;
  final EdgeInsetsDirectional padding;
  final int? selectedColumnIndex;
  final Function(int columnIndex)? onSelectColumn;

  const TableEntry({
    Key? key,
    required this.headers,
    required this.firstEntry,
    required this.padding,
    this.selectedColumnIndex,
    this.onSelectColumn,
  }) : super(key: key);

  @override
  Widget build(BuildContext context) {
    return SingleChildScrollView(
      scrollDirection: Axis.horizontal,
      padding: padding,
      child: ClipRRect(
        borderRadius: BorderRadiusDirectional.circular(10),
        child: Table(
          defaultColumnWidth: IntrinsicColumnWidth(),
          defaultVerticalAlignment: TableCellVerticalAlignment.middle,
          children: <TableRow>[
            TableRow(
              decoration: BoxDecoration(
                color: dynamicPastel(
                    context, Theme.of(context).colorScheme.primary,
                    amount: 0.3, inverse: false),
              ),
              children: <Widget>[
                for (int i = 0; i < headers.length; i++)
                  GestureDetector(
                    onTap:
                        onSelectColumn != null ? () => onSelectColumn!(i) : null,
                    behavior: HitTestBehavior.opaque,
                    child: Container(
                      decoration: BoxDecoration(
                        color: selectedColumnIndex == i
                            ? Theme.of(context)
                                .colorScheme
                                .primary
                                .withOpacity(0.35)
                            : Colors.transparent,
                        border: selectedColumnIndex == i
                            ? Border(
                                bottom: BorderSide(
                                  color: Theme.of(context).colorScheme.primary,
                                  width: 3,
                                ),
                              )
                            : null,
                      ),
                      padding: const EdgeInsetsDirectional.only(
                          start: 11.0, end: 11, top: 6, bottom: 3),
                      child: Text(
                        headers[i],
                        style: TextStyle(
                          fontWeight: FontWeight.bold,
                          fontSize: 16,
                          color: dynamicPastel(
                              context, Theme.of(context).colorScheme.onPrimary,
                              amount: 0.3, inverse: false),
                        ),
                      ),
                    ),
                  )
              ],
            ),
            TableRow(
              decoration: BoxDecoration(
                color: Theme.of(context).colorScheme.secondaryContainer,
              ),
              children: <Widget>[
                for (int i = 0; i < firstEntry.length; i++)
                  Container(
                    decoration: BoxDecoration(
                      color: selectedColumnIndex == i
                          ? Theme.of(context)
                              .colorScheme
                              .primary
                              .withOpacity(0.15)
                          : Colors.transparent,
                    ),
                    padding: const EdgeInsetsDirectional.only(
                        start: 11.0, end: 11, top: 6, bottom: 3),
                    child: Text(
                      firstEntry[i],
                      style: TextStyle(
                        fontSize: 15,
                        color:
                            Theme.of(context).colorScheme.onSecondaryContainer,
                      ),
                    ),
                  )
              ],
            ),
          ],
        ),
      ),
    );
  }
}
