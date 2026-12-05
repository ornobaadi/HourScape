/// Draws a SceneFrame onto a dart:ui Canvas. No widgets here, so the same
/// code paints the live in-app scene (via CustomPainter) and the off-screen
/// image used by home-screen widgets (via PictureRecorder).
library;

import 'dart:math' as math;
import 'dart:typed_data';
import 'dart:ui' as ui;

import 'festival_painter.dart';
import 'scene_frame.dart';
import 'scene_look.dart';

/// Decoded landmark layers for one scene.
class SceneImages {
  final Map<LightKey, ui.Image> layers;
  final double heightFraction;

  /// The landmark's opaque area in each layer, 0..1 [left, top, right, bottom].
  final List<double> bounds;

  /// The monument's name when these layers are a bespoke landmark (not a
  /// generic town, and not the stand-in shown while a landmark downloads).
  final String? landmark;
  const SceneImages(this.layers, {this.heightFraction = 0.72, this.bounds = const [0, 0, 1, 1], this.landmark});
}

/// Where the landmark goes. [portrait]: the app (fitted to width, bottom
/// aligned). [widget]: 4×2 home-screen widget (fitted to height, right
/// aligned, text on the left). [square]: 2×2 widget (landmark centred low,
/// text at the top).
/// portrait: the app. widget: 4×2 widget. square: 2×2 widget. band: one row
/// of the 4×4 widget (about 4:1).
enum SceneLayout { portrait, widget, square, band }

ui.Color _c(Rgb c, [double a = 1]) => ui.Color(c.toArgb(a.clamp(0.0, 1.0)));

final _white = Rgb.hex('#FFFFFF');
final _moonCol = Rgb.hex('#F4F1E4');
final _lit = Rgb.hex('#FFC878');

class SceneRenderer {
  SceneRenderer._();

  /// [t] is animation time in seconds (0 for static renders).
  /// [seedKey] makes procedural content stable per city (e.g. the city id).
  /// [reserveBottom] (portrait only) keeps the bottom of the canvas free for
  /// UI, e.g. the clock placard: the landmark and the fallback skyline sit
  /// above it while the sky still fills the whole canvas. [reserveTop]
  /// (portrait only) is where the clock text ends: on short screens the
  /// landmark shrinks rather than grow into it.
  static void paint(
    ui.Canvas canvas,
    ui.Size size,
    SceneFrame f, {
    SceneImages? images,
    String seedKey = '',
    double t = 0,
    SceneLayout layout = SceneLayout.portrait,
    double reserveBottom = 0,
    double reserveTop = 0,
    bool exact = false,
    bool weather = true,
  }) {
    // Clouds and particles start off-canvas; never let them spill out (e.g.
    // over the places pane next to the scene on tablets).
    canvas.save();
    canvas.clipRect(ui.Offset.zero & size);
    paintBack(canvas, size, f, layout: layout);
    paintClouds(canvas, size, f, t, layout: layout);
    paintFront(
      canvas,
      size,
      f,
      images: images,
      seedKey: seedKey,
      layout: layout,
      reserveBottom: reserveBottom,
      reserveTop: reserveTop,
      exact: exact,
    );
    if (weather) paintWeather(canvas, size, f, t);
    canvas.restore();
  }

  // The four layers below, in order, make up [paint]. The live view paints
  // them as separate layers so that animated frames only redraw the moving
  // ones (clouds, weather); sky and landmark repaint once a minute.

  /// Static: sky, golden-hour shafts, stars, moon. [stars] is false when
  /// [paintAmbient] draws the stars twinkling, and the moon over them.
  static void paintBack(
    ui.Canvas canvas,
    ui.Size size,
    SceneFrame f, {
    SceneLayout layout = SceneLayout.portrait,
    bool stars = true,
  }) {
    _sky(canvas, size, f);
    _shafts(canvas, size, f);
    if (stars) {
      _stars(canvas, size, f, 0);
      _moon(canvas, size, f, layout);
    }
  }

