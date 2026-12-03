@Tags(['golden'])
library;

import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/data/models/weather.dart';
import 'package:hourscape/engine/scene_frame.dart';
import 'package:hourscape/engine/scene_renderer.dart';

/// Regression images for the scene renderer (architecture.md §10, Golden).
/// Uses the procedural skyline so no image decoding is involved.
///
/// Regenerate after an intended visual change:
///   flutter test --update-goldens --tags golden
void main() {
  const dhakaLat = 23.7271, dhakaLon = 90.3966;
  // Dhaka is UTC+6: 06:58, 11:48, 16:38 and 20:30 local on 3 Dec 2026.
  final times = [
    DateTime.utc(2026, 12, 3, 0, 58),
    DateTime.utc(2026, 12, 3, 5, 48),
    DateTime.utc(2026, 12, 3, 10, 38),
    DateTime.utc(2026, 12, 3, 14, 30),
  ];

  Widget grid(List<WeatherCondition?> weathers, {SceneLayout layout = SceneLayout.portrait, Size cell = const Size(150, 270)}) {
    return Directionality(
      textDirection: TextDirection.ltr,
      child: Center(
        child: RepaintBoundary(
          key: const ValueKey('grid'),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              for (final w in weathers)
                Row(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    for (final t in times)
                      SizedBox.fromSize(
                        size: cell,
                        child: CustomPaint(
                          painter: _Scene(
                            computeFrame(
                              utc: t,
                              lat: dhakaLat,
                              lon: dhakaLon,
                              fx: w == null ? WeatherFx.none : WeatherFx.fromCondition(w),
                            ),
                            layout,
                          ),
                        ),
                      ),
                  ],
                ),
            ],
          ),
        ),
      ),
    );
  }

  testWidgets('portrait: dawn, noon, dusk, night × clear, rain, snow, fog', (tester) async {
    tester.view.physicalSize = const Size(600, 1080);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    await tester.pumpWidget(grid([null, WeatherCondition.rain, WeatherCondition.snow, WeatherCondition.fog]));
    await expectLater(find.byKey(const ValueKey('grid')), matchesGoldenFile('goldens/portrait_day_weather.png'));
  });

  testWidgets('widgets: 4×2 and 2×2 layouts across the day', (tester) async {
    tester.view.physicalSize = const Size(880, 400);
    tester.view.devicePixelRatio = 1;
    addTearDown(tester.view.reset);
    await tester.pumpWidget(
      Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          SizedBox(height: 110, child: grid([null], layout: SceneLayout.widget, cell: const Size(220, 110))),
          SizedBox(height: 110, child: grid([null], layout: SceneLayout.square, cell: const Size(110, 110))),
        ],
      ),
    );
    await expectLater(find.byType(Column).first, matchesGoldenFile('goldens/widget_layouts.png'));
  });
}

class _Scene extends CustomPainter {
  _Scene(this.frame, this.layout);
  final SceneFrame frame;
  final SceneLayout layout;

  @override
  void paint(Canvas canvas, Size size) =>
      SceneRenderer.paint(canvas, size, frame, seedKey: 'dhaka-bd', t: 1.5, layout: layout);

  @override
  bool shouldRepaint(_Scene old) => false;
}
