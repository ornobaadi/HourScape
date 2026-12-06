/// Which artwork to show for which city. Parsed from assets/catalog/scenes.json
/// (bundled) and later from a remote copy on the CDN. Pure Dart.
library;

import '../data/models/city.dart';
import 'scene_frame.dart';

class SceneAsset {
  final String id;
  final String title; // e.g. "Central Shaheed Minar"
  final String basePath; // "assets/scenes/dhaka" or "https://cdn…/scenes/dhaka"

  /// Mirrors of [basePath] tried in order when a download fails (remote
  /// scenes only).
  final List<String> mirrors;

  /// The bundled folder; row thumbnails are always bundled here, even for
  /// scenes whose layers download on demand.
  final String localPath;
  final Map<LightKey, String> files; // LightKey -> file name
  final List<String> cityIds; // bespoke scenes list their cities

  /// ISO country code this landmark stands in for: every place in that
  /// country without a scene of its own shows it (usually the capital's
  /// monument). Null for most landmarks.
  final String? nationalOf;
  final Map<String, dynamic> match; // archetypes: matching rules
  final double heightFraction; // how much of the screen height the art covers

  /// The landmark's opaque area within each layer, 0..1 as [left, top,
  /// right, bottom] (from tools/blender/make_thumbs.py). Widgets fit this
  /// rather than the padded render.
  final List<double> bounds;

  /// Bumped when a downloadable scene is re-rendered, so phones fetch the
  /// new layers instead of keeping their cached copy.
  final int rev;

  const SceneAsset({
    required this.id,
    required this.title,
    required this.basePath,
    required this.files,
    this.mirrors = const [],
    String? localPath,
    this.cityIds = const [],
    this.nationalOf,
    this.match = const {},
    this.heightFraction = 0.72,
    this.bounds = const [0, 0, 1, 1],
    this.rev = 1,
  }) : localPath = localPath ?? basePath;

  bool get isRemote => basePath.startsWith('http');

  String pathFor(LightKey key) => '$basePath/${files[key]}';

  /// [remoteRoots]: where scenes marked `"bundled": false` download from,
  /// first choice first (P1-08: only ~10 landmarks ship in the app).
  factory SceneAsset.fromJson(Map<String, dynamic> j, {required String root, List<String> remoteRoots = const []}) {
    final files = <LightKey, String>{};
    final raw = (j['files'] as Map).cast<String, dynamic>();
    for (final k in LightKey.values) {
      final f = raw[k.name];
      if (f is String) files[k] = f;
    }
    final path = j['path'] as String;
    final remote = j['bundled'] == false && remoteRoots.isNotEmpty;
    return SceneAsset(
      id: j['id'] as String,
      title: j['title'] as String? ?? '',
      basePath: remote ? '${remoteRoots.first}/$path' : '$root/$path',
      mirrors: remote ? [for (final r in remoteRoots.skip(1)) '$r/$path'] : const [],
      localPath: '$root/$path',
      files: files,
      cityIds: ((j['cities'] as List?) ?? const []).cast<String>(),
      nationalOf: (j['nationalOf'] as String?)?.toUpperCase(),
      match: ((j['match'] as Map?) ?? const {}).cast<String, dynamic>(),
      heightFraction: (j['heightFraction'] as num?)?.toDouble() ?? 0.72,
      bounds: _bounds(j['bounds']),
      rev: (j['rev'] as num?)?.toInt() ?? 1,
    );
  }

  static List<double> _bounds(Object? raw) {
    if (raw is! List || raw.length != 4) return const [0, 0, 1, 1];
    final b = [for (final v in raw) (v as num).toDouble().clamp(0.0, 1.0)];
    if (b[2] - b[0] < 0.05 || b[3] - b[1] < 0.05) return const [0, 0, 1, 1];
    return b;
  }
}

class SceneCatalog {
  final int version;
  final List<SceneAsset> landmarks;
  final List<SceneAsset> archetypes;

  const SceneCatalog({required this.version, required this.landmarks, required this.archetypes});

  factory SceneCatalog.fromJson(Map<String, dynamic> j) {
    final root = j['root'] as String? ?? 'assets/scenes';
    final remoteRoots = ((j['remoteRoots'] as List?) ?? const []).cast<String>();
    List<SceneAsset> parse(String key) => ((j[key] as List?) ?? const [])
        .map((e) => SceneAsset.fromJson((e as Map).cast<String, dynamic>(), root: root, remoteRoots: remoteRoots))
        .where((s) => s.files.length == LightKey.values.length)
        .toList();
    return SceneCatalog(
      version: (j['version'] as num?)?.toInt() ?? 1,
      landmarks: parse('landmarks'),
      archetypes: parse('archetypes'),
    );
  }

  /// The place's own landmark → its country's landmark (the capital's
  /// monument, see [SceneAsset.nationalOf]) → null (draw the procedural
  /// skyline). Every country in the catalogue has a national scene, so the
  /// generic archetypes are not part of this order: they only stand in while
  /// a downloadable landmark isn't on the phone yet ([resolveArchetype]).
  SceneAsset? resolve(City city) => ownLandmark(city) ?? nationalLandmark(city);

  /// The landmark made for [city] itself, if any. Only these get the
  /// monument's name on the placard and rank first in search.
  SceneAsset? ownLandmark(City city) {
    for (final s in landmarks) {
      if (s.cityIds.contains(city.id)) return s;
    }
    return null;
  }

  /// The landmark standing in for [city]'s whole country, if any.
  SceneAsset? nationalLandmark(City city) {
    final cc = city.countryCode.toUpperCase();
    for (final s in landmarks) {
      if (s.nationalOf == cc) return s;
    }
    return null;
  }

  /// The best generic scene for [city], ignoring landmarks. Archetypes are
  /// always bundled; they are used only as the stand-in while a
  /// downloadable landmark is downloading or the phone is offline.
  SceneAsset? resolveArchetype(City city) {
    SceneAsset? best;
    var bestScore = 0;
    for (final a in archetypes) {
      final score = _score(a.match, city);
      if (score > bestScore) {
        best = a;
        bestScore = score;
      }
    }
    return best;
  }

  /// How well archetype rules [m] fit [c]: 0 = no match, higher = better
  /// (a country list +4, a climate band +2, each population bound +1).
  /// `{"anyOf": [rules, ...]}` scores the best of several rule sets.
  static int _score(Map<String, dynamic> m, City c) {
    final any = m['anyOf'];
    if (any is List) {
      var best = 0;
      for (final r in any) {
        final s = _score((r as Map).cast<String, dynamic>(), c);
        if (s > best) best = s;
      }
      return best;
    }
    var score = 1;
    final climates = (m['climate'] as List?)?.cast<String>();
    if (climates != null) {
      if (!climates.contains(c.climateBand)) return 0;
      score += 2;
    }
    final countries = (m['countries'] as List?)?.cast<String>();
    if (countries != null) {
      if (!countries.contains(c.countryCode)) return 0;
      score += 4;
    }
    final minPop = (m['minPopulation'] as num?)?.toInt();
    if (minPop != null) {
      if (c.population < minPop) return 0;
      score += 1;
    }
    final maxPop = (m['maxPopulation'] as num?)?.toInt();
    if (maxPop != null) {
      if (c.population > maxPop) return 0;
      score += 1;
    }
    return score;
  }
}