  /// Animated, behind the clouds: twinkling stars, shooting stars, birds and
  /// a plane's lights (see [SceneAmbient]). Live view only; [seed] varies
  /// the timing per place.
  static void paintAmbient(ui.Canvas canvas, ui.Size size, SceneFrame f, double t, {int seed = 0}) {
    if (f.hasTwinkle) {
      _stars(canvas, size, f, t);
      _moon(canvas, size, f, SceneLayout.portrait); // over the stars, as in paintBack
    }
    if (f.hasShootingStars) _shootingStar(canvas, size, shootingStarAt(t, seed));
    if (f.hasAircraft) _aircraft(canvas, size, t, aircraftAt(t, seed));
    if (f.hasBirds) _birds(canvas, size, f, t, birdsAt(t, seed));
  }

  static bool hasAmbient(SceneFrame f) => f.hasAmbient;

  /// Animated (drifts with [t]): clouds and holiday fireworks, behind the
  /// landmark.
  static void paintClouds(
    ui.Canvas canvas,
    ui.Size size,
    SceneFrame f,
    double t, {
    SceneLayout layout = SceneLayout.portrait,
  }) {
    FestivalPainter.fireworks(canvas, size, f, t, wide: layout != SceneLayout.portrait);
    _clouds(canvas, size, f, t);
  }

  /// Static: landmark (or the procedural skyline) and fog.
  static void paintFront(
    ui.Canvas canvas,
    ui.Size size,
    SceneFrame f, {
    SceneImages? images,
    String seedKey = '',
    SceneLayout layout = SceneLayout.portrait,
    double reserveBottom = 0,
    double reserveTop = 0,
    bool exact = false,
  }) {
    if (images != null && images.layers.isNotEmpty) {
      _landmark(canvas, size, f, images, layout, reserveBottom, reserveTop, exact);
    } else {
      _skyline(canvas, size, f, seedKey, layout, reserveBottom);
    }
    _fog(canvas, size, f);
    if (layout == SceneLayout.portrait) FestivalPainter.garland(canvas, size, f);
  }

  /// Animated: rain, snow and lightning, in front of everything.
  static void paintWeather(ui.Canvas canvas, ui.Size size, SceneFrame f, double t) {
    _precipitation(canvas, size, f, t);
    final flash = f.flashAt(t);
    if (flash > 0) {
      // Soft brightening, not a white-out (design.md §8).
      canvas.drawRect(ui.Offset.zero & size, ui.Paint()..color = _c(_white, 0.18 * flash));
    }
  }

  /// Whether [f] has anything for [paintClouds] / [paintWeather] to draw.
  static bool hasClouds(SceneFrame f) => (f.fx.cloud * 7).round() > 0;
  static bool hasWeather(SceneFrame f) => f.fx.rain > 0.01 || f.fx.snow > 0.01 || f.fx.thunder;

  // ---------------------------------------------------------------- sky
  static void _sky(ui.Canvas canvas, ui.Size s, SceneFrame f) {
    final paint = ui.Paint()
      ..shader = ui.Gradient.linear(
        ui.Offset.zero,
        ui.Offset(0, s.height),
        [_c(f.look.skyTop), _c(f.look.skyBottom), _c(f.look.skyBottom)],
        const [0.0, 0.72, 1.0],
      );
    canvas.drawRect(ui.Offset.zero & s, paint);
  }

  static void _stars(ui.Canvas canvas, ui.Size s, SceneFrame f, double t) {
    final vis = ((f.look.night - 0.5) * 2).clamp(0.0, 1.0) * (1 - f.fx.cloud * 0.9);
    if (vis <= 0.01) return;
    final rnd = math.Random(42);
    final paint = ui.Paint();
    for (var i = 0; i < 140; i++) {
      final x = rnd.nextDouble() * s.width;
      final y = rnd.nextDouble() * s.height * 0.6;
      final r = 0.5 + rnd.nextDouble() * 1.1;
      final tw = 0.6 + 0.4 * math.sin(t * (0.8 + rnd.nextDouble() * 2) + i);
      paint.color = _c(_white, vis * tw * (1 - y / (s.height * 0.75)));
      canvas.drawCircle(ui.Offset(x, y), r, paint);
    }
  }

