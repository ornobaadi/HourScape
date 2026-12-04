import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/data/cities/catalog_format.dart';
import 'package:hourscape/engine/scene_catalog.dart';
import 'package:hourscape/engine/scene_frame.dart';

/// Guards the bundled landmark art: every scene in scenes.json must have its
/// four layers on disk, be listed in pubspec.yaml (Flutter asset folders are
/// not recursive, so a missing line silently falls back to the procedural
/// skyline), and match at least one place in the bundled catalogue.
void main() {
  final scenes = jsonDecode(File('assets/catalog/scenes.json').readAsStringSync()) as Map<String, dynamic>;
  final catalog = SceneCatalog.fromJson(scenes);
  final pubspec = File('pubspec.yaml').readAsStringSync();
  final cityIds = parseCatalog(File('assets/catalog/cities.json').readAsStringSync()).map((c) => c.id).toSet();

  test('P1-08: at most 10 landmarks ship in the app, the rest download', () {
    expect(catalog.landmarks.where((s) => !s.isRemote).length, lessThanOrEqualTo(10));
    for (final id in ['dhaka', 'london', 'new_york']) {
      // The default places must work offline from the first launch.
      expect(catalog.landmarks.firstWhere((s) => s.id == id).isRemote, isFalse, reason: id);
    }
    expect(catalog.archetypes.where((s) => s.isRemote), isEmpty);
  });

  test('every landmark parses with all four light keys', () {
    final raw = (scenes['landmarks'] as List).length;
    expect(catalog.landmarks.length, raw, reason: 'a landmark is missing a light key in "files"');
    expect(catalog.landmarks.length, greaterThanOrEqualTo(10));
  });

  for (final s in catalog.landmarks) {
    test('${s.id}: layers exist, are listed in pubspec, and match a place', () {
      for (final key in LightKey.values) {
        final f = File('${s.localPath}/${s.files[key]}');
        expect(f.existsSync(), isTrue, reason: '${f.path} missing');
        expect(f.lengthSync(), lessThan(450 * 1024), reason: '${f.path} is over the size budget');
      }
      if (s.isRemote) {
        // Downloads on demand: only the thumbnails ship in the app.
        expect(pubspec.split('\n').map((l) => l.trim()), isNot(contains('- ${s.localPath}/')),
            reason: '${s.id} is remote but its folder is bundled');
        for (final k in ['day', 'night']) {
          expect(pubspec.contains('- ${s.localPath}/thumb_$k.webp'), isTrue, reason: '${s.id}: list thumb_$k in pubspec');
        }
        expect(s.basePath, startsWith('https://raw.githubusercontent.com/'));
        expect(s.mirrors.single, startsWith('https://cdn.jsdelivr.net/'));
      } else {
        expect(pubspec.contains('- ${s.basePath}/'), isTrue, reason: 'add "- ${s.basePath}/" to pubspec.yaml assets');
      }
      expect(s.cityIds.where(cityIds.contains), isNotEmpty,
          reason: '${s.id}: none of ${s.cityIds} is in assets/catalog/cities.json');
    });
  }

  for (final s in catalog.archetypes) {
    test('${s.id} (archetype): layers and thumbnails exist and are listed in pubspec', () {
      for (final key in LightKey.values) {
        final f = File(s.pathFor(key));
        expect(f.existsSync(), isTrue, reason: '${f.path} missing');
        expect(f.lengthSync(), lessThan(450 * 1024), reason: '${f.path} is over the size budget');
      }
      for (final k in ['day', 'night']) {
        expect(File('${s.basePath}/thumb_$k.webp').existsSync(), isTrue, reason: '${s.id} thumb_$k');
      }
      expect(pubspec.contains('- ${s.basePath}/'), isTrue, reason: 'add "- ${s.basePath}/" to pubspec.yaml assets');
    });
  }

  test('no two landmarks claim the same place', () {
    final seen = <String>{};
    for (final s in catalog.landmarks) {
      for (final id in s.cityIds) {
        expect(seen.add(id), isTrue, reason: '$id is claimed twice');
      }
    }
  });
}
