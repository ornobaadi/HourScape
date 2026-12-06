import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import 'core/calendar/festivals.dart';
import 'core/solar/daylight.dart';
import 'core/solar/solar.dart';
import 'core/time/call_window.dart';
import 'core/time/city_time.dart';
import 'data/cities/city_repository.dart';
import 'data/cities/home_guess.dart';
import 'data/models/city.dart';
import 'data/models/reminder.dart';
import 'data/models/settings.dart';
import 'data/models/weather.dart';
import 'data/reminders/reminder_service.dart';
import 'data/settings/settings_repository.dart';
import 'data/weather/weather_repository.dart';
import 'engine/scene_assets.dart';
import 'engine/scene_catalog.dart';
import 'engine/scene_frame.dart';
import 'engine/scene_renderer.dart';
import 'widgets_sync/widget_sync.dart';

// ------------------------------------------------------------------ clocks
/// Ticks every second (clock digits).
final secondProvider = StreamProvider<DateTime>((ref) async* {
  yield DateTime.now();
  yield* Stream.periodic(const Duration(seconds: 1), (_) => DateTime.now());
});

/// Ticks once per minute (scene lighting) — keeps repaints cheap.
final minuteProvider = StreamProvider<DateTime>((ref) async* {
  DateTime trunc(DateTime t) => DateTime(t.year, t.month, t.day, t.hour, t.minute);
  yield trunc(DateTime.now());
  yield* Stream.periodic(const Duration(seconds: 5), (_) => trunc(DateTime.now())).distinct();
});

/// Ticks every 10 minutes (weather refresh; the repository is cache-first).
final weatherTickProvider = StreamProvider<int>((ref) async* {
  yield 0;
  yield* Stream.periodic(const Duration(minutes: 10), (i) => i + 1);
});

// ---------------------------------------------------------------- settings
/// Settings as loaded before the first frame. `main()` overrides this with the
/// stored value so nothing flickers from defaults to the real settings.
final initialSettingsProvider = Provider<AppSettings>((ref) => const AppSettings());

/// The home-screen widget id when the launcher opened the app to choose that
/// widget's place (P2-04); overridden in main().
final widgetConfigureProvider = Provider<int?>((ref) => null);

final settingsRepositoryProvider = Provider<SettingsRepository>((ref) => SettingsRepository());

class SettingsNotifier extends Notifier<AppSettings> {
  @override
  AppSettings build() => ref.watch(initialSettingsProvider);

  Future<void> update(AppSettings Function(AppSettings) change) async {
    state = change(state);
    await ref.read(settingsRepositoryProvider).save(state);
  }
}

final settingsProvider = NotifierProvider<SettingsNotifier, AppSettings>(SettingsNotifier.new);

// ------------------------------------------------------------- time travel
/// Time travel (design.md §6): drag the day bar, or open the ruler, to move
/// from a day back to three days ahead; every scene, clock and weather
/// follows. [open] is the multi-place ruler panel.
class TimeTravel {
  final bool open;
  final Duration offset;
  const TimeTravel({this.open = false, this.offset = Duration.zero});
}

class TimeTravelNotifier extends Notifier<TimeTravel> {
  static const step = Duration(minutes: 15);

  /// How far back and ahead: the hourly weather covers the same range.
  static const past = Duration(hours: 24);
  static const future = Duration(hours: 72);
  static const span = Duration(hours: 96); // past + future

  @override
  TimeTravel build() => const TimeTravel();

  void open() => state = TimeTravel(open: true, offset: state.offset);

  /// Closes the ruler and returns to now.
  void close() => state = const TimeTravel();

  /// Sets the offset, clamped to [past]..[future]: snapped to 15 minutes
  /// (ruler, TalkBack steps) or, with [fine], to the minute (dragging).
  /// Returns true when the value changed.
  bool setOffset(Duration d, {bool fine = false}) {
    final next = fine ? clampOffset(d) : snapOffset(d);
    if (next == state.offset) return false;
    state = TimeTravel(open: state.open, offset: next);
    return true;
  }

