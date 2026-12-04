import 'dart:math' as math;
import 'dart:ui' as ui;

import '../core/calendar/festivals.dart';
import 'scene_frame.dart';

/// Holiday decorations (P3-03), drawn in code over the pre-rendered art:
/// a festive string across the top of the app's scene, and fireworks in the
/// night sky. Called from SceneRenderer only.
class FestivalPainter {
  FestivalPainter._();

  static ui.Color _hex(int argb, [double a = 1]) => ui.Color(argb).withValues(alpha: a.clamp(0.0, 1.0));

  static List<int> _palette(Festival f) => switch (f) {
    Festival.pohelaBoishakh => const [0xFFD7262E, 0xFFF5F1E6, 0xFFF2B705, 0xFF1F8A4C],
    Festival.eidAlFitr || Festival.eidAlAdha => const [0xFFF4C95D, 0xFFFFE6A3, 0xFF7FD8BE],
    Festival.diwali => const [0xFFFFB648, 0xFFFF8A2A, 0xFFFFD86B],
    Festival.lunarNewYear => const [0xFFE0312B, 0xFFF4C95D],
    Festival.christmas => const [0xFFE0453A, 0xFF3FAE5A, 0xFFF4C95D, 0xFF5AA7F0],
    Festival.newYear => const [0xFFF4C95D, 0xFFFFFFFF, 0xFF7FD8BE, 0xFFE58BD8],
  };

  /// A string of lights, flags or lanterns in two swags across the top
  /// (portrait only: widgets keep their text corner clear).
  static void garland(ui.Canvas canvas, ui.Size s, SceneFrame f) {
    final fest = f.festival;
    if (fest == null || fest == Festival.newYear) return;
    final colors = _palette(fest);
    final night = f.look.night;
    final top = s.height * 0.012, sag = s.height * 0.045;
    final unit = s.width / 400; // 1 at a typical phone width

    ui.Offset at(double u) {
      // Two swags: u in 0..1 across the width.
      final local = (u * 2) % 1.0;
      return ui.Offset(u * s.width, top + sag * 4 * local * (1 - local));
    }

    // The cord.
    final cord = ui.Path()..moveTo(0, top);
    for (var i = 1; i <= 80; i++) {
      final p = at(i / 80);
      cord.lineTo(p.dx, p.dy);
    }
    canvas.drawPath(
      cord,
      ui.Paint()
        ..style = ui.PaintingStyle.stroke
        ..strokeWidth = 1.2 * unit
        ..color = _hex(0xFF2B2B2B, 0.55 + 0.2 * (1 - night)),
    );

    const n = 26;
    for (var i = 1; i < n; i++) {
      final u = i / n;
      final p = at(u);
      final c = colors[i % colors.length];
      switch (fest) {
        case Festival.pohelaBoishakh:
          // Bunting: a triangle flag under the cord.
          final w = 9 * unit, h = 13 * unit;
          final flag = ui.Path()
            ..moveTo(p.dx - w / 2, p.dy)
            ..lineTo(p.dx + w / 2, p.dy)
            ..lineTo(p.dx, p.dy + h)
            ..close();
          canvas.drawPath(flag, ui.Paint()..color = _hex(c, 0.95 - 0.35 * night));
        case Festival.lunarNewYear || Festival.eidAlFitr || Festival.eidAlAdha when i % 3 == 0:
          _lantern(canvas, p, unit, fest, colors, night);
        default:
          _bulb(canvas, p.translate(0, 3 * unit), 2.6 * unit, c, night);
      }
    }
  }

  static void _bulb(ui.Canvas canvas, ui.Offset c, double r, int color, double night) {
    if (night > 0.2) {
      canvas.drawCircle(
        c,
        r * 4,
        ui.Paint()..shader = ui.Gradient.radial(c, r * 4, [_hex(color, 0.45 * night), _hex(color, 0)]),
      );
    }
    canvas.drawCircle(c, r, ui.Paint()..color = _hex(color, 0.55 + 0.45 * night));
  }

