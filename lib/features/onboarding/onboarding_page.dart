import 'dart:io';
import 'dart:math' as math;

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:home_widget/home_widget.dart';

import '../../core/time/city_time.dart';
import '../../core/time/time_format.dart';
import '../../data/models/city.dart';
import '../../engine/scene_frame.dart';
import '../../engine/scene_look.dart';
import '../../engine/scene_renderer.dart';
import '../../engine/scene_view.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../../theme/motion.dart';
import '../../widgets_sync/widget_sync.dart';
import '../cities/place_search_sheet.dart';
import '../common/landmark_thumb.dart';
import '../settings/wallpaper_page.dart';

/// First run, in five beats that hand one sky to the next:
///
/// 0. Welcome: a whole day plays over Paris (bundled, so nothing loads) and
///    lands on Paris right now.
/// 1. Home: guessed from the phone's time zone, its scene rises in and its
///    name writes itself; "Pick another place" searches.
/// 2. Your people: landmark tiles lit for their local time; picks fly into a
///    ribbon at the top.
/// 3. Home screen: the widget drops onto a phone; add it, set the live
///    wallpaper, or later.
/// 4. Ready: the chosen skies fan out and fold into the clock.
///
/// Skip works at every step and still saves the guessed home, so the clock
/// is never empty. Finishing sets `onboarded`, and the app swaps to the
/// clock, so Back from the clock never comes back here.
class OnboardingPage extends ConsumerStatefulWidget {
  const OnboardingPage({super.key});

  /// Places people most often keep time with from Bangladesh, then global.
  static const suggestionIds = [
    'london-gb',
    'new-york-us',
    'dubai-ae',
    'tokyo-jp',
    'kolkata-in',
    'toronto-ca',
    'sydney-au',
    'riyadh-sa',
    'singapore-sg',
    'kuala-lumpur-my',
    'doha-qa',
    'paris-fr',
  ];

  /// The welcome scene is always Paris: its layers ship inside the app, so
  /// the first thing anyone sees needs no download, and no wait for the
  /// place catalogue or the time-zone guess.
  static const welcomeCity = City(
    id: 'paris-fr',
    name: 'Paris',
    country: 'France',
    countryCode: 'FR',
    lat: 48.85341,
    lon: 2.3488,
    timezone: 'Europe/Paris',
  );

  @override
  ConsumerState<OnboardingPage> createState() => _OnboardingPageState();
}

class _OnboardingPageState extends ConsumerState<OnboardingPage> {
  int _step = 0;
  City? _home;
  final _others = <City>[];
  List<City> _suggestions = const [];

  @override
  void initState() {
    super.initState();
    _loadSuggestions();
  }

  Future<void> _loadSuggestions() async {
    final repo = ref.read(cityRepositoryProvider);
    final list = <City>[];
    for (final id in OnboardingPage.suggestionIds) {
      final c = await repo.byId(id);
      if (c != null) list.add(c);
    }
    if (mounted) setState(() => _suggestions = list);
  }

  /// The picked home, else the time-zone guess.
  City? get _homeOrGuess => _home ?? ref.read(suggestedHomeProvider).value;

  Future<void> _saveChoices() async {
    var home = _homeOrGuess;
    if (home == null) {
      try {
        home = await ref.read(suggestedHomeProvider.future);
      } catch (_) {}
    }
    if (home != null) {
      final h = home;
      await ref.read(savedCitiesProvider.notifier).replaceAll([h, ..._others.where((c) => c != h)]);
    }
  }

  Future<void> _finish() async {
    await _saveChoices();
    await ref.read(settingsProvider.notifier).update((s) => s.copyWith(onboarded: true));
    WidgetSync.updateAll();
  }

  Future<void> _addWidget() async {
    if (Platform.isAndroid && (await HomeWidget.isRequestPinWidgetSupported() ?? false)) {
      // Make sure the widget has a picture before the launcher shows it.
      await _saveChoices();
      await WidgetSync.updateAll();
      await HomeWidget.requestPinWidget(androidName: WidgetSync.androidName);
    }
    _go(4);
  }

  Future<void> _setWallpaper() async {
    final nav = Navigator.of(context);
    await _finish();
    // The clock replaces this page under the navigator; the wallpaper page
    // opens on top of it.
    nav.push(MaterialPageRoute(builder: (_) => const WallpaperPage()));
  }

  void _go(int step) {
    HapticFeedback.mediumImpact();
    setState(() => _step = step);
  }

  void _back() => setState(() => _step--);

  Future<void> _pickHome() async {
    final picked = await _searchSheet(context, title: 'Where is home?');
    if (picked != null && mounted) {
      HapticFeedback.selectionClick();
      setState(() {
        _home = picked;
        _others.remove(picked);
      });
    }
  }

  void _toggle(City c) {
    final on = _others.contains(c);
    // A firmer tick on the 1st, 3rd and 5th pick.
    if (!on && _others.length.isEven) {
      HapticFeedback.lightImpact();
    } else {
      HapticFeedback.selectionClick();
    }
    setState(() => on ? _others.remove(c) : _others.add(c));
  }

  Future<void> _searchMore() async {
    final picked = await _searchSheet(context, title: 'Add a place');
    final home = _homeOrGuess;
    if (picked != null && picked != home && !_others.contains(picked) && mounted) _toggle(picked);
  }

