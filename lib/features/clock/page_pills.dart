import 'dart:math' as math;

import 'package:flutter/material.dart';

/// Where you are among your places: small dots, the current one a pill.
/// Driven by the pager's fractional [page], so the pill stretches across as
/// you swipe. With more than [window] places only a moving window of dots
/// shows, its edge dots shrinking, so the row never grows past a glance.
class PagePills extends StatelessWidget {
  const PagePills({super.key, required this.page, required this.count, required this.color, this.window = 7});

  final double page;
  final int count;
  final Color color;
  final int window;

  static const _dot = 6.0, _gap = 6.0, _pill = 18.0;

  @override
  Widget build(BuildContext context) {
    if (count < 2) return const SizedBox.shrink();
    final shown = math.min(count, window);
    final index = page.round().clamp(0, count - 1);
    return Semantics(
      label: 'Place ${index + 1} of $count',
      child: ExcludeSemantics(
        child: CustomPaint(
          size: Size(shown * _dot + (shown - 1) * _gap + (_pill - _dot), _dot),
          painter: _PillsPainter(page: page.clamp(0, count - 1.0), count: count, window: shown, color: color),
        ),
      ),
    );
  }
}

class _PillsPainter extends CustomPainter {
  _PillsPainter({required this.page, required this.count, required this.window, required this.color});

  final double page;
  final int count;
  final int window;
  final Color color;

  @override
  void paint(Canvas canvas, Size size) {
    const dot = PagePills._dot, gap = PagePills._gap, extra = PagePills._pill - PagePills._dot;
    // First index in the window, fractional so the window glides with you.
    final first = (page - (window - 1) / 2).clamp(0.0, (count - window).toDouble());
    final start = first.floor();
    final moreLeft = first > 0.01, moreRight = first < count - window - 0.01;
    final cy = size.height / 2;
    final paint = Paint();
    var x = -(first - start) * (dot + gap);
    for (var i = start; i < count && i <= start + window; i++) {
      final slot = i - first; // 0 .. window-1 inside the window
      // How current this dot is: 1 on its page, 0 a page away. Neighbouring
      // dots share the pill's extra width while you swipe.
      final on = (1 - (page - i).abs()).clamp(0.0, 1.0);
      var scale = 1.0;
      if (moreLeft && slot < 1) scale = 0.5 + 0.5 * slot.clamp(0.0, 1.0);
      if (moreRight && slot > window - 2) scale = 0.5 + 0.5 * (window - 1 - slot).clamp(0.0, 1.0);
      if (slot < 0) scale *= (1 + slot).clamp(0.0, 1.0);
      if (slot > window - 1) scale *= (window - slot).clamp(0.0, 1.0);
      final w = dot * scale + extra * Curves.easeInOut.transform(on);
      final h = dot * scale;
      if (scale > 0.01) {
        paint.color = Color.lerp(color.withValues(alpha: 0.38), color, on)!;
        canvas.drawRRect(
          RRect.fromRectAndRadius(Rect.fromLTWH(x, cy - h / 2, w, h), Radius.circular(h / 2)),
          paint,
        );
      }
      x += w + gap * scale.clamp(0.4, 1.0);
    }
  }

  @override
  bool shouldRepaint(_PillsPainter old) =>
      old.page != page || old.count != count || old.window != window || old.color != color;
}