  static Duration snapOffset(Duration d) {
    final steps = (d.inSeconds / step.inSeconds).round();
    final clamped = steps.clamp(-past.inMinutes ~/ 15, future.inMinutes ~/ 15);
    return step * clamped;
  }

  static Duration clampOffset(Duration d) {
    final m = (d.inSeconds / 60).round().clamp(-past.inMinutes, future.inMinutes);
    return Duration(minutes: m);
  }
}

final timeTravelProvider = NotifierProvider<TimeTravelNotifier, TimeTravel>(TimeTravelNotifier.new);

/// The place in focus on the home tabs (its index among the saved places):
/// the clock's page, the one Compare centres on, the one the dock's sky dot
/// follows.
class FocusIndexNotifier extends Notifier<int> {
  @override
  int build() => 0;

  void set(int i) => state = i < 0 ? 0 : i;
}

final focusIndexProvider = NotifierProvider<FocusIndexNotifier, int>(FocusIndexNotifier.new);

/// Total shift from the real time: time ruler plus Scene Lab.
final timeOffsetProvider = Provider<Duration>(
  (ref) => ref.watch(timeTravelProvider).offset + ref.watch(sceneLabProvider).offset,
);

// --------------------------------------------------------------- scene lab
/// Debug overrides so you can scrub time and force weather (Phase 0 tool).
class SceneLab {
  final Duration offset;
  final WeatherCondition? weather;

  /// Preview a holiday's decorations on every place (null: the real calendar).
  final Festival? festival;

  /// Every ambient effect on and passing often ([ambientShowcase]).
  final bool showcase;
  const SceneLab({this.offset = Duration.zero, this.weather, this.festival, this.showcase = false});

  SceneLab _with({
    Duration? offset,
    WeatherCondition? Function()? weather,
    Festival? Function()? festival,
    bool? showcase,
  }) => SceneLab(
    offset: offset ?? this.offset,
    weather: weather != null ? weather() : this.weather,
    festival: festival != null ? festival() : this.festival,
    showcase: showcase ?? this.showcase,
  );
}

class SceneLabNotifier extends Notifier<SceneLab> {
  @override
  SceneLab build() => SceneLab(showcase: ambientShowcase);

  void setOffset(Duration d) => state = state._with(offset: d);
  void setWeather(WeatherCondition? w) => state = state._with(weather: () => w);
  void setFestival(Festival? f) => state = state._with(festival: () => f);
  void setShowcase(bool on) {
    ambientShowcase = on;
    state = state._with(showcase: on);
  }

  void reset() {
    ambientShowcase = false;
    state = const SceneLab();
  }
}

final sceneLabProvider = NotifierProvider<SceneLabNotifier, SceneLab>(SceneLabNotifier.new);

// ------------------------------------------------------------------ cities
final cityRepositoryProvider = Provider<CityRepository>((ref) => CityRepository());

/// The phone's IANA time zone (Android), or null off Android or on failure.
final deviceTimeZoneProvider = FutureProvider<String?>((ref) async {
  try {
    return await const MethodChannel('hourscape/device').invokeMethod<String>('timeZone');
  } catch (_) {
    return null;
  }
});

/// Ambient sky life (twinkling stars, shooting stars, birds, planes) may
/// run: not in battery saver. Read at start and again on resume. Tests turn
/// it off, since an always-moving sky never settles.
final ambientMotionProvider = FutureProvider<bool>((ref) async {
  try {
    final saver = await const MethodChannel('hourscape/device').invokeMethod<bool>('powerSave');
    return !(saver ?? false);
  } catch (_) {
    return true;
  }
});

