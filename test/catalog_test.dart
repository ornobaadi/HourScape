import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:timezone/timezone.dart' as tz;

import 'helpers.dart';

/// Every place in the bundled catalogue must work offline: its time zone has
/// to exist in the bundled tz database, and every scene must point at a place
/// that exists. A missing zone (Europe/Amsterdam is an alias since tzdata
/// 2022b) made rows throw and draw as grey boxes in release builds.
void main() {
  final cities = (jsonDecode(File('assets/catalog/cities.json').readAsStringSync()) as List)
      .cast<Map<String, dynamic>>();

  test('every catalogue time zone resolves', () {
    initTimeZones();
    final missing = <String>[];
    for (final c in cities) {
      try {
        tz.getLocation(c['tz'] as String);
      } catch (_) {
        missing.add('${c['id']} (${c['tz']})');
      }
    }
    expect(missing, isEmpty);
  });

  test('catalogue ids are unique', () {
    final ids = cities.map((c) => c['id']).toList();
    expect(ids.toSet().length, ids.length);
  });

  test('every scene resolves for at least one catalogue place', () {
    // Scenes also list ids of the full GeoNames catalogue (P1-04), e.g.
    // giza-eg, so only require one match in today's catalogue.
    final ids = cities.map((c) => c['id'] as String).toSet();
    final scenes = jsonDecode(File('assets/catalog/scenes.json').readAsStringSync()) as Map<String, dynamic>;
    final orphans = [
      for (final l in (scenes['landmarks'] as List).cast<Map<String, dynamic>>())
        if (!(l['cities'] as List).cast<String>().any(ids.contains)) l['id'],
    ];
    expect(orphans, isEmpty);
  });

  test('every landmark has day and night thumbnails', () {
    final scenes = jsonDecode(File('assets/catalog/scenes.json').readAsStringSync()) as Map<String, dynamic>;
    final missing = [
      for (final l in (scenes['landmarks'] as List).cast<Map<String, dynamic>>())
        for (final k in ['day', 'night'])
          if (!File('assets/scenes/${l['path']}/thumb_$k.webp').existsSync()) '${l['id']} $k',
    ];
    expect(missing, isEmpty);
  });
}
