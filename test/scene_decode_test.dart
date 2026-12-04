import 'dart:io';
import 'dart:ui' as ui;

import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/engine/scene_assets.dart';

/// Decodes real Blender-written WebP layers through the app's decode path
/// (other widget tests stub scene images out), so a format or decode
/// regression can't silently fall back to the procedural skyline.
void main() {
  Future<ui.Image> decode(String path, {int? maxWidth}) async =>
      decodeImage(File(path).readAsBytesSync(), maxWidth: maxWidth);

  testWidgets('a bundled layer decodes at full size with transparency', (tester) async {
    await tester.runAsync(() async {
      final img = await decode('assets/scenes/paris/day.webp');
      expect(img.width, 1440);
      expect(img.height, 1800);
      final data = (await img.toByteData(format: ui.ImageByteFormat.rawRgba))!;
      int alphaAt(int x, int y) => data.getUint8((y * img.width + x) * 4 + 3);
      expect(alphaAt(0, 0), 0, reason: 'sky area must be transparent');
      expect(alphaAt(img.width ~/ 2, (img.height * 0.8).round()), greaterThan(200), reason: 'the tile is opaque');
      img.dispose();
    });
  });

  testWidgets('maxWidth downscales during decode and keeps the aspect ratio', (tester) async {
    await tester.runAsync(() async {
      for (final city in ['dhaka', 'paris', 'agra']) {
        final img = await decode('assets/scenes/$city/night.webp', maxWidth: 600);
        expect(img.width, 600, reason: city);
        expect(img.height, 750, reason: city);
        img.dispose();
      }
      final small = await decode('assets/scenes/paris/dawn.webp', maxWidth: 4000);
      expect(small.width, 1440, reason: 'never upscales');
      small.dispose();
    });
  });

  test('display width is clamped to the rendered size', () {
    expect(SceneAssets.displayWidth, inInclusiveRange(480, 1440));
  });
}