  /// Soft diagonal bands of low sun from the sun's side (the one place the
  /// design's "no glow" rule bends: sky only, never UI).
  static void _shafts(ui.Canvas canvas, ui.Size s, SceneFrame f) {
    final k = f.shafts;
    if (k <= 0.01) return;
    final fromLeft = f.sun.isMorning;
    final origin = ui.Offset(fromLeft ? -s.width * 0.1 : s.width * 1.1, s.height * 0.42);
    final paint = ui.Paint()..blendMode = ui.BlendMode.plus;
    const bands = [(-0.32, 0.05), (-0.18, 0.035), (-0.05, 0.06), (0.1, 0.03)];
    for (final (angle, width) in bands) {
      final a = fromLeft ? angle : math.pi - angle;
      final far = s.width * 1.6;
      final dir = ui.Offset(math.cos(a), math.sin(a));
      final side = ui.Offset(-dir.dy, dir.dx) * (far * width);
      final end = origin + dir * far;
      final path = ui.Path()
        ..moveTo(origin.dx, origin.dy)
        ..lineTo(end.dx + side.dx, end.dy + side.dy)
        ..lineTo(end.dx - side.dx, end.dy - side.dy)
        ..close();
      paint.shader = ui.Gradient.linear(origin, end, [_c(_lit, 0.16 * k), _c(_lit, 0)]);
      canvas.drawPath(path, paint);
    }
  }

  static void _shootingStar(ui.Canvas canvas, ui.Size s, SkyPass? pass) {
    if (pass == null) return;
    final dx = pass.leftToRight ? 1.0 : -1.0;
    final travel = s.width * 0.28;
    final head = ui.Offset(s.width * pass.x + dx * travel * pass.p, s.height * pass.y + travel * 0.42 * pass.p);
    final tail = head - ui.Offset(dx * travel * 0.4, travel * 0.17);
    final a = math.sin(math.pi * pass.p);
    canvas.drawLine(
      tail,
      head,
      ui.Paint()
        ..strokeWidth = 1.6
        ..strokeCap = ui.StrokeCap.round
        ..shader = ui.Gradient.linear(tail, head, [_c(_white, 0), _c(_white, 0.9 * a)]),
    );
    canvas.drawCircle(head, 1.6, ui.Paint()..color = _c(_white, a));
  }

  static void _aircraft(ui.Canvas canvas, ui.Size s, double t, SkyPass? pass) {
    if (pass == null) return;
    final x = pass.leftToRight ? -0.05 + 1.1 * pass.p : 1.05 - 1.1 * pass.p;
    final c = ui.Offset(s.width * x, s.height * pass.y);
    canvas.drawCircle(c, 1.1, ui.Paint()..color = _c(_white, 0.7));
    // Red beacon: a short blink every 1.2 s.
    if (t % 1.2 < 0.14) canvas.drawCircle(c.translate(3, 0), 1.5, ui.Paint()..color = const ui.Color(0xFFFF5A4E));
  }

  static void _birds(ui.Canvas canvas, ui.Size s, SceneFrame f, double t, SkyPass? pass) {
    if (pass == null) return;
    final dir = pass.leftToRight ? 1.0 : -1.0;
    final lead = ui.Offset(
      s.width * (pass.leftToRight ? -0.12 + 1.24 * pass.p : 1.12 - 1.24 * pass.p),
      s.height * pass.y + math.sin(pass.p * math.pi * 2) * s.height * 0.01,
    );
    final span = s.width * 0.016;
    final ink = _c(f.look.skyTop.scale(0.35), 0.75);
    final paint = ui.Paint()
      ..color = ink
      ..style = ui.PaintingStyle.stroke
      ..strokeWidth = 1.3
      ..strokeCap = ui.StrokeCap.round;
    // A loose V of seven, each flapping on its own beat.
    for (var i = 0; i < 7; i++) {
      final row = (i + 1) ~/ 2;
      final wing = i.isOdd ? -1.0 : 1.0;
      final c = lead + ui.Offset(-dir * row * span * 2.2, wing * row * span * 1.3);
      final flap = math.sin(t * 7 + i * 1.7) * span * 0.45;
      final path = ui.Path()
        ..moveTo(c.dx - span, c.dy - flap)
        ..quadraticBezierTo(c.dx - span * 0.4, c.dy - span * 0.25, c.dx, c.dy)
        ..quadraticBezierTo(c.dx + span * 0.4, c.dy - span * 0.25, c.dx + span, c.dy - flap);
      canvas.drawPath(path, paint);
    }
  }

