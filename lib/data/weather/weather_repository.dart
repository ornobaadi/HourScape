import 'dart:convert';

import 'package:shared_preferences/shared_preferences.dart';

import '../models/city.dart';
import '../models/weather.dart';
import 'open_meteo_client.dart';

/// Cache-first weather: returns the cached value if it is fresh (< 30 min),
/// otherwise fetches. On network failure, falls back to any cached value.
class WeatherRepository {
  WeatherRepository({OpenMeteoClient? client}) : _client = client ?? OpenMeteoClient();
  final OpenMeteoClient _client;

  static String _key(City c) => 'wx_${c.id}';

  Future<WeatherNow?> cached(City city) async {
    final prefs = await SharedPreferences.getInstance();
    final raw = prefs.getString(_key(city));
    if (raw == null) return null;
    try {
      return WeatherNow.fromJson(jsonDecode(raw) as Map<String, dynamic>);
    } catch (_) {
      return null;
    }
  }

  Future<WeatherNow?> get(City city, {bool force = false}) async {
    final old = await cached(city);
    if (!force && old != null && !old.isStale(DateTime.now().toUtc())) return old;
    try {
      final fresh = await _client.current(city);
      final prefs = await SharedPreferences.getInstance();
      await prefs.setString(_key(city), jsonEncode(fresh.toJson()));
      return fresh;
    } catch (_) {
      return old; // offline: keep showing the last known weather
    }
  }
}
