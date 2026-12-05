import 'dart:io';
import 'dart:ui' show DartPluginRegistrant;

import 'package:flutter/widgets.dart';
import 'package:home_widget/home_widget.dart';
import 'package:path_provider/path_provider.dart';
import 'package:timezone/data/latest_all.dart' as tzdata;
import 'package:workmanager/workmanager.dart';

import '../core/time/city_time.dart';
import '../core/time/time_format.dart';
import '../data/cities/city_repository.dart';
import '../data/models/city.dart';
import '../data/models/settings.dart';
import '../data/models/weather.dart';
import '../data/settings/settings_repository.dart';
import '../data/weather/weather_repository.dart';
import '../engine/scene_assets.dart';
import '../engine/scene_catalog.dart';
import '../engine/scene_frame.dart';
import '../engine/scene_look.dart';
import '../engine/scene_renderer.dart';
import 'widget_plan.dart';

/// Runs in a background isolate (WorkManager). Must be top-level.
@pragma('vm:entry-point')
void widgetCallbackDispatcher() {
  Workmanager().executeTask((task, input) async {
    WidgetsFlutterBinding.ensureInitialized();
    DartPluginRegistrant.ensureInitialized();
    tzdata.initializeTimeZones();
    await WidgetSync.updateAll();
    return true;
  });
}

/// Runs when a widget is resized (the provider sends a home_widget
/// background intent) to render pictures for its new shape. Must be
/// top-level.
@pragma('vm:entry-point')
Future<void> widgetResizeCallback(Uri? uri) async {
  tzdata.initializeTimeZones();
  await WidgetSync.updateAll();
}

/// Pushes the current scenes into the Android home-screen widgets.
///
/// The time itself is a native TextClock inside each widget, so it ticks every
/// minute for free. We only re-render the pictures: on app open/resume, when
/// the places change and every ~30 min in the background (WorkManager's
/// minimum is 15 min).
///
/// Shared-preference keys read by `platform/android/kotlin/*.kt`:
/// - `widget_choice_<widgetId>`: the place the user picked for that widget
///   (written by the picker, P2-04).
/// - `wc_<widgetId>`: the place that widget shows now (the choice, or the
///   first place). `default_city`: for widgets we haven't seen yet.
/// - `large_cities`: comma-separated place ids for the 4×4 widget (P2-05).
/// - `w_<placeId>_<field>`: name, tz, subtitle, spoken, light, band_light,
///   scene (4×2), scene_small (2×2), band (one 4×4 row).
/// - `wsize_<widgetId>`: its size in dp, "w,h" (written by the provider);
///   `wimg_<widgetId>` / `wimg_shape_<widgetId>`: a picture made for that
///   shape, with a much bigger landmark than the crop-safe fallbacks.
class WidgetSync {
  WidgetSync._();

  /// Kotlin classes in `android/app/src/main/kotlin/com/ornobaadi/hourscape/`
  /// (sources in `platform/android/kotlin/`).
  static const androidName = 'CityWidgetProvider';
  static const androidSmallName = 'CityWidgetSmallProvider';
  static const androidLargeName = 'CityWidgetLargeProvider';
  static const _task = 'scene-refresh';

  static String choiceKey(int widgetId) => 'widget_choice_$widgetId';

  static Future<void> init() async {
    if (!Platform.isAndroid) return;
    await Workmanager().initialize(widgetCallbackDispatcher);
    await HomeWidget.registerInteractivityCallback(widgetResizeCallback);
    await Workmanager().registerPeriodicTask(_task, _task, frequency: const Duration(minutes: 30));
  }

  static Future<void>? _running;
  static bool _again = false;
  static bool _forceWallpaper = false;

  /// Safe to call often: overlapping calls collapse into one more run.
  /// [wallpaper] renders the live wallpaper picture even if it isn't set yet
  /// (the wallpaper page, before opening Android's preview).
  static Future<void> updateAll({bool wallpaper = false}) {
    if (!Platform.isAndroid) return Future.value();
    if (wallpaper) _forceWallpaper = true;
    if (_running != null) {
      _again = true;
      return _running!;
    }
    Future<void> loop() async {
      do {
        _again = false;
        await _update();
      } while (_again);
      _running = null;
    }

    return _running = loop();
  }

