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
    // load + decode here rather than loadString: past 50 KB loadString decodes
    // on a background isolate, which a widget test's fake clock never finishes.
    final bytes = await rootBundle.load('assets/catalog/scenes.json');
    final raw = utf8.decode(bytes.buffer.asUint8List(bytes.offsetInBytes, bytes.lengthInBytes));
    return _cached = SceneCatalog.fromJson(jsonDecode(raw) as Map<String, dynamic>);
  }
}

/// Decodes and caches landmark layers, one lighting key at a time.
///
/// Layers are decoded at screen width (see [displayWidth]), so only the layers the current
/// frame actually blends (at most two) are decoded, and the cache keeps at
/// most [maxLayers] of them (least recently used goes first). Bundled assets
/// load from the bundle; remote scenes are downloaded once into app support
/// storage. A failed load is dropped from the cache so the next view retries.
class SceneAssets {
  SceneAssets._();
  static final instance = SceneAssets._();

  /// The visible place's four layers while time-travelling, plus the
  /// neighbours' blended pairs.
  static const maxLayers = 10;

  // Insertion order = recency (re-inserted on every hit).
  final _cache = <String, Future<ui.Image>>{};

  /// Loads [keys] of [asset] (default: every key the asset has).
  Future<SceneImages> load(SceneAsset asset, {Iterable<LightKey>? keys}) async {
    final wanted = (keys ?? asset.files.keys).where(asset.files.containsKey).toList();
    // All layers decode at once (the engine decodes off the UI thread), so
    // four layers cost about as long as one rather than four in a row.
    final images = await Future.wait([for (final key in wanted) _layer(asset, key)]);
    final layers = <LightKey, ui.Image>{for (var i = 0; i < wanted.length; i++) wanted[i]: images[i]};
    return SceneImages(
      layers,
      heightFraction: asset.heightFraction,
      bounds: asset.bounds,
      landmark: asset.cityIds.isNotEmpty && asset.title.isNotEmpty ? asset.title : null,
    );
  }

  /// Starts decoding every layer of the landmark [id] without waiting, so a
  /// screen that shows it later finds the layers ready (onboarding's Paris
  /// starts at app launch). Failures are ignored; the screen retries.
  static void preload(String id) {
    () async {
      final catalog = await SceneCatalogLoader.load();
      final asset = catalog.landmarks.where((l) => l.id == id).firstOrNull;
      if (asset != null) await instance.load(asset);
    }().catchError((Object _) {});
  }

  void evict(String id) => _cache.removeWhere((k, _) => k.startsWith('$id/'));

  Future<ui.Image> _layer(SceneAsset asset, LightKey key) {
    final id = '${asset.id}/${key.name}';
    final hit = _cache.remove(id);
    final future = hit ?? _decode(asset, key);
    _cache[id] = future;
    if (hit == null) {
      future.then<void>(
        (_) {},
        onError: (Object _) {
          if (identical(_cache[id], future)) _cache.remove(id);
        },
      );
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
    return decodeImage(bytes, maxWidth: displayWidth);
  }

  /// Layers are rendered at 1440 px wide (2x) so they stay sharp on large
  /// phones; decode them no wider than the screen needs (the portrait layout
  /// draws them at 1.1x the screen width) to keep memory in check.
  static int get displayWidth {
    final views = ui.PlatformDispatcher.instance.views;
    if (views.isEmpty) return 1440;
    final size = views.first.physicalSize;
    final short = size.shortestSide;
    if (short <= 0) return 1440;
    return (short * 1.1).round().clamp(480, 1440);
  }

  Future<Uint8List> _remoteBytes(SceneAsset asset, LightKey key) async {
    final file = await _cacheFile(asset, key);
    if (await file.exists()) return file.readAsBytes();
    return _download(asset, key, file);
  }

  /// Downloads every layer of a remote [asset] to the phone (no decoding),
  /// so the scene is there offline later. Safe to call repeatedly; returns
  /// false if any layer could not be fetched.
  Future<bool> prefetch(SceneAsset asset) async {
    if (!asset.isRemote) return true;
    var ok = true;
    for (final key in asset.files.keys) {
      final file = await _cacheFile(asset, key);
      if (await file.exists()) continue;
      try {
        await _download(asset, key, file);
      } catch (_) {
        ok = false;
      }
    }
    return ok;
  }

  /// The folder downloaded landmark layers are kept in.
  static Future<Directory> downloadsDir() async =>
      Directory('${(await getApplicationSupportDirectory()).path}/scenes');

  /// Size of every downloaded layer, in bytes (developer options).
  Future<int> downloadedBytes() async {
    final dir = await downloadsDir();
    if (!await dir.exists()) return 0;
    var total = 0;
    await for (final f in dir.list(recursive: true)) {
      if (f is File) total += await f.length();
    }
    return total;
  }

  /// Deletes every downloaded layer and empties the decode cache, so remote
  /// scenes fall back to their stand-ins until they download again
  /// (developer options: test offline and first-download behaviour).
  Future<void> clearDownloads() async {
    _cache.clear();
    final dir = await downloadsDir();
    if (await dir.exists()) await dir.delete(recursive: true);
  }

  Future<File> _cacheFile(SceneAsset asset, LightKey key) async {
    final dir = await getApplicationSupportDirectory();
    // A re-rendered scene (rev 2+) caches beside the old copy, so it downloads again.
    final rev = asset.rev > 1 ? 'r${asset.rev}/' : '';
    return File('${dir.path}/scenes/${asset.id}/$rev${asset.files[key]}');
  }

  /// Tries the main host, then each mirror. Writes to a temp file first so
  /// a dropped connection never leaves a half file in the cache.
  Future<Uint8List> _download(SceneAsset asset, LightKey key, File file) async {
    Object? last;
    for (final base in [asset.basePath, ...asset.mirrors]) {
      try {
        final res = await http.get(Uri.parse('$base/${asset.files[key]}')).timeout(const Duration(seconds: 30));
        if (res.statusCode != 200 || res.bodyBytes.length < 1024) {
          last = HttpException('scene ${asset.id}/${key.name}: HTTP ${res.statusCode}');
          continue;
        }
        await file.parent.create(recursive: true);
        final tmp = File('${file.path}.part');
        await tmp.writeAsBytes(res.bodyBytes, flush: true);
        await tmp.rename(file.path);
        return res.bodyBytes;
      } catch (e) {
        last = e;
      }
    }
    throw last ?? HttpException('scene ${asset.id}/${key.name}: no host');
  }
}

/// Decodes [bytes]; if [maxWidth] is given and the image is wider, it is
/// downscaled during decode (aspect ratio kept), which is sharper and far
/// cheaper than scaling a full-size image at paint time.
Future<ui.Image> decodeImage(Uint8List bytes, {int? maxWidth}) async {
  if (maxWidth != null) {
    final buffer = await ui.ImmutableBuffer.fromUint8List(bytes);
    final descriptor = await ui.ImageDescriptor.encoded(buffer);
    final w = descriptor.width;
    final codec = await descriptor.instantiateCodec(targetWidth: w > maxWidth ? maxWidth : null);
    final frame = await codec.getNextFrame();
    codec.dispose();
    descriptor.dispose();
    buffer.dispose();
    return frame.image;
  }
  final codec = await ui.instantiateImageCodec(bytes);
  final frame = await codec.getNextFrame();
  codec.dispose();
  return frame.image;
}
