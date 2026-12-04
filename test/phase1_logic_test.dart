import 'package:flutter/widgets.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/app.dart';
import 'package:hourscape/core/solar/daylight.dart';
import 'package:hourscape/core/solar/solar.dart';
import 'package:hourscape/core/time/time_format.dart';
import 'package:hourscape/data/cities/place_index.dart';
import 'package:hourscape/data/models/city.dart';
import 'package:hourscape/data/models/settings.dart';
import 'package:hourscape/data/models/weather.dart';
import 'package:hourscape/data/weather/open_meteo_client.dart';
import 'package:hourscape/providers.dart';

City _city(String id, String name, String country, int pop, {String? admin}) => City(
      id: id,
      name: name,
      country: country,
      countryCode: id.substring(id.length - 2).toUpperCase(),
      lat: 0,
      lon: 0,
      timezone: 'UTC',
      population: pop,
      admin: admin,
    );

void main() {
  group('settings', () {
    test('JSON round trip', () {
      const s = AppSettings(
        clockFormat: ClockFormat.h12,
        tempUnit: TempUnit.fahrenheit,
        reduceMotion: true,
        onboarded: true,
      );
      expect(AppSettings.fromJson(s.toJson()), s);
    });

    test('unknown or missing values fall back to defaults', () {
      expect(AppSettings.fromJson({'clock': 'sundial', 'temp': 42}), const AppSettings());
      expect(AppSettings.fromJson({}), const AppSettings());
    });

    test('temperatures in both units', () {
      expect(formatTemp(19.4, TempUnit.celsius), '19°');
      expect(formatTemp(19.4, TempUnit.fahrenheit), '67°');
      expect(formatTemp(-40, TempUnit.fahrenheit), '-40°');
      expect(spokenTemp(0, TempUnit.fahrenheit), '32 degrees');
    });

    test('settings override the phone only where chosen', () {
      const mq = MediaQueryData(alwaysUse24HourFormat: true);
      expect(applySettings(mq, const AppSettings()).alwaysUse24HourFormat, isTrue);
      expect(applySettings(mq, const AppSettings(clockFormat: ClockFormat.h12)).alwaysUse24HourFormat, isFalse);
      expect(applySettings(mq, const AppSettings()).disableAnimations, isFalse);
      expect(applySettings(mq, const AppSettings(reduceMotion: true)).disableAnimations, isTrue);
      // The phone's own "Remove animations" can't be switched off by the app.
      expect(applySettings(const MediaQueryData(disableAnimations: true), const AppSettings()).disableAnimations, isTrue);
    });
  });

  group('time travel', () {
    test('snaps to 15 minutes, or to the minute, within -24 h..+72 h', () {
      expect(TimeTravelNotifier.snapOffset(const Duration(minutes: 7)), Duration.zero);
      expect(TimeTravelNotifier.snapOffset(const Duration(minutes: 8)), const Duration(minutes: 15));
      expect(TimeTravelNotifier.snapOffset(const Duration(minutes: -52)), const Duration(minutes: -45));
      expect(TimeTravelNotifier.snapOffset(const Duration(hours: 30)), const Duration(hours: 30));
      expect(TimeTravelNotifier.snapOffset(const Duration(hours: 80)), const Duration(hours: 72));
      expect(TimeTravelNotifier.snapOffset(const Duration(hours: -30)), const Duration(hours: -24));
      expect(TimeTravelNotifier.clampOffset(const Duration(minutes: 7)), const Duration(minutes: 7));
      expect(TimeTravelNotifier.clampOffset(const Duration(hours: -25)), const Duration(hours: -24));
    });

    test('labels', () {
      expect(travelLabel(Duration.zero), 'Now');
      expect(travelLabel(const Duration(hours: -3, minutes: -15)), '3 h 15 min ago');
      expect(travelLabel(const Duration(minutes: 45)), 'In 45 min');
      expect(travelLabel(const Duration(hours: 2)), 'In 2 h');
    });
  });

  group('daylight bands', () {
    const lat = 23.7271, lon = 90.3966; // Dhaka
    final start = DateTime.utc(2026, 12, 2, 14, 30);
    final end = DateTime.utc(2026, 12, 4, 14, 30);

    List<({DateTime midnightUtc, SunEvents events})> days(double lat, double lon, DateTime firstMidnight) => [
          for (var i = 0; i < 3; i++)
            (
              midnightUtc: firstMidnight.add(Duration(days: i)),
              events: sunEvents(firstMidnight.add(Duration(days: i)), lat, lon),
            ),
        ];

    test('Dhaka has two separate days of light in 48 hours', () {
      final segs = daylightSegments(
        days: days(lat, lon, DateTime.utc(2026, 12, 1, 18)),
        windowStart: start,
        windowEnd: end,
        lat: lat,
        lon: lon,
      );
      expect(segs, hasLength(2));
      for (final s in segs) {
        // ~10.7 h of daylight in December is ~22% of 48 h.
        expect(s.end - s.start, closeTo(0.22, 0.02));
      }
      expect(segs[0].end, lessThan(segs[1].start));
    });

    test('polar night has no light; midnight sun is all light', () {
      final tromsoWinter = daylightSegments(
        days: days(69.65, 18.96, DateTime.utc(2026, 12, 20, 23)),
        windowStart: DateTime.utc(2026, 12, 21),
        windowEnd: DateTime.utc(2026, 12, 23),
        lat: 69.65,
        lon: 18.96,
      );
      expect(tromsoWinter, isEmpty);

      final svalbardSummer = daylightSegments(
        days: days(78.22, 15.65, DateTime.utc(2026, 6, 20, 22)),
        windowStart: DateTime.utc(2026, 6, 21),
        windowEnd: DateTime.utc(2026, 6, 23),
        lat: 78.22,
        lon: 15.65,
      );
      expect(svalbardSummer, [const DaySegment(0, 1)]);
    });
  });

  group('place search', () {
    final index = PlaceIndex([
      _city('new-york-us', 'New York', 'United States', 8000000),
      _city('sao-paulo-br', 'São Paulo', 'Brazil', 12000000),
      _city('new-delhi-in', 'New Delhi', 'India', 300000),
      _city('tokyo-jp', 'Tokyo', 'Japan', 14000000),
      _city('newcastle-gb', 'Newcastle', 'United Kingdom', 300000),
      _city('york-gb', 'York', 'United Kingdom', 150000, admin: 'England'),
      _city('coxs-bazar-bd', "Cox's Bazar", 'Bangladesh', 200000),
    ]..sort((a, b) => b.population.compareTo(a.population)));

    test('accents and punctuation are ignored', () {
      expect(foldForSearch('São Paulo'), 'sao paulo');
      expect(foldForSearch("Cox's  Bazar"), 'coxs bazar');
      expect(index.search('sao').first.name, 'São Paulo');
      expect(index.search('coxs').first.name, "Cox's Bazar");
    });

    test('exact, then prefix, then word, then contains', () {
      final r = index.search('york').map((c) => c.name).toList();
      expect(r.first, 'York'); // exact beats the bigger New York
      expect(r[1], 'New York'); // word prefix
    });

    test('prefix matches keep population order', () {
      expect(index.search('new').map((c) => c.name), ['New York', 'New Delhi', 'Newcastle']);
    });

    test('country and region match after names', () {
      expect(index.search('japan').single.name, 'Tokyo');
      expect(index.search('england').single.name, 'York');
    });

    test('empty query lists the most populous', () {
      expect(index.search('', limit: 2).map((c) => c.name), ['Tokyo', 'São Paulo']);
    });
  });

  group('weather', () {
    test('weather at a moment: live now, interpolated past and forecast', () {
      final w = WeatherNow(
        temperatureC: 20,
        wmoCode: 0,
        cloudCover: 0,
        precipitationMm: 0,
        windKph: 3,
        fetchedAt: DateTime.utc(2026, 12, 3, 12, 10),
        hourly: [
          HourlyWeather(timeUtc: DateTime.utc(2026, 12, 3, 9), temperatureC: 10, wmoCode: 0, cloudCover: 0),
          HourlyWeather(timeUtc: DateTime.utc(2026, 12, 3, 10), temperatureC: 14, wmoCode: 61, cloudCover: 1),
          HourlyWeather(timeUtc: DateTime.utc(2026, 12, 3, 15), temperatureC: 30, wmoCode: 3, cloudCover: 1),
        ],
      );
      // Within half an hour of the fetch: the live conditions.
      expect(w.at(DateTime.utc(2026, 12, 3, 12, 30))!.temperatureC, 20);
      // Halfway between 09:00 and 10:00: halfway temperature and effects.
      final m = w.at(DateTime.utc(2026, 12, 3, 9, 30))!;
      expect(m.temperatureC, closeTo(12, 1e-9));
      expect(m.fx.rain, closeTo(0.65 / 2, 1e-9));
      expect(w.at(DateTime.utc(2026, 12, 3, 9, 40))!.condition, WeatherCondition.rain);
      // Beyond the data by more than an hour: unknown.
      expect(w.at(DateTime.utc(2026, 12, 3, 17)), isNull);
      expect(w.at(DateTime.utc(2026, 12, 3, 7, 30)), isNull);
    });

    test('hourly cloud cover parses and survives the cache', () {
      final h = OpenMeteoClient.parseHourly({
        'time': ['2026-12-03T14:00'],
        'temperature_2m': [19.2],
        'weather_code': [2],
        'cloud_cover': [55],
      });
      expect(h.single.cloudCover, closeTo(0.55, 1e-9));
      expect(HourlyWeather.fromJson(h.single.toJson()).cloudCover, closeTo(0.55, 1e-9));
    });

    test('hourly forecast parses Open-Meteo arrays as UTC', () {
      final h = OpenMeteoClient.parseHourly({
        'time': ['2026-12-03T14:00', '2026-12-03T15:00', '2026-12-03T16:00'],
        'temperature_2m': [19.2, null, 17.0],
        'weather_code': [0, 3, 61],
      });
      expect(h, hasLength(2));
      expect(h.first.timeUtc, DateTime.utc(2026, 12, 3, 14));
      expect(h.last.condition, WeatherCondition.rain);
    });

    test('cached weather without hourly data still loads', () {
      final w = WeatherNow.fromJson({
        't': 20,
        'code': 1,
        'cloud': 0.3,
        'precip': 0,
        'wind': 4,
        'at': '2026-12-03T14:00:00.000Z',
      });
      expect(w.hourly, isEmpty);
      final again = WeatherNow.fromJson(
        WeatherNow(
          temperatureC: 20,
          wmoCode: 1,
          cloudCover: 0.3,
          precipitationMm: 0,
          windKph: 4,
          fetchedAt: DateTime.utc(2026, 12, 3, 14),
          hourly: [HourlyWeather(timeUtc: DateTime.utc(2026, 12, 3, 15), temperatureC: 18, wmoCode: 2)],
        ).toJson(),
      );
      expect(again.hourly.single.temperatureC, 18);
    });
  });
}