  @override
  Widget build(BuildContext context) {
    final guess = ref.watch(suggestedHomeProvider).value;
    final home = _home ?? guess;
    final fullBleed = _step <= 1;
    final reduce = MediaQuery.disableAnimationsOf(context);
    return Theme(
      data: AppTheme.dark(),
      child: PopScope(
        canPop: _step == 0,
        onPopInvokedWithResult: (didPop, _) {
          if (!didPop && _step > 0) _back();
        },
        child: Builder(
          builder: (context) {
            final theme = Theme.of(context);
            return Scaffold(
              backgroundColor: AppColors.night,
              extendBodyBehindAppBar: fullBleed,
              appBar: AppBar(
                backgroundColor: fullBleed ? Colors.transparent : AppColors.night,
                surfaceTintColor: Colors.transparent,
                foregroundColor: fullBleed ? AppColors.onDarkSky : AppColors.text,
                systemOverlayStyle: SystemUiOverlayStyle.light,
                leading: _step == 0 || _step == 4
                    ? null
                    : IconButton(onPressed: _back, icon: const Icon(Icons.arrow_back), tooltip: 'Back'),
                automaticallyImplyLeading: false,
                centerTitle: true,
                title: _step >= 1 && _step <= 3
                    ? Text(
                        'Step $_step of 3',
                        style: theme.textTheme.bodyMedium?.copyWith(
                          color: fullBleed ? AppColors.onDarkSky2 : AppColors.muted,
                          fontWeight: FontWeight.w600,
                        ),
                      )
                    : null,
                actions: [
                  if (_step < 4)
                    TextButton(
                      onPressed: _finish,
                      style: TextButton.styleFrom(
                        foregroundColor: fullBleed ? AppColors.onDarkSky2 : AppColors.muted,
                      ),
                      child: const Text('Skip'),
                    ),
                  const SizedBox(width: AppSpace.s),
                ],
              ),
              body: AnimatedSwitcher(
                duration: reduce ? const Duration(milliseconds: 150) : const Duration(milliseconds: 300),
                switchInCurve: AppMotion.emphasized,
                switchOutCurve: Curves.easeIn,
                transitionBuilder: (child, animation) => FadeTransition(
                  opacity: animation,
                  child: reduce
                      ? child
                      : SlideTransition(
                          position: Tween(begin: const Offset(0.06, 0), end: Offset.zero).animate(animation),
                          child: child,
                        ),
                ),
                child: switch (_step) {
                  0 => _WelcomeStep(key: const ValueKey(0), onStart: () => _go(1)),
                  1 => _HomeStep(
                    key: const ValueKey(1),
                    city: home,
                    onConfirm: home == null
                        ? null
                        : () {
                            _home = home;
                            _others.remove(home);
                            _go(2);
                          },
                    onPickAnother: _pickHome,
                  ),
                  2 => _PeopleStep(
                    key: const ValueKey(2),
                    home: home,
                    suggestions: _suggestions.where((c) => c != home).toList(),
                    selected: _others,
                    onToggle: _toggle,
                    onSearch: _searchMore,
                    onContinue: () => _go(3),
                  ),
                  3 => _HomeScreenStep(
                    key: const ValueKey(3),
                    home: home,
                    others: _others,
                    onWidget: _addWidget,
                    onWallpaper: _setWallpaper,
                    onLater: () => _go(4),
                  ),
                  _ => _ReadyStep(
                    key: const ValueKey(4),
                    places: [?home, ..._others.where((c) => c != home)],
                    onOpen: _finish,
                  ),
                },
              ),
            );
          },
        ),
      ),
    );
  }
}

/// A place search in a sheet; returns the picked place.
Future<City?> _searchSheet(BuildContext context, {required String title}) => showModalBottomSheet<City>(
  context: context,
  isScrollControlled: true,
  useSafeArea: true,
  sheetAnimationStyle: AppMotion.sheet,
  builder: (sheet) => Padding(
    padding: EdgeInsets.only(bottom: MediaQuery.viewInsetsOf(sheet).bottom),
    child: SizedBox(
      height: MediaQuery.sizeOf(sheet).height * 0.85,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Padding(
            padding: const EdgeInsets.fromLTRB(20, 0, 20, AppSpace.s),
            child: Text(title, style: Theme.of(sheet).textTheme.headlineSmall),
          ),
          Expanded(
            child: PlaceSearch(markSaved: false, onPick: (c, _) => Navigator.of(sheet).pop(c)),
          ),
        ],
      ),
    ),
  ),
);

// ---------------------------------------------------------------------------
// Motion pieces

/// Plays once after [delay]: words wipe in left to right ([wipe]) or rise
/// and fade ([wipe] false). Replays when its key changes.
class _Reveal extends StatefulWidget {
  const _Reveal({
    super.key,
    required this.child,
    this.delay = Duration.zero,
    this.wipe = false,
    this.duration = const Duration(milliseconds: 520),
  });

  final Widget child;
  final Duration delay;
  final bool wipe;
  final Duration duration;

  @override
  State<_Reveal> createState() => _RevealState();
}

class _RevealState extends State<_Reveal> with SingleTickerProviderStateMixin {
  // The delay is the start of an Interval, not a timer, so the reveal is one
  // animation (tests settle on it) and replays cleanly with its key.
  late final _c = AnimationController(vsync: this, duration: widget.delay + widget.duration);
  late final _t = CurvedAnimation(
    parent: _c,
    curve: Interval(
      widget.delay.inMicroseconds / (widget.delay + widget.duration).inMicroseconds,
      1,
      curve: AppMotion.emphasized,
    ),
  );

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (_c.status != AnimationStatus.dismissed) return;
    if (AppMotion.reduced(context)) {
      _c.value = 1;
    } else {
      _c.forward();
    }
  }

  @override
  void dispose() {
    _t.dispose();
    _c.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => AnimatedBuilder(
    animation: _t,
    child: widget.child,
    builder: (context, child) {
      final v = _t.value;
      if (widget.wipe) {
        return ShaderMask(
          blendMode: BlendMode.dstIn,
          shaderCallback: (r) => LinearGradient(
            colors: const [Colors.white, Colors.transparent],
            stops: [v, math.min(1, v + 0.12)],
          ).createShader(r),
          child: child,
        );
      }
      return Opacity(
        opacity: v.clamp(0.0, 1.0),
        child: Transform.translate(offset: Offset(0, 16 * (1 - v)), child: child),
      );
    },
  );
}

/// The accent pill every step ends on.
class _PrimaryButton extends StatelessWidget {
  const _PrimaryButton({required this.label, required this.onPressed});

  final String label;
  final VoidCallback? onPressed;

  @override
  Widget build(BuildContext context) => Pressable(
    child: FilledButton(
      onPressed: onPressed,
      style: FilledButton.styleFrom(
        minimumSize: const Size.fromHeight(56),
        backgroundColor: AppColors.accent,
        foregroundColor: AppColors.ink,
        shape: const StadiumBorder(),
        textStyle: const TextStyle(fontFamily: AppFonts.text, fontSize: 17, fontWeight: FontWeight.w600),
      ),
      child: Text(label),
    ),
  );
}

class _SecondaryButton extends StatelessWidget {
  const _SecondaryButton({required this.label, required this.onPressed});

  final String label;
  final VoidCallback? onPressed;

  @override
  Widget build(BuildContext context) => Pressable(
    child: OutlinedButton(
      onPressed: onPressed,
      style: OutlinedButton.styleFrom(
        minimumSize: const Size.fromHeight(52),
        foregroundColor: AppColors.onDarkSky,
        backgroundColor: Colors.white.withValues(alpha: 0.08),
        side: BorderSide(color: Colors.white.withValues(alpha: 0.22)),
        shape: const StadiumBorder(),
        textStyle: const TextStyle(fontFamily: AppFonts.text, fontSize: 16, fontWeight: FontWeight.w600),
      ),
      child: Text(label),
    ),
  );
}