/// First guess at home for onboarding: the biggest place in the phone's time
/// zone, else in its UTC offset. No location permission involved.
final suggestedHomeProvider = FutureProvider<City?>((ref) async {
  final all = await ref.watch(cityRepositoryProvider).all();
  final zone = await ref.watch(deviceTimeZoneProvider.future);
  final now = DateTime.now().toUtc();
  return guessHome(all, timeZone: zone) ??
      // The offset scan converts every place's time: the big ones are enough.
      guessHome(
        all.take(3000),
        offset: DateTime.now().timeZoneOffset,
        offsetOf: (c) => cityTime(c, now).timeZoneOffset,
      );
});

class SavedCitiesNotifier extends AsyncNotifier<List<City>> {
  CityRepository get _repo => ref.read(cityRepositoryProvider);

  @override
  Future<List<City>> build() async {
    final list = await _repo.loadSaved();
    _prefetch(list); // places saved before their landmark moved online
    return list;
  }

  Future<void> add(City c) async {
    await _set([...(await _current()).where((x) => x != c), c]);
    _prefetch([c]);
  }

  /// Adds several places at once, in the order given (the add-place sheet's
  /// multi-select). Places already saved keep their spot.
  Future<void> addAll(List<City> cities) async {
    final current = [...await _current()];
    final fresh = [
      for (final c in cities)
        if (!current.contains(c)) c,
    ];
    if (fresh.isEmpty) return;
    await _set([...current, ...fresh]);
    _prefetch(fresh);
  }

  /// Downloads the landmark layers of [cities] in the background, so their
  /// scenes work offline later (and on the widget). Failures are retried
  /// whenever the scene is next shown.
  void _prefetch(List<City> cities) {
    SceneCatalogLoader.load()
        .then((catalog) async {
          for (final c in cities) {
            final a = catalog.resolve(c);
            if (a != null && a.isRemote) await SceneAssets.instance.prefetch(a);
          }
        })
        .catchError((Object _) {});
  }

  Future<void> remove(City c) async => _set([...(await _current()).where((x) => x != c)]);

  /// Replaces the whole list (onboarding).
  Future<void> replaceAll(List<City> list) async {
    await _set([
      ...{...list},
    ]);
    _prefetch(list);
  }

  /// Puts [c] back at [index] (Undo after removing a place).
  Future<void> insertAt(int index, City c) async {
    final list = [...(await _current()).where((x) => x != c)];
    list.insert(index.clamp(0, list.length), c);
    await _set(list);
  }

  /// [to] is the final index after removal (ReorderableListView.onReorderItem).
  Future<void> reorder(int from, int to) async {
    final list = [...await _current()];
    list.insert(to, list.removeAt(from));
    await _set(list);
  }

  /// The saved list, once the first load has finished.
  Future<List<City>> _current() async {
    try {
      return await future;
    } catch (_) {
      return state.value ?? const <City>[];
    }
  }

  Future<void> _set(List<City> list) async {
    // Let the first load finish before writing: otherwise a slow first read
    // of the saved list (the default places) lands after this write and
    // replaces it, which is how onboarding's picks turned into
    // Dhaka, London and New York.
    try {
      await future;
    } catch (_) {}
    state = AsyncData(list);
    await _repo.saveOrder(list);
    // The widgets' default place and the large widget's four follow the list.
    WidgetSync.updateAll();
  }
}

final savedCitiesProvider = AsyncNotifierProvider<SavedCitiesNotifier, List<City>>(SavedCitiesNotifier.new);

// ----------------------------------------------------------------- weather
final weatherRepositoryProvider = Provider<WeatherRepository>((ref) => WeatherRepository());

final weatherProvider = FutureProvider.family<WeatherNow?, City>((ref, city) {
  ref.watch(weatherTickProvider);
  return ref.read(weatherRepositoryProvider).get(city);
});

/// The weather shown for [city]: live now, or past/forecast values at the
/// time-travel moment (interpolated, so dragging changes it smoothly).
final weatherMomentProvider = Provider.family<WeatherMoment?, City>((ref, city) {
  final wx = ref.watch(weatherProvider(city)).value;
  if (wx == null) return null;
  final offset = ref.watch(timeOffsetProvider);
  if (offset == Duration.zero) {
    return WeatherMoment(temperatureC: wx.temperatureC, condition: wx.condition, fx: wx.fx);
  }
  final minute = ref.watch(minuteProvider).value ?? DateTime.now();
  return wx.at(minute.toUtc().add(offset));
});