  static Future<List<InstalledWidget>> _installed() async {
    try {
      final out = <InstalledWidget>[];
      for (final w in await HomeWidget.getInstalledWidgets()) {
        final id = w.androidWidgetId, kind = WidgetKind.fromClassName(w.androidClassName);
        if (id == null || kind == null) continue;
        out.add(
          InstalledWidget(
            id,
            kind,
            await HomeWidget.getWidgetData<String>(choiceKey(id)),
            InstalledWidget.parseSize(await HomeWidget.getWidgetData<String>('wsize_$id')),
          ),
        );
      }
      return out;
    } catch (e) {
      debugPrint('WidgetSync: could not list widgets: $e');
      return const [];
    }
  }

  static Future<void> _update() async {
    try {
      final saved = await CityRepository().loadSaved();
      final plan = planWidgets([for (final c in saved) c.id], await _installed());
      if (plan == null) return;
      final byId = {for (final c in saved) c.id: c};
      final settings = await SettingsRepository().load();
      final catalog = await SceneCatalogLoader.load();
      final dir = await getApplicationSupportDirectory();
      final now = DateTime.now().toUtc();

      for (final MapEntry(key: id, value: kinds) in plan.renders.entries) {
        await _renderPlace(byId[id]!, kinds, catalog, settings, dir, now);
      }
      await _renderPictures(plan.pictures, byId, catalog, dir, now);
      for (final MapEntry(key: widgetId, value: city) in plan.cityFor.entries) {
        await HomeWidget.saveWidgetData<String>('wc_$widgetId', city);
      }
      await HomeWidget.saveWidgetData<String>('default_city', plan.defaultCity);
      await HomeWidget.saveWidgetData<String>('large_cities', plan.large.join(','));
      for (final name in [androidName, androidSmallName, androidLargeName]) {
        await HomeWidget.updateWidget(androidName: name);
      }
      await _wallpaper(saved, catalog, dir, now);
    } catch (e, st) {
      debugPrint('WidgetSync failed: $e\n$st');
    }
  }

  /// One picture per widget shape in use (`wimg_<id>`, with its shape in
  /// `wimg_shape_<id>` so the provider only uses it while the widget still
  /// has that shape).
  static Future<void> _renderPictures(
    Map<int, WidgetPicture> pictures,
    Map<String, City> byId,
    SceneCatalog catalog,
    Directory dir,
    DateTime now,
  ) async {
    final paths = <WidgetPicture, String>{};
    final scenes = <String, ({SceneFrame frame, SceneImages? images, WeatherNow? wx})>{};
    for (final pic in pictures.values.toSet()) {
      final city = byId[pic.place];
      if (city == null) continue;
      final scene = scenes[city.id] ??= await _scene(city, catalog, now);
      final png = await renderScenePng(
        scene.frame,
        images: scene.images,
        seedKey: city.id,
        width: pic.width,
        height: pic.height,
        layout: switch (pic.shape) {
          WidgetShape.band => SceneLayout.band,
          WidgetShape.tall => SceneLayout.square,
          WidgetShape.wide => SceneLayout.widget,
        },
        exact: true,
      );
      final file = File('${dir.path}/widget_${pic.name}.png');
      await file.writeAsBytes(png, flush: true);
      paths[pic] = file.path;
    }
    for (final MapEntry(key: id, value: pic) in pictures.entries) {
      final path = paths[pic];
      if (path == null) continue;
      await HomeWidget.saveWidgetData<String>('wimg_$id', path);
      await HomeWidget.saveWidgetData<String>('wimg_shape_$id', pic.shape.name);
    }
  }

