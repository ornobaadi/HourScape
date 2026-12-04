import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/data/cities/catalog_format.dart';
import 'package:hourscape/data/cities/place_index.dart';
import 'package:timezone/timezone.dart' as tz;

import 'helpers.dart';

/// The bundled place catalogue (P1-04): ~31k GeoNames places, compact v2
/// format. Every place must work offline: its time zone has to exist in the
/// bundled tz database (Europe/Amsterdam once didn't, and rows drew as grey
/// boxes), and every scene must point at places that exist.
void main() {
  final file = File('assets/catalog/cities.json');
  final cities = parseCatalog(file.readAsStringSync());
  final ids = cities.map((c) => c.id).toSet();
  final scenes = jsonDecode(File('assets/catalog/scenes.json').readAsStringSync()) as Map<String, dynamic>;
  final landmarks = (scenes['landmarks'] as List).cast<Map<String, dynamic>>();

  test('full catalogue within the size budget', () {
    expect(cities.length, greaterThan(25000));
    expect(file.lengthSync(), lessThan(3 * 1024 * 1024));
  });

  test('every catalogue time zone resolves', () {
    initTimeZones();
    final missing = <String>{};
    for (final c in cities) {
      try {
        tz.getLocation(c.timezone);
      } catch (_) {
        missing.add(c.timezone);
      }
    }
    expect(missing, isEmpty);
  });

  test('catalogue ids are unique', () {
    expect(ids.length, cities.length);
  });

  test('the original places keep their ids and names', () {
    final byId = {for (final c in cities) c.id: c};
    expect(byId['new-york-us']?.name, 'New York');
    expect(byId['st-petersburg-ru']?.countryCode, 'RU');
    for (final id in ['dhaka-bd', 'sylhet-bd', 'chattogram-bd', 'amsterdam-nl', 'london-gb', 'tokyo-jp']) {
      expect(byId.containsKey(id), isTrue, reason: id);
    }
  });

  test('every scene city id exists in the catalogue', () {
    final unknown = [
      for (final l in landmarks)
        for (final id in (l['cities'] as List).cast<String>())
          if (!ids.contains(id)) '${l['id']} → $id',
    ];
    expect(unknown, isEmpty);
  });

  test('search finds small towns, fast', () {
    final index = PlaceIndex(cities);
    final sw = Stopwatch()..start();
    final hits = index.search('srimangal');
    sw.stop();
    expect(hits.map((c) => c.countryCode), contains('BD'));
    expect(index.search('zurich').first.name, 'Zürich'); // accent-insensitive
    expect(sw.elapsedMilliseconds, lessThan(100));
  });

  test('every landmark has day and night thumbnails', () {
    final missing = [
      for (final l in landmarks)
        for (final k in ['day', 'night'])
          if (!File('assets/scenes/${l['path']}/thumb_$k.webp').existsSync()) '${l['id']} $k',
    ];
    expect(missing, isEmpty);
  });
}