/// Dark foot under full-bleed scenes so the words read over any sky.
class _Foot extends StatelessWidget {
  const _Foot();

  @override
  Widget build(BuildContext context) => const IgnorePointer(
    child: DecoratedBox(
      decoration: BoxDecoration(
        gradient: LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          stops: [0.4, 0.75],
          colors: [Color(0x000E1220), Color(0xF00E1220)],
        ),
      ),
    ),
  );
}

String _timeText(BuildContext context, City c, DateTime utc) {
  final t = cityTime(c, utc);
  final use24h = MediaQuery.alwaysUse24HourFormatOf(context);
  final hm = clockLabel(t.hour, t.minute, use24h: use24h);
  return use24h ? hm : '$hm ${amPm(t.hour)}';
}

bool _nightAt(City c, DateTime utc) => computeFrame(utc: utc, lat: c.lat, lon: c.lon).look.night > 0.5;

Color _rgb(Rgb x) => Color.from(alpha: 1, red: x.r, green: x.g, blue: x.b);

// ---------------------------------------------------------------------------
// 0. Welcome

/// A whole day plays over Paris, from this time yesterday to right now, and
/// the clock at the top runs with it.
class _WelcomeStep extends ConsumerStatefulWidget {
  const _WelcomeStep({super.key, required this.onStart});

  final VoidCallback onStart;

  @override
  ConsumerState<_WelcomeStep> createState() => _WelcomeStepState();
}

class _WelcomeStepState extends ConsumerState<_WelcomeStep> with SingleTickerProviderStateMixin {
  late final AnimationController _day = AnimationController(vsync: this, duration: const Duration(milliseconds: 5200));
  static const _sweep = Duration(hours: 24);

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (MediaQuery.disableAnimationsOf(context)) _day.value = 1;
  }

  /// The sweep starts only once every light of the scene is in memory, so
  /// night never flashes to an empty sky while a layer loads.
  void _startSweep() {
    if (_day.isAnimating || _day.value > 0) return;
    WidgetsBinding.instance.addPostFrameCallback((_) {
      if (mounted && !_day.isAnimating && _day.value == 0) _day.forward();
    });
  }

  @override
  void dispose() {
    _day.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    const city = OnboardingPage.welcomeCity;
    final now = (ref.watch(minuteProvider).value ?? DateTime.now()).toUtc();
    final padding = MediaQuery.paddingOf(context);
    final images = ref.watch(sceneAllImagesProvider(city));
    if (images.hasValue || images.hasError) _startSweep();
    return Stack(
      fit: StackFit.expand,
      children: [
        AnimatedBuilder(
          animation: _day,
          builder: (context, _) {
            final t = Curves.easeInOutSine.transform(_day.value);
            final at = now.subtract(_sweep * (1 - t));
            return SceneView(
              frame: computeFrame(utc: at, lat: city.lat, lon: city.lon),
              images: images.value,
              seedKey: city.id,
              reserveTop: padding.top + 150,
              reserveBottom: 300 + padding.bottom,
              loading: !images.hasValue,
              ambient: ref.watch(ambientMotionProvider).value ?? false,
            );
          },
        ),
        const _Foot(),
        // The clock runs with the sweep and lands on Paris right now.
        Positioned(
          top: padding.top + 64,
          left: AppSpace.l,
          right: AppSpace.l,
          child: AnimatedBuilder(
            animation: _day,
            builder: (context, _) {
              final t = Curves.easeInOutSine.transform(_day.value);
              final at = now.subtract(_sweep * (1 - t));
              final done = _day.value >= 1;
              return Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    _timeText(context, city, at),
                    style: const TextStyle(
                      fontFamily: AppFonts.display,
                      fontSize: 52,
                      height: 1,
                      fontWeight: FontWeight.w400,
                      fontFeatures: AppFonts.tabular,
                      color: AppColors.onDarkSky,
                    ),
                  ),
                  const SizedBox(height: AppSpace.s),
                  AnimatedSwitcher(
                    duration: AppMotion.medium,
                    child: Text(
                      done ? 'Paris, right now' : 'Paris, a whole day',
                      key: ValueKey(done),
                      style: theme.textTheme.bodyMedium?.copyWith(
                        color: AppColors.onDarkSky2,
                        fontWeight: FontWeight.w600,
                      ),
                    ),
                  ),
                ],
              );
            },
          ),
        ),
        Positioned(
          left: AppSpace.l,
          right: AppSpace.l,
          bottom: padding.bottom + AppSpace.l,
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              _Reveal(
                delay: const Duration(milliseconds: 0),
                child: Text(
                  'HourScape',
                  style: theme.textTheme.titleMedium?.copyWith(color: AppColors.accent, letterSpacing: 0.4),
                ),
              ),
              const SizedBox(height: AppSpace.s),
              _Reveal(
                wipe: true,
                delay: const Duration(milliseconds: 80),
                duration: const Duration(milliseconds: 700),
                child: Text(
                  'Every place,\nunder its real sky.',
                  style: theme.textTheme.displaySmall?.copyWith(
                    color: AppColors.onDarkSky,
                    height: 1.08,
                    fontWeight: FontWeight.w600,
                  ),
                ),
              ),
              const SizedBox(height: AppSpace.s),
              _Reveal(
                delay: const Duration(milliseconds: 260),
                child: Text(
                  'See the time, the light and the weather where your people are.',
                  style: theme.textTheme.bodyLarge?.copyWith(color: AppColors.onDarkSky2),
                ),
              ),
              const SizedBox(height: AppSpace.l),
              _Reveal(
                delay: const Duration(milliseconds: 0),
                child: _PrimaryButton(label: 'Start', onPressed: widget.onStart),
              ),
            ],
          ),
        ),
      ],
    );
  }
}

// ---------------------------------------------------------------------------
// 1. Home

class _HomeStep extends ConsumerStatefulWidget {
  const _HomeStep({super.key, required this.city, required this.onConfirm, required this.onPickAnother});

  final City? city;
  final VoidCallback? onConfirm;
  final VoidCallback onPickAnother;

  @override
  ConsumerState<_HomeStep> createState() => _HomeStepState();
}