  static void _moon(ui.Canvas canvas, ui.Size s, SceneFrame f, SceneLayout layout) {
    final vis = ((f.look.night - 0.3) / 0.7).clamp(0.0, 1.0) * (1 - f.fx.cloud * 0.8);
    if (vis <= 0.02 || f.moon.illumination < 0.03) return;
    final r = math.min(s.width, s.height) * (layout == SceneLayout.portrait ? 0.045 : 0.06);
    final c = layout == SceneLayout.square
        ? ui.Offset(s.width * 0.8, s.height * 0.2)
        : layout == SceneLayout.widget
        ? ui.Offset(s.width * 0.64, s.height * 0.17) // above the art, clear of the clock
        : layout == SceneLayout.band
        ? ui.Offset(s.width * 0.5, s.height * 0.26)
        : ui.Offset(s.width * 0.82, s.height * 0.28); // clear of the time line
    final disc = ui.Rect.fromCircle(center: c, radius: r);
    // glow
    canvas.drawCircle(
      c,
      r * 2.2,
      ui.Paint()..shader = ui.Gradient.radial(c, r * 2.2, [_c(_moonCol, 0.18 * vis), _c(_moonCol, 0)]),
    );
    canvas.drawCircle(c, r, ui.Paint()..color = _c(_moonCol, vis));
    // phase shadow: a sky-coloured disc shifted across the moon
    final shift = 2 * r * f.moon.illumination * (f.moon.isWaxing ? -1 : 1);
    canvas.save();
    canvas.clipPath(ui.Path()..addOval(disc));
    canvas.drawCircle(c.translate(shift, 0), r * 1.02, ui.Paint()..color = _c(f.look.skyTop, vis * 0.92));
    canvas.restore();
  }

  static void _clouds(ui.Canvas canvas, ui.Size s, SceneFrame f, double t) {
    final n = (f.fx.cloud * 7).round();
    if (n == 0) return;
    final rnd = math.Random(7);
    final base = _white.lerp(f.look.skyBottom, 0.35).scale(1 - 0.35 * f.fx.rain).scale(1 - 0.65 * f.look.night);
    final paint = ui.Paint()..color = _c(base, (0.35 + 0.5 * f.fx.cloud).clamp(0.0, 0.9));
    for (var i = 0; i < n; i++) {
      final speed = 0.004 + rnd.nextDouble() * 0.008;
      final x = (((rnd.nextDouble() + t * speed) % 1.4) - 0.2) * s.width;
      final y = (0.05 + rnd.nextDouble() * 0.32) * s.height;
      final w = s.width * (0.22 + rnd.nextDouble() * 0.2);
      final h = w * 0.28;
      canvas.drawOval(ui.Rect.fromCenter(center: ui.Offset(x, y), width: w, height: h), paint);
      canvas.drawOval(
        ui.Rect.fromCenter(center: ui.Offset(x - w * 0.18, y - h * 0.3), width: w * 0.5, height: h * 0.9),
        paint,
      );
      canvas.drawOval(
        ui.Rect.fromCenter(center: ui.Offset(x + w * 0.15, y - h * 0.35), width: w * 0.45, height: h),
        paint,
      );
    }
  }

