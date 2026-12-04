import 'dart:ui' as ui;

import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/core/calendar/festivals.dart';
import 'package:hourscape/engine/scene_frame.dart';
import 'package:hourscape/engine/scene_renderer.dart';

DateTime at(int y, int m, int d, [int h = 12]) => DateTime(y, m, d, h);

void main() {
  group('festivalAt', () {
    test('Pohela Boishakh in Bangladesh and West Bengal only', () {
      expect(festivalAt(at(2027, 4, 14), 'BD'), Festival.pohelaBoishakh);
      expect(festivalAt(at(2027, 4, 15), 'IN', admin: 'West Bengal'), Festival.pohelaBoishakh);
      expect(festivalAt(at(2027, 4, 14), 'IN', admin: 'Maharashtra'), isNull);
      expect(festivalAt(at(2027, 4, 15), 'BD'), isNull);
    });

    test('Eid covers the day before to two days after, in Muslim-majority countries', () {
      expect(festivalAt(at(2026, 3, 19), 'BD'), Festival.eidAlFitr);
      expect(festivalAt(at(2026, 3, 22), 'SA'), Festival.eidAlFitr);
      expect(festivalAt(at(2026, 3, 23), 'SA'), isNull);
      expect(festivalAt(at(2026, 3, 20), 'GB'), isNull);
      expect(festivalAt(at(2026, 5, 27), 'PK'), Festival.eidAlAdha);
      expect(festivalAt(at(2028, 2, 27), 'ID'), Festival.eidAlFitr);
    });

    test('Diwali in India and Nepal', () {
      expect(festivalAt(at(2026, 11, 8), 'IN'), Festival.diwali);
      expect(festivalAt(at(2026, 11, 8), 'NP'), Festival.diwali);
      expect(festivalAt(at(2026, 11, 8), 'US'), isNull);
    });

    test('Lunar New Year, including Tết and Seollal', () {
      expect(festivalAt(at(2027, 2, 6), 'CN'), Festival.lunarNewYear);
      expect(festivalAt(at(2027, 2, 9), 'VN'), Festival.lunarNewYear);
      expect(festivalAt(at(2027, 2, 5), 'KR'), Festival.lunarNewYear);
      expect(festivalAt(at(2027, 2, 6), 'JP'), isNull);
    });

    test('Christmas week, except where Eid is the main celebration', () {
      expect(festivalAt(at(2026, 12, 24), 'GB'), Festival.christmas);
      expect(festivalAt(at(2026, 12, 20), 'JP'), Festival.christmas);
      expect(festivalAt(at(2026, 12, 24), 'BD'), isNull);
      expect(festivalAt(at(2026, 12, 27), 'GB'), isNull);
    });

    test('New Year from the evening of 31 December, everywhere', () {
      expect(festivalAt(at(2026, 12, 31, 17), 'GB'), isNull);
      expect(festivalAt(at(2026, 12, 31, 19), 'GB'), Festival.newYear);
      expect(festivalAt(at(2027, 1, 1, 9), 'BD'), Festival.newYear);
      expect(festivalAt(at(2027, 1, 2), 'BD'), isNull);
    });

    test('an ordinary day has no festival', () {
      expect(festivalAt(at(2026, 12, 3), 'BD'), isNull);
      expect(festivalAt(at(2026, 7, 10), 'US'), isNull);
    });

    test('dates are tabled through 2032', () {
      expect(festivalAt(at(2032, 1, 14), 'BD'), Festival.eidAlFitr);
      expect(festivalAt(at(2032, 11, 2), 'IN'), Festival.diwali);
      expect(festivalAt(at(2032, 2, 11), 'CN'), Festival.lunarNewYear);
    });
  });

  test('fireworks only after dark, only for fireworks festivals', () {
    final night = computeFrame(utc: DateTime.utc(2026, 12, 31, 20), lat: 51.5, lon: -0.1, festival: Festival.newYear);
    final noon = computeFrame(utc: DateTime.utc(2027, 1, 1, 12), lat: 51.5, lon: -0.1, festival: Festival.newYear);
    final xmas = computeFrame(utc: DateTime.utc(2026, 12, 24, 22), lat: 51.5, lon: -0.1, festival: Festival.christmas);
    expect(night.fireworks, isTrue);
    expect(noon.fireworks, isFalse);
    expect(xmas.fireworks, isFalse);
  });

  test('every festival draws at night and by day in every layout', () {
    for (final fest in Festival.values) {
      for (final hour in [12, 21]) {
        final f = computeFrame(utc: DateTime.utc(2026, 12, 31, hour), lat: 23.8, lon: 90.4, festival: fest);
        for (final layout in SceneLayout.values) {
          final rec = ui.PictureRecorder();
          SceneRenderer.paint(ui.Canvas(rec), const ui.Size(400, 800), f, layout: layout, t: 1.7);
          rec.endRecording().dispose();
        }
      }
    }
  });
}