class _HomeStepState extends ConsumerState<_HomeStep> with TickerProviderStateMixin {
  /// Rings that ping out from where the time zone found you (three times).
  late final _ping = AnimationController(vsync: this, duration: const Duration(milliseconds: 1500));

  /// The scene rising into place; replays when home changes.
  late final _land = AnimationController(vsync: this, duration: const Duration(milliseconds: 650));

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (MediaQuery.disableAnimationsOf(context)) {
      _land.value = 1;
    } else if (!_ping.isAnimating && _ping.value == 0) {
      _ping.repeat(count: 2);
      if (widget.city != null) _land.forward();
    }
  }

  @override
  void didUpdateWidget(_HomeStep old) {
    super.didUpdateWidget(old);
    if (old.city != widget.city && widget.city != null && !MediaQuery.disableAnimationsOf(context)) {
      _land.forward(from: 0);
    }
  }

  @override
  void dispose() {
    _ping.dispose();
    _land.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final city = widget.city;
    final now = (ref.watch(minuteProvider).value ?? DateTime.now()).toUtc();
    final padding = MediaQuery.paddingOf(context);
    final images = city == null ? null : ref.watch(sceneImagesProvider(city));
    final asset = city == null ? null : ref.watch(sceneAssetProvider(city)).value;
    final landmark = city != null && asset != null && asset.cityIds.contains(city.id) ? asset.title : null;
    final land = CurvedAnimation(parent: _land, curve: AppMotion.emphasized);
    return Stack(
      fit: StackFit.expand,
      children: [
        if (city == null)
          const ColoredBox(color: AppColors.night)
        else
          AnimatedBuilder(
            animation: land,
            builder: (context, _) => SceneView(
              frame: computeFrame(utc: now, lat: city.lat, lon: city.lon),
              images: images?.value,
              seedKey: city.id,
              reserveTop: padding.top + 120,
              reserveBottom: 330 + padding.bottom,
              loading: !(images?.hasValue ?? false),
              wrapLandmark: (landmark) => Opacity(
                opacity: land.value.clamp(0.0, 1.0),
                child: Transform.translate(
                  offset: Offset(0, 60 * (1 - land.value)),
                  child: Transform.scale(scale: 0.86 + 0.14 * land.value, child: landmark),
                ),
              ),
            ),
          ),
        const _Foot(),
        // Time-zone ping.
        Positioned(
          top: padding.top + 150,
          left: 0,
          right: 0,
          height: 0,
          child: IgnorePointer(
            child: OverflowBox(
              maxHeight: 400,
              maxWidth: 400,
              child: AnimatedBuilder(
                animation: _ping,
                builder: (context, _) => CustomPaint(
                  size: const Size(400, 400),
                  painter: _PingPainter(_ping.isAnimating ? _ping.value : null),
                ),
              ),
            ),
          ),
        ),
        if (city != null)
          Positioned(
            top: padding.top + 64,
            left: AppSpace.l,
            right: AppSpace.l,
            child: Center(
              child: _Reveal(
                key: ValueKey('time${city.id}'),
                delay: const Duration(milliseconds: 0),
                child: Text(
                  '${_timeText(context, city, now)} · ${city.timezone}',
                  style: const TextStyle(
                    fontFamily: AppFonts.display,
                    fontSize: 20,
                    fontWeight: FontWeight.w500,
                    fontFeatures: AppFonts.tabular,
                    color: AppColors.onDarkSky2,
                  ),
                ),
              ),
            ),
          ),
        Positioned(
          left: AppSpace.l,
          right: AppSpace.l,
          bottom: padding.bottom + AppSpace.l,
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.stretch,
            children: [
              _Reveal(
                delay: const Duration(milliseconds: 0),
                child: Text(
                  city == null ? 'Finding your sky' : 'Looks like home is',
                  style: theme.textTheme.bodyLarge?.copyWith(color: AppColors.onDarkSky2),
                ),
              ),
              if (city != null) ...[
                const SizedBox(height: AppSpace.xs),
                _Reveal(
                  key: ValueKey('name${city.id}'),
                  wipe: true,
                  delay: const Duration(milliseconds: 80),
                  duration: const Duration(milliseconds: 600),
                  child: Text(
                    city.name,
                    maxLines: 2,
                    overflow: TextOverflow.ellipsis,
                    style: const TextStyle(
                      fontFamily: AppFonts.display,
                      fontSize: 48,
                      height: 1.02,
                      fontWeight: FontWeight.w600,
                      color: AppColors.onDarkSky,
                    ),
                  ),
                ),
                const SizedBox(height: AppSpace.s),
                _Reveal(
                  key: ValueKey('mark${city.id}$landmark'),
                  wipe: true,
                  delay: const Duration(milliseconds: 280),
                  child: Row(
                    children: [
                      Container(width: 28, height: 1.5, color: AppColors.onDarkSky2),
                      const SizedBox(width: 10),
                      Flexible(
                        child: Text(
                          landmark ?? city.country,
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: const TextStyle(
                            fontFamily: AppFonts.text,
                            fontSize: 13,
                            letterSpacing: 0.3,
                            fontWeight: FontWeight.w600,
                            color: AppColors.onDarkSky2,
                          ),
                        ),
                      ),
                    ],
                  ),
                ),
              ],
              const SizedBox(height: AppSpace.m),
              _Reveal(
                delay: const Duration(milliseconds: 320),
                child: Text(
                  'Guessed from your phone\'s time zone. No location permission needed.',
                  style: theme.textTheme.bodyMedium?.copyWith(color: AppColors.onDarkSky2),
                ),
              ),
              const SizedBox(height: AppSpace.m),
              _Reveal(
                delay: const Duration(milliseconds: 0),
                child: _PrimaryButton(
                  label: city == null ? 'Finding home…' : 'Yes, ${city.name} is home',
                  onPressed: widget.onConfirm,
                ),
              ),
              const SizedBox(height: AppSpace.s),
              _Reveal(
                delay: const Duration(milliseconds: 0),
                child: _SecondaryButton(label: 'Pick another place', onPressed: widget.onPickAnother),
              ),
            ],
          ),
        ),
      ],
    );
  }
}

/// Three rings growing out of a lamplight dot; just the dot once they stop.
class _PingPainter extends CustomPainter {
  _PingPainter(this.t);

  final double? t;