  // ----------------------------------------------------------- landmark
  static ui.Rect landmarkRect(
    ui.Size s,
    ui.Size img,
    double heightFraction,
    SceneLayout layout, {
    double reserveBottom = 0,
    double reserveTop = 0,
    List<double> bounds = const [0, 0, 1, 1],
    bool exact = false,
  }) {
    if (layout != SceneLayout.portrait) {
      // Widgets: fit the landmark's own outline into a box that survives the
      // launcher's centre-crop. The image is drawn at widgetAspect; launchers
      // show it anywhere from about 1.4:1 to 2.2:1 (4×2) or 0.85:1 to 1.2:1
      // (2×2), so stay inside what every crop keeps.
      final box = widgetArtBox(s, layout, exact: exact);
      final bw = (bounds[2] - bounds[0]) * img.width, bh = (bounds[3] - bounds[1]) * img.height;
      final scale = math.min(box.width / bw, box.height / bh);
      final w = img.width * scale, h = img.height * scale;
      // Right-aligned (4×2 and bands, text on the left) or centred (2×2),
      // bottom-aligned.
      final artLeft = layout != SceneLayout.square ? box.right - bw * scale : box.center.dx - bw * scale / 2;
      final artTop = box.bottom - bh * scale;
      return ui.Rect.fromLTWH(artLeft - bounds[0] * w, artTop - bounds[1] * h, w, h);
    }
    // Every diorama tile comes out the same width on screen, whatever margin
    // its render has: the tile's own outline ([bounds]) spans [tileWidth] of
    // the screen. Renders without measured bounds keep the old fit.
    final measured = bounds[2] - bounds[0] < 0.999 || bounds[1] > 0 || bounds[3] < 1;
    final bw = (bounds[2] - bounds[0]).clamp(0.2, 1.0);
    var scale = measured ? s.width * tileWidth / (bw * img.width) : s.width * 1.1 / img.width;
    if (img.height * scale > s.height * heightFraction) scale = s.height * heightFraction / img.height;
    // The empty strip under the tile may dip into the reserve.
    final dip = reserveBottom > 0 ? (measured ? (1 - bounds[3]).clamp(0.0, 0.2) + 0.015 : 0.1) : 0.0;
    if (reserveTop > 0) {
      // Keep the landmark's top (bounds[1] of the layer) below the clock:
      // bottom - h + bounds[1] * h >= reserveTop, with bottom depending on h.
      final room = s.height - reserveBottom - reserveTop;
      final maxH = room / (1 - dip - bounds[1]).clamp(0.2, 1.0);
      if (img.height * scale > maxH) scale = math.max(0.0, maxH) / img.height;
    }
    final w = img.width * scale, h = img.height * scale;
    final bottom = s.height - reserveBottom + h * dip;
    // Centre the tile itself, not the padded render.
    final left = measured ? s.width / 2 - (bounds[0] + bounds[2]) / 2 * w : (s.width - w) / 2;
    return ui.Rect.fromLTWH(left, bottom - h, w, h);
  }

  /// How much of the screen's width a landmark's tile spans in the app.
  static const tileWidth = 0.94;

  /// Where the landmark's outline may go in a widget image of size [s]:
  /// inside the area every launcher crop keeps, clear of the text.
  /// [exact]: the image was made for the widget's own shape, so only a thin
  /// margin is lost to the crop and the landmark can be much bigger.
  static ui.Rect widgetArtBox(ui.Size s, SceneLayout layout, {bool exact = false}) {
    if (exact) {
      final w = s.width, h = s.height;
      return switch (layout) {
        // Time, place and weather in the top ~40%.
        SceneLayout.square => ui.Rect.fromLTRB(w * 0.06, h * 0.40, w * 0.94, h * 0.96),
        // Text centred in the left 40%.
        SceneLayout.band => ui.Rect.fromLTRB(w * 0.40, h * 0.06, w * 0.97, h * 0.96),
        // Text in the top-left corner; the landmark takes the right side.
        _ => ui.Rect.fromLTRB(w * 0.40, h * 0.08, w * 0.97, h * 0.96),
      };
    }
    if (layout == SceneLayout.square) {
      // Visible width at 0.85:1, visible height at 1.2:1.
      final visW = math.min(s.width, s.height * 0.85), visH = math.min(s.height, s.width / 1.2);
      final x0 = (s.width - visW) / 2, y0 = (s.height - visH) / 2;
      return ui.Rect.fromLTRB(x0 + visW * 0.08, y0 + visH * 0.50, x0 + visW * 0.92, y0 + visH * 0.97);
    }
    if (layout == SceneLayout.band) {
      // A band is shown at about 3:1 to 5:1; the left 45% holds the time.
      final visW = math.min(s.width, s.height * 3), visH = math.min(s.height, s.width / 5);
      final x0 = (s.width - visW) / 2, y0 = (s.height - visH) / 2;
      return ui.Rect.fromLTRB(x0 + visW * 0.45, y0 + visH * 0.10, x0 + visW * 0.97, y0 + visH * 0.98);
    }
    final visW = math.min(s.width, s.height * 1.4), visH = math.min(s.height, s.width / 2.2);
    final x0 = (s.width - visW) / 2, y0 = (s.height - visH) / 2;
    // Left 42% is for the clock and place name.
    final left = x0 + visW * 0.42;
    return ui.Rect.fromLTRB(left, y0 + visH * 0.16, x0 + visW * 0.96, y0 + visH * 0.97);
  }