  static void _lantern(ui.Canvas canvas, ui.Offset p, double unit, Festival fest, List<int> colors, double night) {
    final string = 10 * unit;
    final c = p.translate(0, string + 7 * unit);
    canvas.drawLine(p, c.translate(0, -7 * unit), ui.Paint()
      ..color = _hex(0xFF2B2B2B, 0.6)
      ..strokeWidth = 0.8 * unit);
    final body = colors[0];
    final glow = fest == Festival.lunarNewYear ? 0xFFFF6A3D : 0xFFFFD98A;
    if (night > 0.2) {
      canvas.drawCircle(
        c,
        22 * unit,
        ui.Paint()..shader = ui.Gradient.radial(c, 22 * unit, [_hex(glow, 0.4 * night), _hex(glow, 0)]),
      );
    }
    final rect = fest == Festival.lunarNewYear
        ? ui.Rect.fromCenter(center: c, width: 13 * unit, height: 11 * unit)
        : ui.Rect.fromCenter(center: c, width: 8 * unit, height: 13 * unit);
    final r = fest == Festival.lunarNewYear ? 6 * unit : 2 * unit;
    canvas.drawRRect(ui.RRect.fromRectAndRadius(rect, ui.Radius.circular(r)), ui.Paint()..color = _hex(body, 0.95));
    // Lit centre at night, caps and tassel.
    canvas.drawRRect(
      ui.RRect.fromRectAndRadius(rect.deflate(2.2 * unit), ui.Radius.circular(r * 0.6)),
      ui.Paint()..color = _hex(glow, 0.15 + 0.6 * night),
    );
    final cap = ui.Paint()..color = _hex(0xFFB8862F);
    canvas.drawRect(ui.Rect.fromLTWH(rect.left + rect.width * 0.25, rect.top - 1.5 * unit, rect.width * 0.5, 1.8 * unit), cap);
    canvas.drawRect(ui.Rect.fromLTWH(rect.left + rect.width * 0.25, rect.bottom - 0.3 * unit, rect.width * 0.5, 1.8 * unit), cap);
    if (fest == Festival.lunarNewYear) {
      canvas.drawLine(rect.bottomCenter, rect.bottomCenter.translate(0, 6 * unit), ui.Paint()
        ..color = _hex(colors[0], 0.9)
        ..strokeWidth = 1.2 * unit);
    }
  }

  /// Bursts in the upper sky after dark. [t] is animation time in seconds;
  /// static renders (t <= 0) show two bursts mid-bloom.
  static void fireworks(ui.Canvas canvas, ui.Size s, SceneFrame f, double t, {bool wide = false}) {
    if (!f.fireworks) return;
    final fest = f.festival!;
    final colors = _palette(fest);
    final vis = ((f.look.night - 0.6) / 0.3).clamp(0.0, 1.0) * (1 - f.fx.cloud * 0.6);
    if (vis <= 0.02) return;
    final unit = math.min(s.width, s.height) / 400;
    const period = 3.4;
    const bursts = 3;
    for (var i = 0; i < bursts; i++) {
      final double p;
      final int cycle;
      if (t <= 0) {
        if (i == 2) continue;
        p = i == 0 ? 0.32 : 0.55;
        cycle = i;
      } else {
        final tt = t + i * period / bursts;
        p = (tt % period) / period;
        cycle = (tt / period).floor();
      }
      // Bloom in the first 75% of the cycle, then dark.
      if (p > 0.75) continue;
      final q = p / 0.75;
      final rnd = math.Random(cycle * 31 + i * 7 + 3);
      final cx = wide ? s.width * (0.5 + 0.4 * rnd.nextDouble()) : s.width * (0.15 + 0.7 * rnd.nextDouble());
      final cy = s.height * (wide ? 0.12 + 0.25 * rnd.nextDouble() : 0.16 + 0.2 * rnd.nextDouble());
      final radius = (wide ? 34 : 46) * unit * (0.8 + 0.4 * rnd.nextDouble());
      final color = colors[rnd.nextInt(colors.length)];
      final ease = 1 - math.pow(1 - q, 3).toDouble();
      final fade = math.pow(1 - q, 1.4).toDouble() * vis;
      final c = ui.Offset(cx, cy);
      // Soft flash at the start.
      if (q < 0.25) {
        canvas.drawCircle(
          c,
          radius * 1.4,
          ui.Paint()..shader = ui.Gradient.radial(c, radius * 1.4, [_hex(color, 0.25 * vis), _hex(color, 0)]),
        );
      }
      final dot = ui.Paint()..color = _hex(color, fade);
      const rays = 22;
      for (var k = 0; k < rays; k++) {
        final a = k / rays * math.pi * 2 + rnd.nextDouble() * 0.12;
        final rr = radius * ease;
        final droop = radius * 0.25 * q * q;
        final tip = c.translate(math.cos(a) * rr, math.sin(a) * rr + droop);
        final tail = c.translate(math.cos(a) * rr * 0.82, math.sin(a) * rr * 0.82 + droop * 0.8);
        canvas.drawLine(tail, tip, ui.Paint()
          ..color = _hex(color, fade * 0.7)
          ..strokeWidth = 1.4 * unit
          ..strokeCap = ui.StrokeCap.round);
        canvas.drawCircle(tip, 1.5 * unit, dot);
      }
    }
  }
}