  /// Live wallpaper (P3-02) keys: `wallpaper_choice` (place id, else the
  /// first place), `wallpaper_w`/`wallpaper_h` (screen pixels, written by the
  /// app), `wallpaper_active` (written by SceneWallpaperService),
  /// `wallpaper_path` and `wallpaper_stamp` (read by it).
  static Future<void> _wallpaper(List<City> saved, SceneCatalog catalog, Directory dir, DateTime now) async {
    final force = _forceWallpaper;
    _forceWallpaper = false;
    final active = await HomeWidget.getWidgetData<bool>('wallpaper_active') ?? false;
    if (!active && !force) return;
    final choice = await HomeWidget.getWidgetData<String>('wallpaper_choice');
    final city = saved.where((c) => c.id == choice).firstOrNull ?? saved.first;
    final scene = await _scene(city, catalog, now);
    var w = await HomeWidget.getWidgetData<int>('wallpaper_w') ?? 1080;
    var h = await HomeWidget.getWidgetData<int>('wallpaper_h') ?? 2340;
    if (w > 1440) {
      h = (h * 1440 / w).round();
      w = 1440;
    }
    final png = await renderScenePng(
      scene.frame,
      images: scene.images,
      seedKey: city.id,
      width: w,
      height: h,
      layout: SceneLayout.portrait,
      // Room for the lock-screen clock above and the dock below.
      reserveTop: h * 0.3,
      reserveBottom: h * 0.12,
      // The wallpaper service animates rain, snow and lightning itself.
      weather: false,
    );
    final fx = scene.frame.fx;
    await HomeWidget.saveWidgetData<String>(
      'wallpaper_fx',
      '${fx.rain.toStringAsFixed(2)},${fx.snow.toStringAsFixed(2)},${fx.thunder ? 1 : 0},'
      '${scene.frame.hasShootingStars ? 1 : 0}',
    );
    final file = File('${dir.path}/wallpaper.png');
    await file.writeAsBytes(png, flush: true);
    await HomeWidget.saveWidgetData<String>('wallpaper_path', file.path);
    await HomeWidget.saveWidgetData<int>('wallpaper_stamp', now.millisecondsSinceEpoch);
  }

  /// The frame and artwork for [city] now (weather from the cache first).
  static Future<({SceneFrame frame, SceneImages? images, WeatherNow? wx})> _scene(
    City city,
    SceneCatalog catalog,
    DateTime now,
  ) async {
    final wx = await WeatherRepository().get(city);
    final frame = computeFrame(
      utc: now,
      lat: city.lat,
      lon: city.lon,
      fx: wx?.fx ?? WeatherFx.none,
      festival: festivalFor(city, now),
    );
    final asset = catalog.resolve(city);
    SceneImages? images;
    if (asset != null) {
      try {
        images = await SceneAssets.instance.load(asset, keys: frame.weights.keys);
      } catch (_) {
        // A downloadable landmark that isn't on the phone yet: use the
        // bundled generic scene for this refresh.
        final stand = catalog.resolveArchetype(city);
        if (stand != null) images = await SceneAssets.instance.load(stand, keys: frame.weights.keys);
      }
    }
    return (frame: frame, images: images, wx: wx);
  }

  static Future<void> _renderPlace(
    City city,
    Set<WidgetKind> kinds,
    SceneCatalog catalog,
    AppSettings settings,
    Directory dir,
    DateTime now,
  ) async {
    final scene = await _scene(city, catalog, now);
    final frame = scene.frame, images = scene.images, wx = scene.wx;

    final p = 'w_${city.id}_';
    Future<void> render(String field, int w, int h, SceneLayout layout) async {
      final png = await renderScenePng(frame, images: images, seedKey: city.id, width: w, height: h, layout: layout);
      final file = File('${dir.path}/widget_${city.id}_$field.png');
      await file.writeAsBytes(png, flush: true);
      await HomeWidget.saveWidgetData<String>('$p$field', file.path);
    }

    if (kinds.contains(WidgetKind.medium)) await render('scene', 840, 480, SceneLayout.widget);
    if (kinds.contains(WidgetKind.small)) await render('scene_small', 420, 420, SceneLayout.square);
    if (kinds.contains(WidgetKind.large)) await render('band', 840, 210, SceneLayout.band);

    final local = cityTime(city, now);
    final spoken = [
      city.name,
      clockLabel(local.hour, local.minute, use24h: true),
      if (wx != null) '${spokenTemp(wx.temperatureC, settings.tempUnit)}, ${wx.condition.label}',
    ].join(', ');

    await HomeWidget.saveWidgetData<String>('${p}name', city.name);
    await HomeWidget.saveWidgetData<String>('${p}tz', city.timezone);
    await HomeWidget.saveWidgetData<String>(
      '${p}subtitle',
      wx == null ? '' : '${formatTemp(wx.temperatureC, settings.tempUnit)} ${wx.condition.label}',
    );
    await HomeWidget.saveWidgetData<String>('${p}temp', wx == null ? '' : formatTemp(wx.temperatureC, settings.tempUnit));
    await HomeWidget.saveWidgetData<String>('${p}spoken', spoken);
    // The single-place widgets put their text at the top left, over open sky;
    // a band's text is centred vertically.
    await HomeWidget.saveWidgetData<bool>('${p}light', textOn(frame.look.skyAt(0.25)).light);
    await HomeWidget.saveWidgetData<bool>('${p}band_light', textOn(frame.look.skyAt(0.5)).light);
  }
}