  static void _landmark(
    ui.Canvas canvas,
    ui.Size s,
    SceneFrame f,
    SceneImages imgs,
    SceneLayout layout,
    double reserveBottom,
    double reserveTop,
    bool exact,
  ) {
    final entries = f.weights.entries.where((e) => e.value > 0.001 && imgs.layers.containsKey(e.key)).toList()
      ..sort((a, b) => b.value.compareTo(a.value));
    if (entries.isEmpty) return;
    final first = imgs.layers[entries.first.key]!;
    final dst = landmarkRect(
      s,
      ui.Size(first.width.toDouble(), first.height.toDouble()),
      imgs.heightFraction,
      layout,
      reserveBottom: reserveBottom,
      reserveTop: reserveTop,
      bounds: imgs.bounds,
      exact: exact,
    );
    final tint = _white.lerp(Rgb.hex('#A3ABB6'), f.fx.overcast * 0.45);
    for (var i = 0; i < entries.length; i++) {
      final img = imgs.layers[entries[i].key]!;
      final src = ui.Rect.fromLTWH(0, 0, img.width.toDouble(), img.height.toDouble());
      final p = ui.Paint()
        ..filterQuality = ui.FilterQuality.medium
        ..color = ui.Color.fromARGB(i == 0 ? 255 : (entries[i].value * 255).round(), 255, 255, 255)
        ..colorFilter = ui.ColorFilter.mode(_c(tint), ui.BlendMode.modulate);
      canvas.drawImageRect(img, src, dst, p);
    }
  }

  // -------------------------------------------- procedural fallback skyline
  static final _walls = [
    '#EFE9DE',
    '#E8D7B8',
    '#EBC0B5',
    '#A9D3CC',
    '#F1DFA0',
    '#C9D3E0',
    '#D9B79A',
  ].map(Rgb.hex).toList();

  static void _skyline(
    ui.Canvas canvas,
    ui.Size s,
    SceneFrame f,
    String seedKey,
    SceneLayout layout,
    double reserveBottom,
  ) {
    final rnd = math.Random(seedKey.codeUnits.fold<int>(17, (a, b) => (a * 31 + b) & 0x7fffffff));
    final night = f.look.night;
    final light = (1 - night * 0.78) * (1 - f.fx.overcast * 0.25);
    final groundY = layout != SceneLayout.portrait
        ? s.height * 0.9
        : (reserveBottom > 0 ? s.height - reserveBottom : s.height * 0.86);
    final unit = layout == SceneLayout.portrait ? s.width : s.height;

    final ground = Rgb.hex('#6FA857').lerp(f.look.skyBottom, 0.2).scale(light);
    canvas.drawRect(ui.Rect.fromLTRB(0, groundY, s.width, s.height), ui.Paint()..color = _c(ground));

    for (final row in [0, 1]) {
      final depth = row == 0 ? 0.6 : 1.0; // back row paler/taller
      var x = -unit * 0.05 + (row == 0 ? unit * 0.04 : 0);
      final base = groundY - (row == 0 ? unit * 0.03 : 0);
      while (x < s.width) {
        final w = unit * (0.07 + rnd.nextDouble() * 0.08);
        final h = unit * (row == 0 ? 0.25 + rnd.nextDouble() * 0.3 : 0.12 + rnd.nextDouble() * 0.22);
        final d = w * 0.35;
        final wall = _walls[rnd.nextInt(_walls.length)].lerp(f.look.skyBottom, 0.15 + (1 - depth) * 0.25);
        final front = wall.scale(light);
        final side = wall.scale(light * 0.72);
        final top = wall.scale(math.min(1.0, light * 1.08));
        final r = ui.Rect.fromLTWH(x, base - h, w, h);
        canvas.drawPath(
          ui.Path()
            ..moveTo(r.right, r.bottom)
            ..lineTo(r.right, r.top)
            ..lineTo(r.right + d, r.top - d * 0.5)
            ..lineTo(r.right + d, r.bottom - d * 0.5)
            ..close(),
          ui.Paint()..color = _c(side),
        );
        canvas.drawPath(
          ui.Path()
            ..moveTo(r.left, r.top)
            ..lineTo(r.right, r.top)
            ..lineTo(r.right + d, r.top - d * 0.5)
            ..lineTo(r.left + d, r.top - d * 0.5)
            ..close(),
          ui.Paint()..color = _c(top),
        );
        canvas.drawRect(r, ui.Paint()..color = _c(front));
        _windows(canvas, r, rnd, night);
        x += w + unit * 0.006;
      }
    }
  }

