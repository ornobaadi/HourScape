/// Reads assets/catalog/cities.json. Pure Dart.
///
/// v2 (tools/data/build_cities.py): countries, time zones and regions are
/// stored once and referenced by index, which keeps ~31k places near 2 MB:
///   {"v": 2, "countries": {"BD": "Bangladesh"}, "tz": [...], "admin": [...],
///    "cities": [[id, name, cc, lat, lon, tzIndex, pop, adminIndex or -1]]}
/// v1 (a list of City.toJson objects) is still accepted.
library;

import 'dart:convert';

import '../models/city.dart';

List<City> parseCatalog(String raw) {
  final data = jsonDecode(raw);
  if (data is List) {
    return data.cast<Map<String, dynamic>>().map(City.fromJson).toList();
  }
  final j = data as Map<String, dynamic>;
  final countries = (j['countries'] as Map).cast<String, String>();
  final tz = (j['tz'] as List).cast<String>();
  final admin = (j['admin'] as List).cast<String>();
  return [
    for (final c in (j['cities'] as List).cast<List<dynamic>>())
      City(
        id: c[0] as String,
        name: c[1] as String,
        countryCode: c[2] as String,
        country: countries[c[2]] ?? c[2] as String,
        lat: (c[3] as num).toDouble(),
        lon: (c[4] as num).toDouble(),
        timezone: tz[c[5] as int],
        population: (c[6] as num).toInt(),
        admin: (c[7] as int) >= 0 ? admin[c[7] as int] : null,
      ),
  ];
}