// ------------------------------------------------------------------- scene
/// Decoded landmark layers for [city]: only the keys the current frame blends
/// (design.md §10: decode no more than is drawn). Re-runs when the set of
/// keys changes, e.g. night → night+dawn at first light; while it reloads,
/// `.value` keeps the previous layers so the scene never blanks.
final sceneImagesProvider = FutureProvider.family<SceneImages?, City>((ref, city) async {
  // Retries a landmark download that failed earlier; bundled layers come
  // straight from the cache, so this costs nothing for them.
  ref.watch(weatherTickProvider);
  // While time-travelling all four layers are kept, so dragging through
  // dawn or dusk never waits for a decode.
  final travelling = ref.watch(timeTravelProvider.select((t) => t.offset != Duration.zero || t.open));
  final keys = travelling
      ? LightKey.values.map((k) => k.name).join(',')
      : ref.watch(
          sceneFrameProvider(city).select((f) => (f.weights.keys.map((k) => k.name).toList()..sort()).join(',')),
        );
  final catalog = await SceneCatalogLoader.load();
  final asset = catalog.resolve(city);
  if (asset == null) return null;
  final wanted = LightKey.values.where((k) => keys.split(',').contains(k.name));
  if (!asset.isRemote) return SceneAssets.instance.load(asset, keys: wanted);
  // A landmark that downloads on demand (P1-08): until it's on the phone
  // (offline, or still downloading) show the bundled generic scene, and try
  // again on the next weather tick (10 min, watched above).
  try {
    return await SceneAssets.instance.load(asset, keys: wanted);
  } catch (_) {
    final stand = catalog.resolveArchetype(city);
    return stand == null ? null : SceneAssets.instance.load(stand, keys: wanted);
  }
});

/// All four lights of [city]'s scene at once, for views that sweep through
/// the day on their own clock (the onboarding welcome): every layer is ready
/// before the sweep starts, so night never turns into a blank sky.
final sceneAllImagesProvider = FutureProvider.family<SceneImages?, City>((ref, city) async {
  final catalog = await SceneCatalogLoader.load();
  final asset = catalog.resolve(city);
  if (asset == null) return null;
  try {
    return await SceneAssets.instance.load(asset);
  } catch (_) {
    final stand = catalog.resolveArchetype(city);
    return stand == null ? null : SceneAssets.instance.load(stand);
  }
});

/// The landmark that [city] resolves to (its own or its country's), or null when
/// the procedural skyline is drawn. Used for the small row thumbnails.
final sceneAssetProvider = FutureProvider.family<SceneAsset?, City>((ref, city) async {
  final catalog = await SceneCatalogLoader.load();
  return catalog.resolve(city);
});

/// One frame per city per minute (or per Scene Lab change).
final sceneFrameProvider = Provider.family<SceneFrame, City>((ref, city) {
  final minute = ref.watch(minuteProvider).value ?? DateTime.now();
  final offset = ref.watch(timeOffsetProvider);
  final lab = ref.watch(sceneLabProvider);
  final moment = ref.watch(weatherMomentProvider(city));
  final fx = lab.weather != null ? WeatherFx.fromCondition(lab.weather!) : (moment?.fx ?? WeatherFx.none);
  final utc = minute.toUtc().add(offset);
  return computeFrame(utc: utc, lat: city.lat, lon: city.lon, fx: fx, festival: lab.festival ?? festivalFor(city, utc));
});

/// Sunrise, solar noon and sunset for the local day starting at
/// [midnightUtc] in [city]. Keyed by day, so the 2-minute scan runs once per
/// place per day instead of on every clock tick.
final sunEventsProvider = Provider.family<SunEvents, ({City city, DateTime midnightUtc})>(
  (ref, k) => sunEvents(k.midnightUtc, k.city.lat, k.city.lon),
);

