import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/app.dart';
import 'package:hourscape/data/cities/city_repository.dart';
import 'package:hourscape/data/models/city.dart';
import 'package:hourscape/data/models/settings.dart';
import 'package:hourscape/data/models/weather.dart';
import 'package:hourscape/data/weather/weather_repository.dart';
import 'package:hourscape/providers.dart';
import 'package:hourscape/theme/app_theme.dart';
import 'package:shared_preferences/shared_preferences.dart';
import 'package:timezone/data/latest_all.dart' as tzdata;

/// 14:30 UTC on Thursday 3 December 2026 = 20:30 in Dhaka, 14:30 in London.
final fixedNow = DateTime.utc(2026, 12, 3, 14, 30, 42);

bool _tzReady = false;
void initTimeZones() {
  if (_tzReady) return;
  tzdata.initializeTimeZones();
  _tzReady = true;
}

/// Weather without the network.
class FakeWeatherRepository extends WeatherRepository {
  @override
  Future<WeatherNow?> get(City city, {bool force = false}) async => WeatherNow(
        temperatureC: city.id == 'london-gb' ? 9 : 19,
        wmoCode: city.id == 'london-gb' ? 3 : 0,
        cloudCover: 0,
        precipitationMm: 0,
        windKph: 5,
        fetchedAt: fixedNow,
        hourly: [
          for (var i = 0; i < 12; i++)
            HourlyWeather(timeUtc: DateTime.utc(2026, 12, 3, 14 + i), temperatureC: 19.0 - i * 0.5, wmoCode: i < 6 ? 0 : 61),
        ],
      );

  @override
  Future<WeatherNow?> cached(City city) => get(city);
}

/// Fixed time, fake weather, no scene images (the procedural skyline is drawn).
final testOverrides = [
  secondProvider.overrideWith((ref) => Stream.value(fixedNow)),
  minuteProvider.overrideWith((ref) => Stream.value(fixedNow)),
  weatherTickProvider.overrideWith((ref) => Stream.value(0)),
  weatherRepositoryProvider.overrideWithValue(FakeWeatherRepository()),
  // Platform channels never answer inside the fake test clock.
  deviceTimeZoneProvider.overrideWith((ref) async => 'Europe/London'),
  ambientMotionProvider.overrideWith((ref) async => false),
  sceneImagesProvider.overrideWith((ref, city) async => null),
  sceneAssetProvider.overrideWith((ref, city) async => null),
];

/// Pumps the whole app (settings, onboarding and all) with [settings].
Future<void> pumpHourScape(
  WidgetTester tester, {
  AppSettings settings = const AppSettings(clockFormat: ClockFormat.h24, onboarded: true),
  List<String>? savedIds = const ['dhaka-bd', 'london-gb', 'new-york-us'],
  Size size = const Size(390, 844),
}) async {
  initTimeZones();
  // The full catalogue parses on an isolate, which the fake test clock
  // never lets finish: load it for real first (cached for the app).
  await tester.runAsync(() => CityRepository().all());
  SharedPreferences.setMockInitialValues({'saved_city_ids': ?savedIds});
  tester.view.physicalSize = size;
  tester.view.devicePixelRatio = 1;
  addTearDown(tester.view.reset);
  await tester.pumpWidget(
    ProviderScope(
      overrides: [...testOverrides, initialSettingsProvider.overrideWithValue(settings)],
      child: const HourScapeApp(),
    ),
  );
  await tester.pumpAndSettle();
}

/// Pumps [home] inside the app's theme with fixed time, fake weather, no
/// scene images (the procedural skyline is drawn instead) and [savedIds] as
/// the saved places.
Future<void> pumpApp(
  WidgetTester tester,
  Widget home, {
  Size size = const Size(390, 844),
  double textScale = 1,
  bool use24h = true,
  List<String> savedIds = const ['dhaka-bd', 'london-gb', 'new-york-us'],
}) async {
  initTimeZones();
  // The full catalogue parses on an isolate, which the fake test clock
  // never lets finish: load it for real first (cached for the app).
  await tester.runAsync(() => CityRepository().all());
  SharedPreferences.setMockInitialValues({'saved_city_ids': savedIds});
  tester.view.physicalSize = size;
  tester.view.devicePixelRatio = 1;
  addTearDown(tester.view.reset);

  await tester.pumpWidget(
    ProviderScope(
      overrides: [
        ...testOverrides,
      ],
      child: MaterialApp(
        theme: AppTheme.light(),
        darkTheme: AppTheme.dark(),
        themeMode: ThemeMode.dark,
        builder: (context, child) => MediaQuery(
          data: MediaQuery.of(context).copyWith(
            textScaler: TextScaler.linear(textScale),
            alwaysUse24HourFormat: use24h,
          ),
          child: child!,
        ),
        home: home,
      ),
    ),
  );
  // Let the saved list, weather and frames resolve.
  await tester.pumpAndSettle();
}
