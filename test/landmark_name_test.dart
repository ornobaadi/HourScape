import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/data/cities/catalog_format.dart';
import 'package:hourscape/engine/scene_catalog.dart';

/// The placard names a monument only for bespoke landmarks (their scene
/// lists its cities); archetype towns have no name to show.
void main() {
  final catalog = SceneCatalog.fromJson(
    jsonDecode(File('assets/catalog/scenes.json').readAsStringSync()) as Map<String, dynamic>,
  );
  final places = {for (final c in parseCatalog(File('assets/catalog/cities.json').readAsStringSync())) c.id: c};

  test('at least 100 landmarks, every one with a name', () {
    final raw = jsonDecode(File('assets/catalog/scenes.json').readAsStringSync()) as Map<String, dynamic>;
    final landmarks = (raw['landmarks'] as List).cast<Map<String, dynamic>>();
    expect(landmarks.length, greaterThanOrEqualTo(100));
    for (final l in landmarks) {
      expect((l['title'] as String).trim(), isNotEmpty, reason: l['id'] as String);
    }
  });

  test('new landmark cities resolve to their monuments', () {
    const expected = {
      'narayanganj-bd': 'Chashara Square',
      'dinajpur-bd': 'Kantajew Temple',
      'islamabad-pk': 'Faisal Mosque',
      'abu-dhabi-ae': 'Sheikh Zayed Grand Mosque',
      'casablanca-ma': 'Hassan II Mosque',
      'milan-it': 'Milan Cathedral',
      'brussels-be': 'Atomium',
      'munich-de': 'Frauenkirche',
      'chennai-in': 'Kapaleeshwarar Temple',
      'copenhagen-dk': 'Nyhavn',
      'montreal-ca': 'Biosphère',
      'kuwait-city-kw': 'Kuwait Towers',
    };
    expected.forEach((id, title) {
      final asset = catalog.resolve(places[id]!);
      expect(asset?.title, title, reason: id);
      expect(asset!.cityIds, contains(id));
    });
  });

  test('a town without a monument has no landmark of its own to name', () {
    final madurai = places['madurai-in']!;
    expect(catalog.ownLandmark(madurai), isNull);
    // It borrows India's national scene, which doesn't list it.
    expect(catalog.resolve(madurai)!.cityIds, isNot(contains('madurai-in')));
  });
}