  static void _windows(ui.Canvas canvas, ui.Rect r, math.Random rnd, double night) {
    final cw = r.width / 4, ch = cw * 1.4;
    final glass = ui.Paint()..color = _c(Rgb.hex('#3B4A5E'), 0.35 * (1 - night));
    final lit = ui.Paint()..color = _c(_lit, 0.95 * night);
    for (var y = r.top + ch * 0.6; y < r.bottom - ch * 1.2; y += ch * 1.5) {
      for (var i = 0; i < 3; i++) {
        final wr = ui.Rect.fromLTWH(r.left + cw * (0.45 + i * 1.15), y, cw * 0.6, ch * 0.75);
        final on = rnd.nextDouble() < 0.4;
        canvas.drawRect(wr, on && night > 0.05 ? lit : glass);
      }
    }
  }

  // ---------------------------------------------------------- weather FX
  static void _fog(ui.Canvas canvas, ui.Size s, SceneFrame f) {
    if (f.fx.fog <= 0.01) return;
    final col = f.look.skyBottom.lerp(_white, 0.4);
    final rect = ui.Rect.fromLTRB(0, s.height * 0.35, s.width, s.height);
    canvas.drawRect(
      rect,
      ui.Paint()..shader = ui.Gradient.linear(rect.topLeft, rect.bottomLeft, [_c(col, 0), _c(col, 0.75 * f.fx.fog)]),
    );
  }

  static void _precipitation(ui.Canvas canvas, ui.Size s, SceneFrame f, double t) {
    final rnd = math.Random(99);
    if (f.fx.rain > 0.01) {
      final n = (200 * f.fx.rain).round();
      final len = s.height * 0.03;
      final p = ui.Paint()
        ..color = _c(_white, 0.35 + 0.15 * f.fx.rain)
        ..strokeWidth = 1.2
        ..strokeCap = ui.StrokeCap.round;
      for (var i = 0; i < n; i++) {
        final x0 = rnd.nextDouble(), y0 = rnd.nextDouble(), sp = 0.9 + rnd.nextDouble() * 0.6;
        final y = ((y0 + t * sp) % 1.1 - 0.05) * s.height;
        final x = ((x0 + y / s.height * 0.12) % 1.0) * s.width;
        canvas.drawLine(ui.Offset(x, y), ui.Offset(x - len * 0.18, y - len), p);
      }
    }
    if (f.fx.snow > 0.01) {
      final n = (160 * f.fx.snow).round();
      final p = ui.Paint()..color = _c(_white, 0.9);
      for (var i = 0; i < n; i++) {
        final x0 = rnd.nextDouble(), y0 = rnd.nextDouble(), sp = 0.05 + rnd.nextDouble() * 0.06;
        final ph = rnd.nextDouble() * 6.28;
        final y = ((y0 + t * sp) % 1.05) * s.height;
        final x = ((x0 + 0.015 * math.sin(t * 0.9 + ph)) % 1.0) * s.width;
        canvas.drawCircle(ui.Offset(x, y), 1.2 + rnd.nextDouble() * 1.8, p);
      }
    }
  }
}

/// Off-screen render to PNG bytes (home-screen widgets and the live
/// wallpaper; reserves apply to the portrait layout only). [weather] false
/// leaves out rain, snow and lightning, for the live wallpaper, which
/// animates them itself.
Future<Uint8List> renderScenePng(
  SceneFrame frame, {
  SceneImages? images,
  String seedKey = '',
  int width = 840,
  int height = 480,
  SceneLayout layout = SceneLayout.widget,
  double reserveTop = 0,
  double reserveBottom = 0,
  bool exact = false,
  bool weather = true,
}) async {
  final rec = ui.PictureRecorder();
  final canvas = ui.Canvas(rec);
  final size = ui.Size(width.toDouble(), height.toDouble());
  SceneRenderer.paint(
    canvas,
    size,
    frame,
    images: images,
    seedKey: seedKey,
    layout: layout,
    reserveTop: reserveTop,
    reserveBottom: reserveBottom,
    exact: exact,
    weather: weather,
  );
  final img = await rec.endRecording().toImage(width, height);
  final data = await img.toByteData(format: ui.ImageByteFormat.png);
  img.dispose();
  return data!.buffer.asUint8List();
}