  @override
  void paint(Canvas canvas, Size size) {
    final c = size.center(Offset.zero);
    final t = this.t;
    if (t != null) {
      for (var i = 0; i < 3; i++) {
        final p = (t + i / 3) % 1;
        final e = AppMotion.emphasized.transform(p);
        canvas.drawCircle(
          c,
          10 + 150 * e,
          Paint()
            ..style = PaintingStyle.stroke
            ..strokeWidth = 1.5
            ..color = AppColors.accent.withValues(alpha: 0.7 * (1 - p)),
        );
      }
    }
    canvas.drawCircle(c, 7, Paint()..color = AppColors.accent);
  }

  @override
  bool shouldRepaint(_PingPainter old) => old.t != t;
}

// ---------------------------------------------------------------------------
// 2. Your people

class _PeopleStep extends ConsumerWidget {
  const _PeopleStep({
    super.key,
    required this.home,
    required this.suggestions,
    required this.selected,
    required this.onToggle,
    required this.onSearch,
    required this.onContinue,
  });

  final City? home;
  final List<City> suggestions;
  final List<City> selected;
  final ValueChanged<City> onToggle;
  final VoidCallback onSearch;
  final VoidCallback onContinue;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final theme = Theme.of(context);
    final now = (ref.watch(minuteProvider).value ?? DateTime.now()).toUtc();
    final extra = selected.where((c) => !suggestions.contains(c)).toList();
    final places = [...suggestions, ...extra];
    final n = selected.length;
    final home = this.home;
    return SafeArea(
      top: false,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Padding(
            padding: const EdgeInsets.fromLTRB(AppSpace.l, AppSpace.s, AppSpace.l, 0),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                _Reveal(
                  child: Text(
                    'Where are your people?',
                    style: theme.textTheme.headlineMedium?.copyWith(
                      color: AppColors.onDarkSky,
                      fontWeight: FontWeight.w600,
                    ),
                  ),
                ),
                const SizedBox(height: AppSpace.xs),
                _Reveal(
                  delay: const Duration(milliseconds: 100),
                  child: Text(
                    'Each place is lit as it is right now.',
                    style: theme.textTheme.bodyLarge?.copyWith(color: AppColors.muted),
                  ),
                ),
              ],
            ),
          ),
          const SizedBox(height: AppSpace.m),
          // The ribbon: home, then each pick as it flies in.
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: AppSpace.l),
            child: Container(
              height: 56,
              padding: const EdgeInsets.symmetric(horizontal: 6),
              decoration: const ShapeDecoration(
                color: AppColors.surface,
                shape: StadiumBorder(side: BorderSide(color: AppColors.line)),
              ),
              child: Row(
                children: [
                  Expanded(
                    child: ListView(
                      scrollDirection: Axis.horizontal,
                      padding: const EdgeInsets.symmetric(vertical: 6),
                      children: [
                        if (home != null) _RibbonChip(key: ValueKey('home${home.id}'), city: home, now: now),
                        for (final c in selected) _RibbonChip(key: ValueKey(c.id), city: c, now: now),
                      ],
                    ),
                  ),
                  Padding(
                    padding: const EdgeInsets.only(left: AppSpace.s, right: 12),
                    child: AnimatedSwitcher(
                      duration: AppMotion.fast,
                      child: Text(
                        n == 0 ? 'Home only' : 'Home + $n',
                        key: ValueKey(n),
                        style: theme.textTheme.labelLarge?.copyWith(color: AppColors.muted),
                      ),
                    ),
                  ),
                ],
              ),
            ),
          ),
          Expanded(
            child: GridView.builder(
              padding: const EdgeInsets.fromLTRB(AppSpace.l, AppSpace.m, AppSpace.l, AppSpace.m),
              gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
                crossAxisCount: 3,
                mainAxisSpacing: 10,
                crossAxisSpacing: 10,
                childAspectRatio: 0.82,
              ),
              itemCount: places.length + 1,
              itemBuilder: (context, i) => EntranceMotion(
                delay: Duration(milliseconds: 25 * math.min(i, 9)),
                child: i == places.length
                    ? _PlaceTile.search(onTap: onSearch)
                    : _PlaceTile(
                        city: places[i],
                        now: now,
                        selected: selected.contains(places[i]),
                        onTap: () => onToggle(places[i]),
                      ),
              ),
            ),
          ),
          Padding(
            padding: const EdgeInsets.fromLTRB(AppSpace.l, 0, AppSpace.l, AppSpace.l),
            child: _PrimaryButton(
              label: n == 0 ? 'Just home for now' : 'Continue with $n ${n == 1 ? 'place' : 'places'}',
              onPressed: onContinue,
            ),
          ),
        ],
      ),
    );
  }
}

/// A round landmark in the ribbon; pops in when it arrives.
class _RibbonChip extends StatelessWidget {
  const _RibbonChip({super.key, required this.city, required this.now});

  final City city;
  final DateTime now;

  @override
  Widget build(BuildContext context) => Padding(
    padding: const EdgeInsets.only(right: 6),
    child: TweenAnimationBuilder<double>(
      tween: Tween(begin: MediaQuery.disableAnimationsOf(context) ? 1 : 0, end: 1),
      duration: const Duration(milliseconds: 420),
      curve: AppMotion.emphasized,
      builder: (context, v, child) => Opacity(
        opacity: v.clamp(0.0, 1.0),
        child: Transform.translate(
          offset: Offset(0, 40 * (1 - v)),
          child: Transform.scale(scale: 0.4 + 0.6 * v, child: child),
        ),
      ),
      child: Tooltip(
        message: city.name,
        child: Container(
          width: 44,
          height: 44,
          alignment: Alignment.center,
          decoration: const BoxDecoration(color: AppColors.raised, shape: BoxShape.circle),
          child: LandmarkThumb(city: city, night: _nightAt(city, now), size: 38),
        ),
      ),
    ),
  );
}

/// A landmark tile, lit for its place's time; picked tiles lift, wear the
/// lamplight ring and a check that pops in.
class _PlaceTile extends StatelessWidget {
  const _PlaceTile({required City this.city, required DateTime this.now, required this.selected, required this.onTap});

  const _PlaceTile.search({required this.onTap}) : city = null, now = null, selected = false;

