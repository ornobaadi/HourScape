import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/data/cities/catalog_format.dart';
import 'package:hourscape/engine/scene_catalog.dart';

/// P1-07: places without a landmark get a sensible generic scene, chosen by
/// the archetype rules in scenes.json (written from CITY["match"] in
/// tools/blender/cities/arch_*.py).
void main() {
  final catalog = SceneCatalog.fromJson(
    jsonDecode(File('assets/catalog/scenes.json').readAsStringSync()) as Map<String, dynamic>,
  );
  final places = {for (final c in parseCatalog(File('assets/catalog/cities.json').readAsStringSync())) c.id: c};

  const expected = {
    'surat-in': 'arch_tropical_city',
    'madurai-in': 'arch_tropical_city',
    'kinshasa-cd': 'arch_tropical_city',
    'houston-us': 'arch_tropical_city',
    'perth-au': 'arch_tropical_city',
    'krakow-pl': 'arch_old_town',
    'lyon-fr': 'arch_old_town',
    'porto-pt': 'arch_old_town',
    'boston-us': 'arch_old_town',
    'denver-us': 'arch_old_town',
    'jeddah-sa': 'arch_desert_town',
    'muscat-om': 'arch_desert_town',
    'amman-jo': 'arch_desert_town',
    'tampa-us': 'arch_coastal_town',
    'puri-in': 'arch_coastal_town',
    'innsbruck-at': 'arch_mountain_town',
    'pokhara-np': 'arch_mountain_town',
    'oslo-no': 'arch_nordic_town',
    'yakutsk-ru': 'arch_nordic_town',
    'anchorage-us': 'arch_nordic_town',
  };

  test('six archetypes are registered', () {
    expect(catalog.archetypes.map((a) => a.id).toSet(), {
      'arch_tropical_city',
      'arch_old_town',
      'arch_desert_town',
      'arch_coastal_town',
      'arch_mountain_town',
      'arch_nordic_town',
    });
  });

  for (final e in expected.entries) {
    test('${e.key} → ${e.value}', () {
      final city = places[e.key];
      expect(city, isNotNull, reason: '${e.key} not in the catalogue');
      // The rules alone: places in a country with a national landmark show
      // that instead (national_fallback_test.dart).
      expect(catalog.resolveArchetype(city!)!.id, e.value);
    });
  }

  test('landmarks still win over archetypes', () {
    expect(catalog.resolve(places['dhaka-bd']!)!.id, 'dhaka');
    expect(catalog.resolve(places['amsterdam-nl']!)!.id, 'amsterdam');
  });

  test('a downloadable landmark has a bundled stand-in for offline use', () {
    final amsterdam = places['amsterdam-nl']!;
    expect(catalog.resolve(amsterdam)!.isRemote, isTrue);
    final stand = catalog.resolveArchetype(amsterdam)!;
    expect(stand.id, 'arch_old_town');
    expect(stand.isRemote, isFalse);
  });

  test('every catalogue place gets a landmark scene (own or national)', () {
    final bare = places.values.where((c) => catalog.resolve(c) == null).map((c) => c.id).take(5).toList();
    expect(bare, isEmpty);
  });

  test('archetypes are never the resolved scene, only a stand-in', () {
    final ids = catalog.archetypes.map((a) => a.id).toSet();
    final hits = places.values.where((c) => ids.contains(catalog.resolve(c)?.id)).map((c) => c.id).take(5);
    expect(hits, isEmpty);
  });
}
