import 'dart:convert';
import 'dart:io';
import 'dart:ui' as ui;

import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/engine/scene_renderer.dart';

/// The home-screen widget picture is centre-cropped by the launcher to the
/// widget's shape. Every landmark's outline must stay inside what each crop
/// keeps and clear of the text column.
void main() {
  final scenes = jsonDecode(File('assets/catalog/scenes.json').readAsStringSync()) as Map<String, dynamic>;
  // Landmarks and archetypes alike end up on the widget.
  final landmarks = [
    ...(scenes['landmarks'] as List).cast<Map<String, dynamic>>(),
    ...((scenes['archetypes'] as List?) ?? const []).cast<Map<String, dynamic>>(),
  ];
  const img = ui.Size(1440, 1800);

  ui.Rect outline(ui.Size s, SceneLayout layout, List<double> b) {
    final r = SceneRenderer.landmarkRect(s, img, 0.72, layout, bounds: b);
    return ui.Rect.fromLTRB(
      r.left + b[0] * r.width,
      r.top + b[1] * r.height,
      r.left + b[2] * r.width,
      r.top + b[3] * r.height,
    );
  }

  ui.Rect crop(ui.Size s, double aspect) {
    final w = s.width / s.height > aspect ? s.height * aspect : s.width;
    final h = w / aspect;
    return ui.Rect.fromCenter(center: s.center(ui.Offset.zero), width: w, height: h);
  }

  bool inside(ui.Rect outer, ui.Rect inner) =>
      inner.left >= outer.left - 0.5 &&
      inner.top >= outer.top - 0.5 &&
      inner.right <= outer.right + 0.5 &&
      inner.bottom <= outer.bottom + 0.5;

  test('every landmark has bounds', () {
    expect(landmarks.where((l) => l['bounds'] == null).map((l) => l['id']), isEmpty);
  });

  test('4x2: landmark fits every crop from 1.4:1 to 2.2:1, right of the text', () {
    const s = ui.Size(840, 480);
    for (final l in landmarks) {
      final b = [for (final v in l['bounds'] as List) (v as num).toDouble()];
      final o = outline(s, SceneLayout.widget, b);
      for (final a in [1.4, 1.6, 1.75, 2.0, 2.2]) {
        expect(inside(crop(s, a), o), isTrue, reason: '${l['id']} at $a:1 → $o');
      }
      expect(o.left, greaterThanOrEqualTo(crop(s, 1.4).left + crop(s, 1.4).width * 0.42 - 0.5), reason: '${l['id']}');
      // Big enough to read as the landmark, not a speck.
      expect(o.height, greaterThan(s.height * 0.35), reason: '${l['id']}');
    }
  });

  test('2x2: landmark fits every crop from 0.85:1 to 1.2:1, below the text', () {
    const s = ui.Size(420, 420);
    for (final l in landmarks) {
      final b = [for (final v in l['bounds'] as List) (v as num).toDouble()];
      final o = outline(s, SceneLayout.square, b);
      for (final a in [0.85, 1.0, 1.2]) {
        expect(inside(crop(s, a), o), isTrue, reason: '${l['id']} at $a:1 → $o');
      }
    }
  });

  test('4x4 band: landmark fits every crop from 3:1 to 5:1, right of the time', () {
    const s = ui.Size(840, 210);
    for (final l in landmarks) {
      final b = [for (final v in l['bounds'] as List) (v as num).toDouble()];
      final o = outline(s, SceneLayout.band, b);
      for (final a in [3.0, 4.0, 5.0]) {
        expect(inside(crop(s, a), o), isTrue, reason: '${l['id']} at $a:1 → $o');
      }
      expect(o.left, greaterThanOrEqualTo(crop(s, 3).left + crop(s, 3).width * 0.45 - 0.5), reason: '${l['id']}');
      expect(o.height, greaterThan(s.height * 0.3), reason: '${l['id']}');
    }
  });

  test('app: on a short 16:9 phone every landmark stays below the clock', () {
    const s = ui.Size(411, 731); // 1080 x 1920 at 2.625
    const reserveBottom = 260.0, reserveTop = 230.0;
    for (final l in landmarks) {
      final b = [for (final v in l['bounds'] as List) (v as num).toDouble()];
      final r = SceneRenderer.landmarkRect(
        s,
        img,
        0.72,
        SceneLayout.portrait,
        reserveBottom: reserveBottom,
        reserveTop: reserveTop,
        bounds: b,
      );
      expect(r.top + b[1] * r.height, greaterThanOrEqualTo(reserveTop - 0.5), reason: '${l['id']}');
    }
  });

  test('app: every tile is drawn the same width, centred, inside the screen', () {
    const s = ui.Size(393, 873);
    for (final l in landmarks) {
      final b = [for (final v in l['bounds'] as List) (v as num).toDouble()];
      final r = SceneRenderer.landmarkRect(s, img, 0.72, SceneLayout.portrait, reserveBottom: 260, bounds: b);
      final left = r.left + b[0] * r.width, right = r.left + b[2] * r.width;
      // Only height limits (very tall scenes) may make a tile narrower.
      expect(right - left, lessThanOrEqualTo(s.width * SceneRenderer.tileWidth + 0.5), reason: '${l['id']}');
      expect(left, greaterThanOrEqualTo(-0.5), reason: '${l['id']}');
      expect(right, lessThanOrEqualTo(s.width + 0.5), reason: '${l['id']}');
      expect((left + right) / 2, closeTo(s.width / 2, 0.5), reason: '${l['id']}');
    }
  });

  test('app: on a tall 20:9 phone the reserve changes nothing', () {
    const s = ui.Size(393, 873);
    for (final l in landmarks.take(10)) {
      final b = [for (final v in l['bounds'] as List) (v as num).toDouble()];
      final free = SceneRenderer.landmarkRect(s, img, 0.72, SceneLayout.portrait, reserveBottom: 260, bounds: b);
      final kept = SceneRenderer.landmarkRect(
        s,
        img,
        0.72,
        SceneLayout.portrait,
        reserveBottom: 260,
        reserveTop: 150,
        bounds: b,
      );
      if (free.top + b[1] * free.height >= 150) expect(kept, free, reason: '${l['id']}');
    }
  });

  test("a picture made for the widget's own shape gets a much bigger landmark", () {
    for (final l in landmarks) {
      final b = ((l['bounds'] as List?) ?? const [0, 0, 1, 1]).map((e) => (e as num).toDouble()).toList();
      for (final (size, layout) in [
        (const ui.Size(900, 563), SceneLayout.widget),
        (const ui.Size(900, 900), SceneLayout.square),
        (const ui.Size(900, 281), SceneLayout.band),
      ]) {
        final r = SceneRenderer.landmarkRect(size, img, 0.72, layout, bounds: b, exact: true);
        final art = ui.Rect.fromLTRB(
          r.left + b[0] * r.width,
          r.top + b[1] * r.height,
          r.left + b[2] * r.width,
          r.top + b[3] * r.height,
        );
        final safe = outline(size, layout, b);
        expect(art.width * art.height, greaterThan(safe.width * safe.height * 1.2), reason: '${l['id']} $layout');
        // Still on the picture, clear of the text side.
        final box = SceneRenderer.widgetArtBox(size, layout, exact: true);
        expect(art.left, greaterThanOrEqualTo(box.left - 0.5), reason: '${l['id']} $layout');
        expect(art.bottom, lessThanOrEqualTo(size.height + 0.5), reason: '${l['id']} $layout');
      }
    }
  });
}