  final City? city;
  final DateTime? now;
  final bool selected;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final city = this.city;
    final now = this.now;
    final label = city?.name ?? 'Another place';
    final night = city != null && now != null && _nightAt(city, now);
    return Semantics(
      button: true,
      selected: selected,
      label: label,
      excludeSemantics: true,
      child: Pressable(
        scale: 0.95,
        child: AnimatedSlide(
          offset: Offset(0, selected ? -0.02 : 0),
          duration: AppMotion.medium,
          curve: AppMotion.emphasized,
          child: AnimatedContainer(
            duration: AppMotion.medium,
            curve: AppMotion.emphasized,
            decoration: BoxDecoration(
              color: selected ? const Color(0xFF1F2440) : (night ? AppColors.surface : const Color(0xFF161B30)),
              borderRadius: BorderRadius.circular(AppRadius.card),
              border: Border.all(color: selected ? AppColors.accent : AppColors.line, width: 1.5),
            ),
            child: Material(
              type: MaterialType.transparency,
              child: InkWell(
                borderRadius: BorderRadius.circular(AppRadius.card),
                onTap: onTap,
                child: Stack(
                  children: [
                    Center(
                      child: Column(
                        mainAxisSize: MainAxisSize.min,
                        children: [
                          if (city != null)
                            LandmarkThumb(city: city, night: night, size: 64)
                          else
                            const SizedBox.square(
                              dimension: 64,
                              child: Icon(Icons.search, size: 28, color: AppColors.muted),
                            ),
                          const SizedBox(height: 4),
                          Padding(
                            padding: const EdgeInsets.symmetric(horizontal: 6),
                            child: Text(
                              label,
                              maxLines: 1,
                              overflow: TextOverflow.ellipsis,
                              style: theme.textTheme.labelLarge?.copyWith(color: AppColors.onDarkSky),
                            ),
                          ),
                          if (city != null && now != null)
                            Text(
                              _timeText(context, city, now),
                              style: const TextStyle(
                                fontFamily: AppFonts.display,
                                fontSize: 13,
                                fontWeight: FontWeight.w500,
                                fontFeatures: AppFonts.tabular,
                                color: AppColors.muted,
                              ),
                            ),
                        ],
                      ),
                    ),
                    Positioned(
                      top: 8,
                      right: 8,
                      child: AnimatedScale(
                        scale: selected ? 1 : 0,
                        duration: const Duration(milliseconds: 420),
                        curve: Curves.easeOutBack,
                        child: Container(
                          width: 22,
                          height: 22,
                          decoration: const BoxDecoration(color: AppColors.accent, shape: BoxShape.circle),
                          child: const Icon(Icons.check, size: 15, color: AppColors.ink),
                        ),
                      ),
                    ),
                  ],
                ),
              ),
            ),
          ),
        ),
      ),
    );
  }
}

// ---------------------------------------------------------------------------
// 3. Home screen

class _HomeScreenStep extends ConsumerStatefulWidget {
  const _HomeScreenStep({
    super.key,
    required this.home,
    required this.others,
    required this.onWidget,
    required this.onWallpaper,
    required this.onLater,
  });

  final City? home;
  final List<City> others;
  final VoidCallback onWidget;
  final VoidCallback onWallpaper;
  final VoidCallback onLater;

  @override
  ConsumerState<_HomeScreenStep> createState() => _HomeScreenStepState();
}

class _HomeScreenStepState extends ConsumerState<_HomeScreenStep> with SingleTickerProviderStateMixin {
  /// Icons fade in, then the widget drops onto the screen and settles.
  late final _c = AnimationController(vsync: this, duration: const Duration(milliseconds: 1000));
  bool _landed = false;

