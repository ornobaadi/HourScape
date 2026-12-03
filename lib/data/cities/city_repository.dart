import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';
import 'package:shared_preferences/shared_preferences.dart';

import '../models/city.dart';
import 'place_index.dart';

/// Place catalogue (bundled JSON) + the user's saved list (SharedPreferences).
/// Works in the background isolate too, so the widget task can use it.
class CityRepository {
  static const _savedKey = 'saved_city_ids';
  static const defaultCityIds = ['dhaka-bd', 'london-gb', 'new-york-us'];

  static List<City>? _all;
  static PlaceIndex? _index;

  Future<List<City>> all() async {
    if (_all != null) return _all!;
    final raw = await rootBundle.loadString('assets/catalog/cities.json');
    // The full GeoNames catalogue is a few MB: parse it off the UI thread so
    // the first search never janks. The small sample parses inline.
    final list = raw.length > 200000 ? await compute(_parse, raw) : _parse(raw);
    return _all = list..sort((a, b) => b.population.compareTo(a.population));
  }

  static List<City> _parse(String raw) =>
      (jsonDecode(raw) as List).cast<Map<String, dynamic>>().map(City.fromJson).toList();

  Future<List<City>> search(String query, {int limit = 30}) async {
    final index = _index ??= PlaceIndex(await all());
    return index.search(query, limit: limit);
  }

  Future<City?> byId(String id) async {
    for (final c in await all()) {
      if (c.id == id) return c;
    }
    return null;
  }

  Future<List<City>> loadSaved() async {
    final prefs = await SharedPreferences.getInstance();
    final ids = prefs.getStringList(_savedKey) ?? defaultCityIds;
    final byId = {for (final c in await all()) c.id: c};
    return [for (final id in ids) if (byId[id] != null) byId[id]!];
  }

  Future<void> saveOrder(List<City> cities) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setStringList(_savedKey, cities.map((c) => c.id).toList());
  }
}
