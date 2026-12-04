@Tags(['golden', 'screenshot'])
library;

import 'dart:convert';
import 'dart:io';
import 'dart:ui' as ui;

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/app.dart';
import 'package:hourscape/data/models/settings.dart';
import 'package:hourscape/engine/scene_assets.dart';
import 'package:hourscape/engine/scene_frame.dart';
import 'package:hourscape/engine/scene_renderer.dart';
import 'package:hourscape/providers.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../helpers.dart';

/// Phone-sized screenshots of the real app (real fonts, real scene layers)
/// for reviewing the UI without a device. Not a regression test: the
/// images are written, not compared. Run in the cloud by
/// `.github/workflows/screens.yml`:
///   flutter test --tags screenshot --update-goldens test/screenshots
/// Output: test/screenshots/out/*.png (git-ignored).
void main() {
  const phone = Size(1080, 2340);
  const dpr = 2.75;

  Future<void> loadFonts() async {
    final manifest = jsonDecode(await rootBundle.loadString('FontManifest.json')) as List;
    for (final f in manifest.cast<Map<String, dynamic>>()) {
      final loader = FontLoader(f['family'] as String);
      for (final a in (f['fonts'] as List).cast<Map<String, dynamic>>()) {
        loader.addFont(rootBundle.load(a['asset'] as String));
      }
      await loader.load();
    }
  }

  final layers = <String, SceneImages>{};

  Future<void> decodeScenes(WidgetTester tester, List<String> ids) async {
    await tester.runAsync(() async {
      final catalog = jsonDecode(File('assets/catalog/scenes.json').readAsStringSync()) as Map<String, dynamic>;
      for (final l in (catalog['landmarks'] as List).cast<Map<String, dynamic>>()) {
        final cities = (l['cities'] as List).cast<String>();
        final hit = cities.where(ids.contains);
        if (hit.isEmpty || layers.containsKey(hit.first)) continue;
        final map = <LightKey, ui.Image>{};
        for (final k in LightKey.values) {
          final bytes = File('assets/scenes/${l['path']}/${k.name}.webp').readAsBytesSync();
          map[k] = await decodeImage(bytes, maxWidth: (phone.width * 1.1).round());
        }
        for (final id in hit) {
          layers[id] = SceneImages(map, heightFraction: (l['heightFraction'] as num?)?.toDouble() ?? 0.72);
        }
      }
    });
  }

  Future<void> pumpAt(
    WidgetTester tester,
    DateTime utc, {
    required List<String> saved,
    AppSettings settings = const AppSettings(clockFormat: ClockFormat.h24, onboarded: true, scrubHintSeen: false),
  }) async {
    initTimeZones();
    await tester.runAsync(loadFonts);
    await decodeScenes(tester, saved);
    SharedPreferences.setMockInitialValues({'saved_city_ids': saved});
    tester.view.physicalSize = phone;
    tester.view.devicePixelRatio = dpr;
    tester.view.padding = const FakeViewPadding(top: 66, bottom: 44);
    addTearDown(tester.view.reset);
    await tester.pumpWidget(
      ProviderScope(
        overrides: [
          secondProvider.overrideWith((ref) => Stream.value(utc)),
          minuteProvider.overrideWith((ref) => Stream.value(utc)),
          weatherTickProvider.overrideWith((ref) => Stream.value(0)),
          weatherRepositoryProvider.overrideWithValue(FakeWeatherRepository()),
          sceneImagesProvider.overrideWith((ref, city) async => layers[city.id]),
          initialSettingsProvider.overrideWithValue(settings),
        ],
        child: const HourScapeApp(),
      ),
    );
    await tester.pumpAndSettle();
  }

  Future<void> shot(String name) =>
      expectLater(find.byType(HourScapeApp), matchesGoldenFile('out/$name.png'));

  testWidgets('clock: Dhaka at night, Paris by day, scrubbing, ruler', (tester) async {
    await pumpAt(tester, DateTime.utc(2026, 12, 3, 14, 30, 42), saved: ['dhaka-bd', 'paris-fr', 'tokyo-jp']);
    await shot('01_clock_dhaka_night');

    // Drag the sun back through the evening.
    final bar = tester.getRect(find.byWidgetPredicate(
      (w) => w is CustomPaint && w.painter.runtimeType.toString() == '_DayBarPainter',
    ));
    await tester.timedDragFrom(bar.center, Offset(-bar.width * 0.4, 0), const Duration(seconds: 2));
    await tester.pumpAndSettle();
    await shot('02_clock_dhaka_scrubbed');

    await tester.tap(find.text('Back to now'));
    await tester.pumpAndSettle();
    await tester.tap(find.byTooltip('Time travel'));
    await tester.pumpAndSettle();
    await shot('03_time_ruler');
    await tester.tap(find.byTooltip('Close time travel'));
    await tester.pumpAndSettle();

    await tester.fling(find.byType(PageView), const Offset(-600, 0), 2000);
    await tester.pumpAndSettle();
    await shot('04_clock_paris_morning');
  });

  testWidgets('clock: new landmark scenes by day', (tester) async {
    await pumpAt(tester, DateTime.utc(2026, 12, 3, 6, 10), saved: ['sylhet-bd', 'colombo-lk', 'riyadh-sa']);
    await shot('05_clock_sylhet_day');
    for (final name in ['06_clock_colombo_day', '07_clock_riyadh_day']) {
      await tester.fling(find.byType(PageView), const Offset(-600, 0), 2000);
      await tester.pumpAndSettle();
      await shot(name);
    }
  });

  testWidgets('places, search, details, settings', (tester) async {
    await pumpAt(tester, DateTime.utc(2026, 12, 3, 11, 0), saved: ['dhaka-bd', 'london-gb', 'new-york-us', 'tokyo-jp']);
    await tester.tap(find.text('Dhaka'));
    await tester.pumpAndSettle();
    await shot('08_place_details');
    await tester.tapAt(const Offset(20, 120));
    await tester.pumpAndSettle();

    await tester.tap(find.byTooltip('Places'));
    await tester.pumpAndSettle();
    await shot('09_places');
    await tester.tap(find.text('Add place'));
    await tester.pumpAndSettle();
    await shot('10_search');
    await tester.enterText(find.byType(TextField), 'ky');
    await tester.pumpAndSettle();
    await shot('11_search_typed');
    Navigator.of(tester.element(find.byType(TextField))).pop();
    await tester.pumpAndSettle();
    await tester.tap(find.byTooltip('Settings'));
    await tester.pumpAndSettle();
    await shot('12_settings');
  });

  testWidgets('onboarding', (tester) async {
    await pumpAt(tester, DateTime.utc(2026, 12, 3, 11, 0),
        saved: const [], settings: const AppSettings(clockFormat: ClockFormat.h24));
    await shot('13_onboarding');
  });
}
