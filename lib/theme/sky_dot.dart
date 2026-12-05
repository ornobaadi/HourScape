import 'dart:math' as math;

import 'package:flutter/material.dart';

import '../core/solar/moon.dart';
import 'app_theme.dart';

/// HourScape's mark: one dot that is the place's sky. By day it is the sun
/// (lamplight), by night the moon in its real phase. It sits on every time
/// control (the day bar, the time ruler's cursor) and tops the colon of the
/// big clock, so wherever you set a time, the dot tells you what the sky is
/// doing there.
abstract final class SkyDot {
  static const moonColor = Color(0xFFF4F1E4);

  /// The dark of the moon's unlit part: reads on light and dark skies.
  static const moonShade = Color(0xFF1C2340);

  /// The dot's colour as a flat tint (for text, like the clock's colon).
  static Color tint({required bool day}) => day ? AppColors.accent : moonColor;

  /// Paints the dot at [c] with radius [r]. [ring] draws a thin outline that
  /// keeps it visible over a sky of the same colour.
  static void paint(Canvas canvas, Offset c, double r, {required bool day, required MoonPhase moon, Color? ring}) {
    if (ring != null) canvas.drawCircle(c, r + 2.5, Paint()..color = ring);
    if (day) {
      canvas.drawCircle(c, r, Paint()..color = AppColors.accent);
      return;
    }
    final disc = Rect.fromCircle(center: c, radius: r);
    canvas.drawCircle(c, r, Paint()..color = moonShade);
    // Lit part: the disc minus a shifted disc, as in the scene's moon.
    final ill = moon.illumination.clamp(0.04, 1.0);
    final shift = 2 * r * ill * (moon.isWaxing ? -1 : 1);
    final lit = Path.combine(
      PathOperation.difference,
      Path()..addOval(disc),
      Path()..addOval(Rect.fromCircle(center: c.translate(shift, 0), radius: r * 1.02)),
    );
    // Near full the shifted disc misses entirely: the whole moon is lit.
    canvas.drawPath(ill > 0.97 ? (Path()..addOval(disc)) : lit, Paint()..color = moonColor);
  }
}

/// [SkyDot] as a widget.
class SkyDotView extends StatelessWidget {
  const SkyDotView({super.key, required this.size, required this.day, required this.moon, this.ring});

  final double size;
  final bool day;
  final MoonPhase moon;
  final Color? ring;

  @override
  Widget build(BuildContext context) => SizedBox.square(
    dimension: size,
    child: CustomPaint(painter: _SkyDotPainter(day, moon, ring)),
  );
}

class _SkyDotPainter extends CustomPainter {
  _SkyDotPainter(this.day, this.moon, this.ring);

  final bool day;
  final MoonPhase moon;
  final Color? ring;

  @override
  void paint(Canvas canvas, Size size) {
    final r = math.min(size.width, size.height) / 2 - (ring == null ? 0 : 2.5);
    SkyDot.paint(canvas, size.center(Offset.zero), r, day: day, moon: moon, ring: ring);
  }

  @override
  bool shouldRepaint(_SkyDotPainter old) => old.day != day || old.moon.age != moon.age || old.ring != ring;
}
