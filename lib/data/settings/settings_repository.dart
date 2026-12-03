import 'dart:convert';

import 'package:shared_preferences/shared_preferences.dart';

import '../models/settings.dart';

/// Preferences in SharedPreferences (one JSON value).
class SettingsRepository {
  static const _key = 'settings_v1';

  /// Before the settings existed, a saved places list meant the user had
  /// already set the app up; treat them as onboarded.
  static const _legacySavedKey = 'saved_city_ids';

  Future<AppSettings> load() async {
    final prefs = await SharedPreferences.getInstance();
    final raw = prefs.getString(_key);
    if (raw == null) {
      return AppSettings(onboarded: prefs.containsKey(_legacySavedKey));
    }
    try {
      return AppSettings.fromJson(jsonDecode(raw) as Map<String, dynamic>);
    } catch (_) {
      return const AppSettings();
    }
  }

  Future<void> save(AppSettings s) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setString(_key, jsonEncode(s.toJson()));
  }
}
