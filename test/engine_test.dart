import 'package:hourscape/core/solar/moon.dart';
import 'package:hourscape/core/solar/solar.dart';
import 'package:hourscape/core/time/time_format.dart';
import 'package:hourscape/data/models/city.dart';
import 'package:hourscape/data/models/weather.dart';
import 'package:hourscape/engine/scene_catalog.dart';
import 'package:hourscape/engine/scene_frame.dart';
import 'package:hourscape/engine/scene_look.dart';
import 'package:flutter_test/flutter_test.dart';

const dhakaLat = 23.7271, dhakaLon = 90.3966;
const dhaka = City(
  id: 'dhaka-bd',
  name: 'Dhaka',
  country: 'Bangladesh',
  countryCode: 'BD',
  lat: dhakaLat,
  lon: dhakaLon,
  timezone: 'Asia/Dhaka',
  population: 10356500,
);

void main() {
  group('solar', () {
    test('Dhaka solar noon on 2026-12-03 is ~11:48 local, sun ~44° high, due south', () {
      // Local midnight Asia/Dhaka (UTC+6) = 18:00 UTC the previous day.
      final midnight = DateTime.utc(2026, 12, 2, 18);
      final ev = sunEvents(midnight, dhakaLat, dhakaLon);
      final noonLocal = ev.solarNoon.add(const Duration(hours: 6));
      expect(noonLocal.hour, 11);
      expect(noonLocal.minute, closeTo(48, 3));
      final p = solarPosition(ev.solarNoon, dhakaLat, dhakaLon);
      expect(p.elevation, closeTo(44.2, 0.5));
      expect(p.azimuth, closeTo(180, 2));
    });

    test('Dhaka sunrise ~06:26 and sunset ~17:10 local on 2026-12-03', () {
      final ev = sunEvents(DateTime.utc(2026, 12, 2, 18), dhakaLat, dhakaLon);
      final rise = ev.sunrise!.add(const Duration(hours: 6));
      final set = ev.sunset!.add(const Duration(hours: 6));
      expect(rise.hour * 60 + rise.minute, closeTo(6 * 60 + 26, 4));
      expect(set.hour * 60 + set.minute, closeTo(17 * 60 + 10, 4));
    });

    test('polar night has no sunrise (Tromsø, 21 Dec)', () {
      final ev = sunEvents(DateTime.utc(2026, 12, 20, 23), 69.65, 18.96);
      expect(ev.sunrise, isNull);
      expect(ev.sunset, isNull);
    });
  });

  group('moon', () {
    test('6 Nov 2026 is a waning crescent', () {
      expect(moonPhase(DateTime.utc(2026, 11, 6, 12)).name, 'Waning crescent');
    });
    test('illumination is between 0 and 1', () {
      for (var d = 0; d < 60; d++) {
        final i = moonPhase(DateTime.utc(2026, 1, 1).add(Duration(days: d))).illumination;
        expect(i >= 0 && i <= 1, isTrue);
      }
    });
  });

  group('time format', () {
    test('offset labels', () {
      expect(offsetLabel(const Duration(hours: 11), const Duration(hours: 6)), '5h ahead');
      expect(offsetLabel(const Duration(hours: -8), const Duration(hours: 6)), '14h behind');
      expect(offsetLabel(const Duration(hours: 5, minutes: 30), const Duration(hours: 6)), '30m behind');
      expect(offsetLabel(const Duration(hours: 6), const Duration(hours: 6)), 'Same time');
      expect(utcLabel(const Duration(hours: 5, minutes: 45)), 'UTC+5:45');
      expect(utcLabel(const Duration(hours: -3)), 'UTC-3');
    });
  });

  group('scene', () {
    test('light weights always sum to 1', () {
      for (var el = -30.0; el <= 60; el += 0.5) {
        for (final m in [true, false]) {
          final w = lightWeights(el, isMorning: m);
          final sum = w.values.fold<double>(0, (a, b) => a + b);
          expect(sum, closeTo(1, 1e-9));
        }
      }
    });

    test('dawn uses the dawn render, evening uses the dusk render', () {
      expect(lightWeights(5, isMorning: true).containsKey(LightKey.dawn), isTrue);
      expect(lightWeights(5, isMorning: false).containsKey(LightKey.dusk), isTrue);
    });

    test('night look is dark with light text; noon look is bright', () {
      expect(lookFor(-30).prefersLightText, isTrue);
      expect(lookFor(-30).night, 1);
      expect(lookFor(50).night, 0);
      expect(lookFor(50).skyBottom.luminance, greaterThan(0.6));
    });

    test('overcast greys the sky', () {
      final clear = lookFor(40);
      final grey = lookFor(40, overcast: 1);
      double sat(Rgb c) =>
          [c.r, c.g, c.b].reduce((a, b) => a > b ? a : b) - [c.r, c.g, c.b].reduce((a, b) => a < b ? a : b);
      expect(sat(grey.skyTop), lessThan(sat(clear.skyTop)));
    });

    test('weather codes map to effects', () {
      expect(WeatherCondition.fromWmo(63), WeatherCondition.rain);
      expect(WeatherCondition.fromWmo(95), WeatherCondition.thunder);
      expect(WeatherFx.fromCondition(WeatherCondition.snow).snow, greaterThan(0));
    });

    test('catalog resolves bespoke scene first, then archetype', () {
      final files = {for (final k in LightKey.values) k.name: '${k.name}.webp'};
      final cat = SceneCatalog.fromJson({
        'root': 'assets/scenes',
        'landmarks': [
          {
            'id': 'dhaka',
            'path': 'dhaka',
            'cities': ['dhaka-bd'],
            'files': files,
          },
        ],
        'archetypes': [
          {
            'id': 'tropical',
            'path': '_arch/tropical',
            'match': {
              'climate': ['tropical'],
            },
            'files': files,
          },
          {
            'id': 'temperate',
            'path': '_arch/temperate',
            'match': {
              'climate': ['temperate'],
            },
            'files': files,
          },
        ],
      });
      expect(cat.resolve(dhaka)!.id, 'dhaka');
      expect(cat.resolve(dhaka)!.pathFor(LightKey.night), 'assets/scenes/dhaka/night.webp');
      const singapore = City(
        id: 'singapore-sg',
        name: 'Singapore',
        country: 'Singapore',
        countryCode: 'SG',
        lat: 1.29,
        lon: 103.85,
        timezone: 'Asia/Singapore',
      );
      // No landmark here: resolve() draws the procedural skyline; the
      // archetype is only the stand-in while a landmark downloads.
      expect(cat.resolve(singapore), isNull);
      expect(cat.resolveArchetype(singapore)!.id, 'tropical');
      const reykjavik = City(
        id: 'reykjavik-is',
        name: 'Reykjavík',
        country: 'Iceland',
        countryCode: 'IS',
        lat: 64.15,
        lon: -21.94,
        timezone: 'Atlantic/Reykjavik',
      );
      expect(cat.resolve(reykjavik), isNull); // -> procedural skyline
    });

    test('computeFrame is deterministic', () {
      final t = DateTime.utc(2026, 12, 3, 6);
      final a = computeFrame(utc: t, lat: dhakaLat, lon: dhakaLon);
      final b = computeFrame(utc: t, lat: dhakaLat, lon: dhakaLon);
      expect(a.sun.elevation, b.sun.elevation);
      expect(a.weights, b.weights);
    });
  });
}