/// The time ruler's window around the real current minute: a day back,
/// three days ahead.
final rulerWindowProvider = Provider<({DateTime start, DateTime end})>((ref) {
  final now = (ref.watch(minuteProvider).value ?? DateTime.now()).toUtc();
  return (start: now.subtract(TimeTravelNotifier.past), end: now.add(TimeTravelNotifier.future));
});

/// Places compared by id, in order: a provider key for a list.
class PlaceSet {
  const PlaceSet(this.places);
  final List<City> places;

  @override
  bool operator ==(Object other) =>
      other is PlaceSet &&
      other.places.length == places.length &&
      Iterable.generate(places.length).every((i) => other.places[i] == places[i]);

  @override
  int get hashCode => Object.hashAll(places);
}

/// P2-07: when every place in the set is awake, across the ruler window.
final sharedAwakeProvider = Provider.family<List<Span>, PlaceSet>((ref, set) {
  final w = ref.watch(rulerWindowProvider);
  return sharedAwake(set.places, w.start, w.end);
});

/// Daylight bands for [city] across the ruler window, as 0..1 fractions.
final daylightBandsProvider = Provider.family<List<DaySegment>, City>((ref, city) {
  final w = ref.watch(rulerWindowProvider);
  final days = <({DateTime midnightUtc, SunEvents events})>[];
  var midnight = cityMidnightUtc(city, w.start);
  while (midnight.isBefore(w.end)) {
    days.add((midnightUtc: midnight, events: ref.watch(sunEventsProvider((city: city, midnightUtc: midnight)))));
    // +25 h always lands on the next local day, even across DST changes.
    midnight = cityMidnightUtc(city, midnight.add(const Duration(hours: 25)));
  }
  return daylightSegments(days: days, windowStart: w.start, windowEnd: w.end, lat: city.lat, lon: city.lon);
});

// --------------------------------------------------------------- reminders
/// Reminders in a place's time (P3-06), sorted by place then time.
class RemindersNotifier extends AsyncNotifier<List<Reminder>> {
  ReminderService get _svc => ReminderService.instance;

  @override
  Future<List<Reminder>> build() async {
    final now = DateTime.now().toUtc();
    final loaded = await _svc.load();
    // One-off reminders that already fired show as off.
    final list = [for (final r in loaded) r.isPast(now) && r.enabled ? r.copyWith(enabled: false) : r];
    if (list.any((r) => !loaded.contains(r))) await _svc.save(list);
    // Re-arm on every start: cheap, and survives tz database updates.
    for (final r in list) {
      _svc.schedule(r);
    }
    return _sorted(list);
  }

  static List<Reminder> _sorted(List<Reminder> l) => [...l]
    ..sort((a, b) {
      final c = a.cityName.compareTo(b.cityName);
      return c != 0 ? c : (a.hour * 60 + a.minute).compareTo(b.hour * 60 + b.minute);
    });

  Future<void> _set(List<Reminder> list) async {
    state = AsyncData(_sorted(list));
    await _svc.save(list);
  }

  /// Adds or replaces [r] (by id) and schedules it.
  Future<void> upsert(Reminder r) async {
    await _set([...?state.value?.where((x) => x.id != r.id), r]);
    await _svc.schedule(r);
  }

  Future<void> remove(Reminder r) async {
    await _set([...?state.value?.where((x) => x.id != r.id)]);
    await _svc.cancel(r.id);
  }

  /// Turning a fired one-off back on moves it to the next time it comes round.
  Future<void> setEnabled(Reminder r, bool on) {
    final now = DateTime.now().toUtc();
    final next = !r.daily && on && r.isPast(now) ? nextWallTime(r.timezone, r.hour, r.minute, now) : null;
    return upsert(r.copyWith(enabled: on, onceUtc: next));
  }
}

final remindersProvider = AsyncNotifierProvider<RemindersNotifier, List<Reminder>>(RemindersNotifier.new);
