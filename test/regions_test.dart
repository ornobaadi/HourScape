import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/core/geo/regions.dart';
import 'package:hourscape/data/cities/catalog_format.dart';
import 'package:hourscape/engine/scene_catalog.dart';

/// The Landmarks gallery groups monuments by region: every country in the
/// place index must have one.
void main() {
  final places = parseCatalog(File('assets/catalog/cities.json').readAsStringSync());

  test('every country in the place index has a region', () {
    final missing = {for (final c in places) c.countryCode.toUpperCase()}.where((cc) => regionOf(cc) == null);
    expect(missing, isEmpty);
  });

  test('lookups ignore case and a few spot checks', () {
    expect(regionOf('fr'), WorldRegion.europe);
    expect(regionOf('BD'), WorldRegion.asia);
    expect(regionOf('ae'), WorldRegion.middleEast);
    expect(regionOf('KE'), WorldRegion.africa);
    expect(regionOf('BR'), WorldRegion.americas);
    expect(regionOf('NZ'), WorldRegion.oceania);
    expect(regionOf('ZZ'), isNull);
  });

  test('every region has landmarks to browse', () {
    final catalog = SceneCatalog.fromJson(
      jsonDecode(File('assets/catalog/scenes.json').readAsStringSync()) as Map<String, dynamic>,
    );
    final byId = {for (final c in places) c.id: c};
    final regions = {
      for (final l in catalog.landmarks)
        if (l.cityIds.isNotEmpty && byId[l.cityIds.first] != null) regionOf(byId[l.cityIds.first]!.countryCode),
    };
    expect(regions, containsAll(WorldRegion.values));
  });
}
