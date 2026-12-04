import 'dart:convert';

import 'package:http/http.dart' as http;

import '../models/city.dart';
import '../models/weather.dart';

/// Open-Meteo current conditions plus hourly values from a day ago to three
/// days ahead. No API key needed.
/// NOTE: the free tier is for non-commercial use. Before you charge money
/// (Pro), move to their commercial plan or swap this class for another
/// provider — the rest of the app only sees [WeatherNow].
class OpenMeteoClient {
  OpenMeteoClient({http.Client? client}) : _http = client ?? http.Client();
  final http.Client _http;

  Future<WeatherNow> current(City city) async {
    final uri = Uri.https('api.open-meteo.com', '/v1/forecast', {
      'latitude': city.lat.toStringAsFixed(4),
      'longitude': city.lon.toStringAsFixed(4),
      'current': 'temperature_2m,weather_code,cloud_cover,precipitation,wind_speed_10m',
      // Yesterday through three days ahead, for dragging through time.
      'hourly': 'temperature_2m,weather_code,cloud_cover',
      'past_days': '1',
      'forecast_days': '4',
      'timezone': 'GMT',
    });
    final res = await _http.get(uri).timeout(const Duration(seconds: 10));
    if (res.statusCode != 200) {
      throw Exception('Open-Meteo ${res.statusCode}: ${res.body}');
    }
    final body = jsonDecode(res.body) as Map<String, dynamic>;
    final cur = body['current'] as Map<String, dynamic>;
    return WeatherNow(
      temperatureC: (cur['temperature_2m'] as num).toDouble(),
      wmoCode: (cur['weather_code'] as num).toInt(),
      cloudCover: ((cur['cloud_cover'] as num?) ?? 0).toDouble() / 100,
      precipitationMm: ((cur['precipitation'] as num?) ?? 0).toDouble(),
      windKph: ((cur['wind_speed_10m'] as num?) ?? 0).toDouble(),
      fetchedAt: DateTime.now().toUtc(),
      hourly: parseHourly(body['hourly'] as Map<String, dynamic>?),
    );
  }

  /// Open-Meteo returns parallel arrays; times are GMT without a zone suffix.
  static List<HourlyWeather> parseHourly(Map<String, dynamic>? h) {
    if (h == null) return const [];
    final times = (h['time'] as List?) ?? const [];
    final temps = (h['temperature_2m'] as List?) ?? const [];
    final codes = (h['weather_code'] as List?) ?? const [];
    final clouds = (h['cloud_cover'] as List?) ?? const [];
    final out = <HourlyWeather>[];
    for (var i = 0; i < times.length && i < temps.length && i < codes.length; i++) {
      if (temps[i] == null || codes[i] == null) continue;
      out.add(HourlyWeather(
        timeUtc: DateTime.parse('${times[i]}Z'),
        temperatureC: (temps[i] as num).toDouble(),
        wmoCode: (codes[i] as num).toInt(),
        cloudCover: i < clouds.length && clouds[i] != null ? (clouds[i] as num).toDouble() / 100 : null,
      ));
    }
    return out;
  }
}