  @override
  void initState() {
    super.initState();
    _c.addListener(() {
      if (!_landed && _c.value > 0.72) {
        _landed = true;
        HapticFeedback.lightImpact();
      }
    });
  }

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (MediaQuery.disableAnimationsOf(context)) {
      _c.value = 1;
    } else if (_c.value == 0 && !_c.isAnimating) {
      _c.forward();
    }
  }

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final home = widget.home;
    final now = (ref.watch(minuteProvider).value ?? DateTime.now()).toUtc();
    final images = home == null ? null : ref.watch(sceneImagesProvider(home));
    final frame = home == null ? null : computeFrame(utc: now, lat: home.lat, lon: home.lon);
    final local = home == null ? null : cityTime(home, now);
    return SafeArea(
      top: false,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Expanded(
            child: Center(
              child: AspectRatio(
                aspectRatio: 250 / 392,
                child: LayoutBuilder(
                  builder: (context, box) {
                    final w = box.maxWidth;
                    return Container(
                      margin: const EdgeInsets.symmetric(vertical: AppSpace.s),
                      decoration: BoxDecoration(
                        borderRadius: BorderRadius.circular(36),
                        border: Border.all(color: AppColors.raised, width: 6),
                        color: frame == null ? AppColors.surface : _rgb(frame.look.skyTop),
                        gradient: frame == null
                            ? null
                            : LinearGradient(
                                begin: Alignment.topCenter,
                                end: Alignment.bottomCenter,
                                colors: [_rgb(frame.look.skyTop), _rgb(frame.look.skyBottom)],
                              ),
                      ),
                      clipBehavior: Clip.antiAlias,
                      child: AnimatedBuilder(
                        animation: _c,
                        builder: (context, _) {
                          final icons = Curves.easeOut.transform((_c.value / 0.35).clamp(0.0, 1.0));
                          final dropT = ((_c.value - 0.3) / 0.7).clamp(0.0, 1.0);
                          final drop = Curves.elasticOut.transform(dropT);
                          return Stack(
                            children: [
                              if (local != null)
                                Positioned(
                                  top: w * 0.1,
                                  left: 0,
                                  right: 0,
                                  child: Text(
                                    clockLabel(
                                      local.hour,
                                      local.minute,
                                      use24h: MediaQuery.alwaysUse24HourFormatOf(context),
                                    ),
                                    textAlign: TextAlign.center,
                                    style: TextStyle(
                                      fontFamily: AppFonts.display,
                                      fontSize: w * 0.17,
                                      fontFeatures: AppFonts.tabular,
                                      color: Colors.white,
                                    ),
                                  ),
                                ),
                              // The widget: the home's real scene, dropping in.
                              if (home != null && frame != null)
                                Positioned(
                                  left: w * 0.06,
                                  right: w * 0.06,
                                  top: w * 0.47,
                                  height: w * 0.56,
                                  child: Opacity(
                                    opacity: dropT == 0 ? 0 : 1,
                                    child: Transform.translate(
                                      offset: Offset(0, -120 * (1 - drop)),
                                      child: Transform.rotate(
                                        angle: -0.07 * (1 - drop),
                                        child: Transform.scale(
                                          scale: 0.7 + 0.3 * drop,
                                          child: _WidgetMock(
                                            home: home,
                                            others: widget.others,
                                            now: now,
                                            frame: frame,
                                            images: images?.value,
                                          ),
                                        ),
                                      ),
                                    ),
                                  ),
                                ),
                              Positioned(
                                left: w * 0.08,
                                right: w * 0.08,
                                bottom: w * 0.1,
                                child: Opacity(
                                  opacity: icons,
                                  child: Transform.scale(
                                    scale: 0.8 + 0.2 * icons,
                                    child: GridView.count(
                                      crossAxisCount: 4,
                                      shrinkWrap: true,
                                      physics: const NeverScrollableScrollPhysics(),
                                      mainAxisSpacing: w * 0.05,
                                      crossAxisSpacing: w * 0.05,
                                      children: [
                                        for (var i = 0; i < 8; i++)
                                          DecoratedBox(
                                            decoration: BoxDecoration(
                                              color: Colors.white.withValues(alpha: 0.18),
                                              borderRadius: BorderRadius.circular(w * 0.06),
                                            ),
                                          ),
                                      ],
                                    ),
                                  ),
                                ),
                              ),
                            ],
                          );
                        },
                      ),
                    );
                  },
                ),
              ),
            ),
          ),
          Padding(
            padding: const EdgeInsets.fromLTRB(AppSpace.l, AppSpace.s, AppSpace.l, AppSpace.l),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                _Reveal(
                  delay: const Duration(milliseconds: 120),
                  child: Text(
                    'Keep their skies on your home screen',
                    style: theme.textTheme.headlineSmall?.copyWith(
                      color: AppColors.onDarkSky,
                      fontWeight: FontWeight.w600,
                    ),
                  ),
                ),
                const SizedBox(height: AppSpace.s),
                _Reveal(
                  delay: const Duration(milliseconds: 200),
                  child: Text(
                    'The widget changes with the light where they are. Or make it your live wallpaper.',
                    style: theme.textTheme.bodyMedium?.copyWith(color: AppColors.muted),
                  ),
                ),
                const SizedBox(height: AppSpace.m),
                _Reveal(
                  delay: const Duration(milliseconds: 0),
                  child: _PrimaryButton(label: 'Add the widget', onPressed: widget.onWidget),
                ),
                const SizedBox(height: AppSpace.s),
                _Reveal(
                  delay: const Duration(milliseconds: 0),
                  child: Row(
                    children: [
                      Expanded(child: _SecondaryButton(label: 'Set wallpaper', onPressed: widget.onWallpaper)),
                      const SizedBox(width: AppSpace.s),
                      Expanded(
                        child: TextButton(
                          onPressed: widget.onLater,
                          style: TextButton.styleFrom(
                            minimumSize: const Size.fromHeight(52),
                            foregroundColor: AppColors.muted,
                            textStyle: const TextStyle(
                              fontFamily: AppFonts.text,
                              fontSize: 16,
                              fontWeight: FontWeight.w600,
                            ),
                          ),
                          child: const Text('Later'),
                        ),
                      ),
                    ],
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}

/// The home-screen widget in miniature: the home's scene, its time, and the
/// first two other places.
class _WidgetMock extends StatelessWidget {
  const _WidgetMock({
    required this.home,
    required this.others,
    required this.now,
    required this.frame,
    required this.images,
  });

  final City home;
  final List<City> others;
  final DateTime now;
  final SceneFrame frame;
  final SceneImages? images;

  @override
  Widget build(BuildContext context) {
    final t = cityTime(home, now);
    final use24h = MediaQuery.alwaysUse24HourFormatOf(context);
    const fg = Colors.white;
    return ClipRRect(
      borderRadius: BorderRadius.circular(AppRadius.widget),
      child: Stack(
        fit: StackFit.expand,
        children: [
          SceneView(frame: frame, images: images, seedKey: home.id, loading: images == null),
          const DecoratedBox(
            decoration: BoxDecoration(
              gradient: LinearGradient(
                begin: Alignment.topLeft,
                end: Alignment.bottomRight,
                stops: [0, 0.6],
                colors: [Color(0x660E1220), Color(0x000E1220)],
              ),
            ),
          ),
          Padding(
            padding: const EdgeInsets.all(12),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  clockLabel(t.hour, t.minute, use24h: use24h),
                  style: const TextStyle(
                    fontFamily: AppFonts.display,
                    fontSize: 30,
                    height: 1,
                    fontFeatures: AppFonts.tabular,
                    color: fg,
                  ),
                ),
                const SizedBox(height: 2),
                Text(
                  home.name,
                  style: const TextStyle(fontFamily: AppFonts.text, fontSize: 12, fontWeight: FontWeight.w600, color: fg),
                ),
                const Spacer(),
                Wrap(
                  spacing: 10,
                  children: [
                    for (final c in others.take(2))
                      Text(
                        '${c.name} ${_timeText(context, c, now)}',
                        style: TextStyle(
                          fontFamily: AppFonts.text,
                          fontSize: 10,
                          fontWeight: FontWeight.w600,
                          color: fg.withValues(alpha: 0.9),
                        ),
                      ),
                  ],
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}

// ---------------------------------------------------------------------------
// 4. Ready

/// The chosen skies fan out like cards, then fold down into the clock, whose
/// colon dot pops in lamplight.
class _ReadyStep extends ConsumerStatefulWidget {
  const _ReadyStep({super.key, required this.places, required this.onOpen});

  final List<City> places;
  final Future<void> Function() onOpen;

  @override
  ConsumerState<_ReadyStep> createState() => _ReadyStepState();
}

class _ReadyStepState extends ConsumerState<_ReadyStep> with SingleTickerProviderStateMixin {
  late final _c = AnimationController(vsync: this, duration: const Duration(milliseconds: 2300));
  bool _folded = false;

  @override
  void initState() {
    super.initState();
    _c.addListener(() {
      if (!_folded && _c.value > 0.74) {
        _folded = true;
        HapticFeedback.heavyImpact();
      }
    });
  }

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (MediaQuery.disableAnimationsOf(context)) {
      _c.value = 1;
    } else if (_c.value == 0 && !_c.isAnimating) {
      _c.forward();
    }
  }

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  String _names() {
    final names = widget.places.map((c) => c.name).toList();
    if (names.isEmpty) return 'Your place';
    if (names.length == 1) return names.first;
    if (names.length == 2) return '${names[0]} and ${names[1]}';
    if (names.length == 3) return '${names[0]}, ${names[1]} and ${names[2]}';
    return '${names[0]}, ${names[1]} and ${names.length - 2} more';
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final now = (ref.watch(minuteProvider).value ?? DateTime.now()).toUtc();
    final cards = widget.places.take(3).toList();
    final home = widget.places.firstOrNull;
    final local = home == null ? null : cityTime(home, now);
    final use24h = MediaQuery.alwaysUse24HourFormatOf(context);
    return SafeArea(
      top: false,
      // A tap anywhere skips to the end.
      child: GestureDetector(
        behavior: HitTestBehavior.opaque,
        onTap: () {
          if (_c.isAnimating) _c.value = 1;
        },
        child: LayoutBuilder(
        builder: (context, box) {
          final cx = box.maxWidth / 2;
          final cy = box.maxHeight * 0.36;
          return AnimatedBuilder(
            animation: _c,
            builder: (context, _) {
              final v = _c.value;
              double seg(double a, double b) => ((v - a) / (b - a)).clamp(0.0, 1.0);
              final fan = AppMotion.emphasized.transform(seg(0.0, 0.3));
              final fold = Curves.easeInCubic.transform(seg(0.5, 0.78));
              final clock = AppMotion.emphasized.transform(seg(0.62, 0.92));
              final dot = Curves.easeOutBack.transform(seg(0.72, 0.95));
              final words = AppMotion.emphasized.transform(seg(0.55, 0.85));
              // Fan order: home in the middle, on top.
              const spread = [0.0, -1.0, 1.0];
              return Stack(
                children: [
                  for (final i in [2, 1, 0])
                    if (i < cards.length)
                      Positioned(
                        left: cx - 70,
                        top: cy - 90,
                        width: 140,
                        height: 180,
                        child: Opacity(
                          opacity: (fan * (1 - fold)).clamp(0.0, 1.0),
                          child: Transform.translate(
                            offset: Offset(
                              spread[i] * 92 * fan * (1 - fold),
                              40 * (1 - fan) + (spread[i] == 0 ? -14 * fan : 0) + 120 * fold,
                            ),
                            child: Transform.rotate(
                              angle: spread[i] * 0.21 * fan * (1 - fold),
                              child: Transform.scale(
                                scale: (0.8 + 0.2 * fan) * (1 - 0.7 * fold),
                                child: _SkyCard(city: cards[i], now: now),
                              ),
                            ),
                          ),
                        ),
                      ),
                  if (local != null)
                    Positioned(
                      left: 0,
                      right: 0,
                      top: cy - 60,
                      child: Opacity(
                        opacity: clock,
                        child: Transform.scale(
                          scale: 0.9 + 0.1 * clock,
                          child: FittedBox(
                            fit: BoxFit.scaleDown,
                            child: _ReadyClock(
                              hour: local.hour,
                              minute: local.minute,
                              use24h: use24h,
                              dot: dot,
                            ),
                          ),
                        ),
                      ),
                    ),
                  Positioned(
                    left: AppSpace.l,
                    right: AppSpace.l,
                    bottom: AppSpace.l,
                    child: Opacity(
                      opacity: words,
                      child: Transform.translate(
                        offset: Offset(0, 16 * (1 - words)),
                        child: Column(
                          crossAxisAlignment: CrossAxisAlignment.stretch,
                          children: [
                            Text(
                              'You\'re set.',
                              style: theme.textTheme.headlineMedium?.copyWith(
                                color: AppColors.onDarkSky,
                                fontWeight: FontWeight.w600,
                              ),
                            ),
                            const SizedBox(height: AppSpace.s),
                            Text(
                              '${_names()}, each under its own sky. Swipe between them; drag the day bar to travel in time.',
                              style: theme.textTheme.bodyMedium?.copyWith(color: AppColors.muted),
                            ),
                            const SizedBox(height: AppSpace.m),
                            _PrimaryButton(label: 'Open HourScape', onPressed: widget.onOpen),
                          ],
                        ),
                      ),
                    ),
                  ),
                ],
              );
            },
          );
        },
        ),
      ),
    );
  }
}

class _SkyCard extends StatelessWidget {
  const _SkyCard({required this.city, required this.now});

  final City city;
  final DateTime now;

  @override
  Widget build(BuildContext context) {
    final frame = computeFrame(utc: now, lat: city.lat, lon: city.lon);
    return Container(
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(24),
        border: Border.all(color: Colors.white.withValues(alpha: 0.12)),
        gradient: LinearGradient(
          begin: Alignment.topCenter,
          end: Alignment.bottomCenter,
          colors: [_rgb(frame.look.skyTop), _rgb(frame.look.skyBottom)],
        ),
      ),
      clipBehavior: Clip.antiAlias,
      child: Stack(
        children: [
          Positioned(
            left: -6,
            right: -6,
            bottom: -10,
            child: LandmarkThumb(city: city, night: frame.look.night > 0.5, size: 152),
          ),
          Positioned(
            left: 12,
            top: 12,
            right: 12,
            child: Text(
              city.name,
              maxLines: 1,
              overflow: TextOverflow.ellipsis,
              style: const TextStyle(
                fontFamily: AppFonts.text,
                fontSize: 13,
                fontWeight: FontWeight.w600,
                color: Colors.white,
              ),
            ),
          ),
        ],
      ),
    );
  }
}

/// The big clock the skies fold into; the colon's top dot is lamplight.
class _ReadyClock extends StatelessWidget {
  const _ReadyClock({required this.hour, required this.minute, required this.use24h, required this.dot});

  final int hour;
  final int minute;
  final bool use24h;
  final double dot;

  @override
  Widget build(BuildContext context) {
    final label = clockLabel(hour, minute, use24h: use24h);
    final parts = label.split(':');
    const style = TextStyle(
      fontFamily: AppFonts.display,
      fontSize: 96,
      height: 1,
      fontWeight: FontWeight.w400,
      fontFeatures: AppFonts.tabular,
      color: AppColors.onDarkSky,
    );
    return Semantics(
      label: label,
      excludeSemantics: true,
      child: Row(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          Text(parts.first, style: style),
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: 6),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                Transform.scale(
                  scale: dot,
                  child: Container(
                    width: 14,
                    height: 14,
                    decoration: const BoxDecoration(color: AppColors.accent, shape: BoxShape.circle),
                  ),
                ),
                const SizedBox(height: 14),
                Container(
                  width: 14,
                  height: 14,
                  decoration: const BoxDecoration(color: AppColors.onDarkSky, shape: BoxShape.circle),
                ),
              ],
            ),
          ),
          Text(parts.length > 1 ? parts[1] : '', style: style),
        ],
      ),
    );
  }
}
