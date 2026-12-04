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
import '../data/models/settings.dart';
import '../data/models/weather.dart';
import '../data/settings/settings_repository.dart';
import '../data/weather/weather_repository.dart';
import '../engine/scene_assets.dart';
import '../engine/scene_frame.dart';
import '../engine/scene_look.dart';
import '../engine/scene_renderer.dart';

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

/// Pushes the current scene into the Android home-screen widgets.
///
/// The time itself is a native TextClock inside each widget, so it ticks every
/// minute for free. We only re-render the pictures: on app open/resume and
/// every ~30 min in the background (WorkManager's minimum is 15 min).
class WidgetSync {
  WidgetSync._();

  /// Kotlin classes in `android/app/src/main/kotlin/com/ornobaadi/hourscape/`
  /// (sources in `platform/android/kotlin/`).
  static const androidName = 'CityWidgetProvider';
  static const androidSmallName = 'CityWidgetSmallProvider';
  static const _task = 'scene-refresh';

  static Future<void> init() async {
    if (!Platform.isAndroid) return;
    await Workmanager().initialize(widgetCallbackDispatcher);
    await Workmanager().registerPeriodicTask(_task, _task, frequency: const Duration(minutes: 30));
  }

  static Future<void> updateAll() async {
    if (!Platform.isAndroid) return;
    try {
      final saved = await CityRepository().loadSaved();
      if (saved.isEmpty) return;
      final city = saved.first; // v1: widgets show the first saved place
      final settings = await SettingsRepository().load();

      final wx = await WeatherRepository().get(city);
      final now = DateTime.now().toUtc();
      final frame = computeFrame(utc: now, lat: city.lat, lon: city.lon, fx: wx?.fx ?? WeatherFx.none);

      final catalog = await SceneCatalogLoader.load();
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

      final dir = await getApplicationSupportDirectory();
      Future<String> render(String name, int w, int h, SceneLayout layout) async {
        final png = await renderScenePng(frame, images: images, seedKey: city.id, width: w, height: h, layout: layout);
        final file = File('${dir.path}/$name');
        await file.writeAsBytes(png, flush: true);
        return file.path;
      }

      final medium = await render('widget_scene.png', 840, 480, SceneLayout.widget);
      final small = await render('widget_scene_small.png', 420, 420, SceneLayout.square);

      final weather = wx == null ? '' : '${formatTemp(wx.temperatureC, settings.tempUnit)} ${wx.condition.label}';
      final local = cityTime(city, now);
      final spoken = [
        city.name,
        clockLabel(local.hour, local.minute, use24h: true),
        if (wx != null) '${spokenTemp(wx.temperatureC, settings.tempUnit)}, ${wx.condition.label}',
        'Opens HourScape',
      ].join(', ');

      await HomeWidget.saveWidgetData<String>('scene_path', medium);
      await HomeWidget.saveWidgetData<String>('scene_small_path', small);
      await HomeWidget.saveWidgetData<String>('city_name', city.name);
      await HomeWidget.saveWidgetData<String>('city_tz', city.timezone);
      await HomeWidget.saveWidgetData<String>('subtitle', weather);
      await HomeWidget.saveWidgetData<String>('spoken', spoken);
      // Both widgets put their text at the top left, over open sky.
      await HomeWidget.saveWidgetData<bool>('light_text', textOn(frame.look.skyAt(0.25)).light);
      await HomeWidget.updateWidget(androidName: androidName);
      await HomeWidget.updateWidget(androidName: androidSmallName);
    } catch (e, st) {
      debugPrint('WidgetSync failed: $e\n$st');
    }
  }
}
