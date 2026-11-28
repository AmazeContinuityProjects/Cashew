import 'package:budget/colors.dart';
import 'package:budget/widgets/textWidgets.dart';
import 'package:flutter/material.dart';

enum ProgressBarStyle {
  standard,
  pill,
  modern,
  gradient,
}

class ProgressBar extends StatelessWidget {
  final double currentPercent;
  final Color color;
  final double height;
  final ProgressBarStyle style;
  final bool? isPill;
  final Color? backgroundColor;
  final BorderRadiusGeometry? borderRadius;
  final bool showPercent;
  final Gradient? gradient;
  final Duration animationDuration;
  final Curve animationCurve;

  const ProgressBar({
    required this.currentPercent,
    required this.color,
    this.height = 10,
    this.style = ProgressBarStyle.standard,
    this.isPill,
    this.backgroundColor,
    this.borderRadius,
    this.showPercent = false,
    this.gradient,
    this.animationDuration = const Duration(milliseconds: 250),
    this.animationCurve = Curves.easeOutCubic,
    Key? key,
  }) : super(key: key);

  @override
  Widget build(BuildContext context) {
    bool pill = isPill == true || style == ProgressBarStyle.pill;
    BorderRadiusGeometry effectiveRadius = borderRadius ??
        BorderRadiusDirectional.circular(pill ? 100 : 8);

    return LayoutBuilder(
      builder: (_, boxConstraints) {
        double x = boxConstraints.maxWidth;
        double clampedPercent = (currentPercent / 100).clamp(0.0, 1.0);
        double progressWidth = clampedPercent * x;

        return Stack(
          alignment: AlignmentDirectional.centerStart,
          children: [
            Container(
              width: x,
              height: height,
              decoration: BoxDecoration(
                color: backgroundColor ??
                    (pill
                        ? getColor(context, "lightDarkAccentHeavy")
                            .withOpacity(0.4)
                        : getColor(context, "lightDarkAccentHeavy")),
                shape: BoxShape.rectangle,
                borderRadius: effectiveRadius,
                border: pill
                    ? Border.all(
                        color: color.withOpacity(0.12),
                        width: 1,
                      )
                    : null,
              ),
            ),
            AnimatedContainer(
              duration: animationDuration,
              curve: animationCurve,
              width: progressWidth,
              height: height,
              decoration: BoxDecoration(
                color: gradient == null ? color : null,
                gradient: gradient,
                shape: BoxShape.rectangle,
                borderRadius: effectiveRadius,
              ),
            ),
            if (showPercent && height >= 14)
              Positioned.fill(
                child: Center(
                  child: TextFont(
                    text: "${(currentPercent).toInt()}%",
                    fontSize: (height * 0.65).clamp(9.0, 14.0),
                    fontWeight: FontWeight.bold,
                    textColor: clampedPercent > 0.5
                        ? Colors.white
                        : getColor(context, "black"),
                  ),
                ),
              ),
          ],
        );
      },
    );
  }
}
