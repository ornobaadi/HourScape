@Tags(['golden', 'screenshot'])
library;

import 'dart:convert';
import 'dart:io';
import 'dart:math' as math;
import 'dart:ui' as ui;

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/app.dart';
import 'package:hourscape/core/time/city_time.dart';
import 'package:hourscape/data/cities/catalog_format.dart';
import 'package:hourscape/data/cities/city_repository.dart';
import 'package:hourscape/data/models/city.dart';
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
          layers[id] = SceneImages(
            map,
            heightFraction: (l['heightFraction'] as num?)?.toDouble() ?? 0.72,
            bounds: [
              for (final v in (l['bounds'] as List?) ?? const [0, 0, 1, 1]) (v as num).toDouble(),
            ],
            landmark: l['title'] as String?,
          );
        }
      }
    });
  }

  Future<void> pumpAt(
    WidgetTester tester,
    DateTime utc, {
    required List<String> saved,
    Size size = phone,
    AppSettings settings = const AppSettings(clockFormat: ClockFormat.h24, onboarded: true, scrubHintSeen: false),
  }) async {
    initTimeZones();
    await tester.runAsync(loadFonts);
    await decodeScenes(tester, saved);
    await tester.runAsync(() => CityRepository().all());
    SharedPreferences.setMockInitialValues({'saved_city_ids': saved});
    tester.view.physicalSize = size;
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

  Future<void> shot(String name, [WidgetTester? tester]) async {
    if (tester != null) {
      // Let Image.asset thumbnails decode before the capture.
      await tester.runAsync(() => Future<void>.delayed(const Duration(milliseconds: 400)));
      await tester.pumpAndSettle();
    }
    await expectLater(find.byType(HourScapeApp), matchesGoldenFile('out/$name.png'));
  }

  testWidgets('clock: Dhaka at night, Paris by day, scrubbing, ruler', (tester) async {
    await pumpAt(tester, DateTime.utc(2026, 12, 3, 14, 30, 42), saved: ['dhaka-bd', 'paris-fr', 'tokyo-jp']);
    await shot('01_clock_dhaka_night');

    // Drag the sun back through the evening.
    final bar = tester.getRect(
      find.byWidgetPredicate((w) => w is CustomPaint && w.painter.runtimeType.toString() == '_DayBarPainter'),
    );
    await tester.timedDragFrom(bar.center, Offset(-bar.width * 0.4, 0), const Duration(seconds: 2));
    await tester.pumpAndSettle();
    await shot('02_clock_dhaka_scrubbed');

    await tester.tap(find.text('Back to now'));
    await tester.pumpAndSettle();
    await tester.tap(find.byTooltip('Compare'));
    await tester.pumpAndSettle();
    await shot('03_time_ruler');
    await tester.tap(find.byTooltip('Now'));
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
    await shot('09_places', tester);
    await tester.tap(find.text('Add place'));
    await tester.pumpAndSettle();
    await shot('10_search', tester);
    await tester.enterText(find.byType(TextField), 'ky');
    await tester.pumpAndSettle();
    await shot('11_search_typed', tester);
    Navigator.of(tester.element(find.byType(TextField))).pop();
    await tester.pumpAndSettle();
    await tester.tap(find.byTooltip('Settings'));
    await tester.pumpAndSettle();
    await shot('12_settings');
  });

  // Home-screen widgets as launchers show them: the rendered PNG centre-
  // cropped to each widget shape, with the native text drawn on top.
  testWidgets('widgets: 4x2 and 2x2 at several launcher shapes', (tester) async {
    initTimeZones();
    await tester.runAsync(loadFonts);
    const places = {
      'shanghai-cn': ('Shanghai', 'Asia/Shanghai'),
      'amsterdam-nl': ('Amsterdam', 'Europe/Amsterdam'),
      'paris-fr': ('Paris', 'Europe/Paris'),
      'sylhet-bd': ('Sylhet', 'Asia/Dhaka'),
      'new-york-us': ('New York', 'America/New_York'),
      'sydney-au': ('Sydney', 'Australia/Sydney'),
    };
    await decodeScenes(tester, places.keys.toList());
    final catalog = parseCatalog(File('assets/catalog/cities.json').readAsStringSync());
    City cityOf(String id) => catalog.firstWhere((c) => c.id == id);

    await tester.runAsync(() async {
      Future<ui.Image> png(Uint8List bytes) async =>
          (await ui.instantiateImageCodec(bytes)).getNextFrame().then((f) => f.image);

      void text(ui.Canvas c, String s, double x, double y, double size, String family, FontWeight w, double alpha) {
        final pb = ui.ParagraphBuilder(ui.ParagraphStyle(fontFamily: family, fontSize: size, fontWeight: w))
          ..pushStyle(
            ui.TextStyle(
              color: ui.Color.fromRGBO(255, 255, 255, alpha),
              shadows: const [ui.Shadow(color: ui.Color(0x59000000), offset: ui.Offset(0, 1), blurRadius: 6)],
              letterSpacing: family == 'Gabarito' && size > 30 ? -size * 0.02 : 0,
            ),
          )
          ..addText(s);
        final p = pb.build()..layout(const ui.ParagraphConstraints(width: 2000));
        c.drawParagraph(p, ui.Offset(x, y));
      }

      // dp → px at 2.75 density; one sheet row per place.
      const d = 2.75;
      const shapes = [(1.4, 'w'), (1.75, 'w'), (2.2, 'w'), (0.85, 's'), (1.0, 's'), (1.2, 's')];
      const cellH = 150 * d;
      final rec = ui.PictureRecorder();
      final c = ui.Canvas(rec);
      var sheetW = 0.0;
      final night = DateTime.utc(2026, 12, 3, 16, 0); // evening in Asia, morning in the Americas
      var row = 0;
      for (final entry in places.entries) {
        final city = cityOf(entry.key);
        for (final utc in [night, DateTime.utc(2026, 12, 3, 8, 0)]) {
          final frame = computeFrame(utc: utc, lat: city.lat, lon: city.lon);
          final wide = await png(
            await renderScenePng(
              frame,
              images: layers[entry.key],
              seedKey: entry.key,
              width: 840,
              height: 480,
              layout: SceneLayout.widget,
            ),
          );
          final square = await png(
            await renderScenePng(
              frame,
              images: layers[entry.key],
              seedKey: entry.key,
              width: 420,
              height: 420,
              layout: SceneLayout.square,
            ),
          );
          var x = 20.0;
          final y = 20 + row * (cellH + 20);
          for (final (aspect, kind) in shapes) {
            final img = kind == 'w' ? wide : square;
            final h = cellH, w = h * aspect;
            // centerCrop
            final iw = img.width.toDouble(), ih = img.height.toDouble();
            final scale = math.max(w / iw, h / ih);
            final sw = w / scale, sh = h / scale;
            final src = ui.Rect.fromLTWH((iw - sw) / 2, (ih - sh) / 2, sw, sh);
            final dst = ui.Rect.fromLTWH(x, y, w, h);
            c.save();
            c.clipRRect(ui.RRect.fromRectAndRadius(dst, const ui.Radius.circular(24 * d)));
            c.drawImageRect(img, src, dst, ui.Paint()..filterQuality = ui.FilterQuality.medium);
            final local = cityTime(city, utc);
            final time = '${local.hour}:${local.minute.toString().padLeft(2, '0')}';
            final pad = (kind == 'w' ? 18 : 14) * d;
            final big = (kind == 'w' ? 40 : 30) * d;
            text(c, time, x + pad, y + pad, big, 'Gabarito', FontWeight.w400, 1);
            text(
              c,
              entry.value.$1,
              x + pad,
              y + pad + big * 1.05,
              (kind == 'w' ? 16 : 13) * d,
              'Gabarito',
              FontWeight.w500,
              1,
            );
            if (kind == 'w') {
              text(c, '18° Clear', x + pad, y + pad + big * 1.05 + 22 * d, 13 * d, 'Manrope', FontWeight.w500, 0.85);
            }
            c.restore();
            x += w + 20;
          }
          sheetW = math.max(sheetW, x);
          row++;
        }
      }
      final sheetH = 20 + row * (cellH + 20);
      final pic = rec.endRecording();
      final out = ui.PictureRecorder();
      ui.Canvas(out)
        ..drawRect(ui.Rect.fromLTWH(0, 0, sheetW, sheetH), ui.Paint()..color = const ui.Color(0xFF2B3A3A))
        ..drawPicture(pic);
      final img = await out.endRecording().toImage(sheetW.round(), sheetH.round());
      final bytes = await img.toByteData(format: ui.ImageByteFormat.png);
      final file = File('test/screenshots/out/14_widgets.png');
      await file.parent.create(recursive: true);
      await file.writeAsBytes(bytes!.buffer.asUint8List());
    });
  });

  // Play Store screenshots (P1-09): 1080 x 1920, since Play rejects anything
  // longer than 2:1. Written as out/store_*.png.
  testWidgets('store screenshots', (tester) async {
    const store = Size(1080, 1920);
    await pumpAt(
      tester,
      DateTime.utc(2026, 12, 3, 14, 30, 42),
      saved: ['dhaka-bd', 'paris-fr', 'london-gb', 'tokyo-jp'],
      size: store,
      settings: const AppSettings(clockFormat: ClockFormat.h12, onboarded: true, scrubHintSeen: true),
    );
    await shot('store_1_dhaka_night', tester);
    await tester.fling(find.byType(PageView), const Offset(-600, 0), 2000);
    await tester.pumpAndSettle();
    await shot('store_2_paris_afternoon', tester);
    await tester.tap(find.byTooltip('Compare'));
    await tester.pumpAndSettle();
    await shot('store_3_time_ruler', tester);
    await tester.tap(find.byTooltip('Places'));
    await tester.pumpAndSettle();
    await shot('store_4_places', tester);
  });

  testWidgets('onboarding', (tester) async {
    await pumpAt(
      tester,
      DateTime.utc(2026, 12, 3, 11, 0),
      saved: const [],
      settings: const AppSettings(clockFormat: ClockFormat.h24),
    );
    await shot('13_onboarding');
  });
}
