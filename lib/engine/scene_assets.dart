import 'dart:convert';
import 'dart:io';
import 'dart:ui' as ui;

import 'package:flutter/services.dart';
import 'package:http/http.dart' as http;
import 'package:path_provider/path_provider.dart';

import 'scene_catalog.dart';
import 'scene_frame.dart';
import 'scene_renderer.dart';

/// Loads the bundled catalog (later: fetch a newer one from the CDN and
/// prefer it when its `version` is higher — see docs/architecture.md).
class SceneCatalogLoader {
  static SceneCatalog? _cached;

  static Future<SceneCatalog> load() async {
    if (_cached != null) return _cached!;
    final raw = await rootBundle.loadString('assets/catalog/scenes.json');
    return _cached = SceneCatalog.fromJson(jsonDecode(raw) as Map<String, dynamic>);
  }
}

/// Decodes and caches landmark layers, one lighting key at a time.
///
/// A 720×900 layer is ~2.6 MB once decoded, so only the layers the current
/// frame actually blends (at most two) are decoded, and the cache keeps at
/// most [maxLayers] of them (least recently used goes first). Bundled assets
/// load from the bundle; remote scenes are downloaded once into app support
/// storage. A failed load is dropped from the cache so the next view retries.
class SceneAssets {
  SceneAssets._();
  static final instance = SceneAssets._();

  /// About three places' worth of blended layers.
  static const maxLayers = 6;

  // Insertion order = recency (re-inserted on every hit).
  final _cache = <String, Future<ui.Image>>{};

  /// Loads [keys] of [asset] (default: every key the asset has).
  Future<SceneImages> load(SceneAsset asset, {Iterable<LightKey>? keys}) async {
    final wanted = (keys ?? asset.files.keys).where(asset.files.containsKey);
    final layers = <LightKey, ui.Image>{};
    for (final key in wanted) {
      layers[key] = await _layer(asset, key);
    }
    return SceneImages(layers, heightFraction: asset.heightFraction);
  }

  void evict(String id) => _cache.removeWhere((k, _) => k.startsWith('$id/'));

  Future<ui.Image> _layer(SceneAsset asset, LightKey key) {
    final id = '${asset.id}/${key.name}';
    final hit = _cache.remove(id);
    final future = hit ?? _decode(asset, key);
    _cache[id] = future;
    if (hit == null) {
      future.then<void>((_) {}, onError: (Object _) {
        if (identical(_cache[id], future)) _cache.remove(id);
      });
    }
    while (_cache.length > maxLayers) {
      _cache.remove(_cache.keys.first);
    }
    return future;
  }

  Future<ui.Image> _decode(SceneAsset asset, LightKey key) async {
    final bytes = asset.isRemote
        ? await _remoteBytes(asset, key)
        : (await rootBundle.load(asset.pathFor(key))).buffer.asUint8List();
    return decodeImage(bytes);
  }

  Future<Uint8List> _remoteBytes(SceneAsset asset, LightKey key) async {
    final dir = await getApplicationSupportDirectory();
    final file = File('${dir.path}/scenes/${asset.id}/${asset.files[key]}');
    if (await file.exists()) return file.readAsBytes();
    final res = await http.get(Uri.parse(asset.pathFor(key)));
    if (res.statusCode != 200) {
      throw HttpException('scene ${asset.id}/${key.name}: HTTP ${res.statusCode}');
    }
    await file.parent.create(recursive: true);
    await file.writeAsBytes(res.bodyBytes, flush: true);
    return res.bodyBytes;
  }
}

Future<ui.Image> decodeImage(Uint8List bytes) async {
  final codec = await ui.instantiateImageCodec(bytes);
  final frame = await codec.getNextFrame();
  codec.dispose();
  return frame.image;
}
