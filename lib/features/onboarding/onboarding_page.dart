import 'dart:io';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:home_widget/home_widget.dart';

import '../../data/models/city.dart';
import '../../engine/scene_frame.dart';
import '../../engine/scene_view.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../../theme/motion.dart';
import '../../widgets_sync/widget_sync.dart';
import '../cities/place_search_sheet.dart';
import '../common/landmark_thumb.dart';
import '../settings/wallpaper_page.dart';

/// First run: a live welcome scene, then home (guessed from the phone's time
/// zone), the other places, and the home screen (widget or live wallpaper).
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
    'riyadh-sa',
    'kolkata-in',
    'toronto-ca',
    'sydney-au',
    'kuala-lumpur-my',
    'singapore-sg',
    'tokyo-jp',
    'doha-qa',
    'paris-fr',
  ];

  /// The welcome scene is always Paris: its layers ship inside the app, so
  /// the first thing anyone sees needs no download, and no wait for the
  /// place catalogue or the time-zone guess (which used to swap the scene
  /// mid-sweep).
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

  Future<void> _saveChoices() async {
    // The picked home, else the time-zone guess.
    City? home = _home;
    if (home == null) {
      try {
        home = await ref.read(suggestedHomeProvider.future);
      } catch (_) {}
    }
    if (home != null) {
      await ref.read(savedCitiesProvider.notifier).replaceAll([home, ..._others.where((c) => c != home)]);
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
    await _finish();
  }

  Future<void> _setWallpaper() async {
    final nav = Navigator.of(context);
    await _finish();
    // The clock replaces this page under the navigator; the wallpaper page
    // opens on top of it.
    nav.push(MaterialPageRoute(builder: (_) => const WallpaperPage()));
  }

  void _back() => setState(() => _step--);

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final guess = ref.watch(suggestedHomeProvider).value;
    final welcome = _step == 0;
    return PopScope(
      canPop: _step == 0,
      onPopInvokedWithResult: (didPop, _) {
        if (!didPop && _step > 0) _back();
      },
      child: Scaffold(
        extendBodyBehindAppBar: welcome,
        appBar: AppBar(
          backgroundColor: welcome ? Colors.transparent : null,
          foregroundColor: welcome ? AppColors.onDarkSky : null,
          systemOverlayStyle: welcome ? SystemUiOverlayStyle.light : null,
          leading: welcome ? null : IconButton(onPressed: _back, icon: const Icon(Icons.arrow_back), tooltip: 'Back'),
          title: welcome ? null : Text('Step $_step of 3', style: theme.textTheme.bodyMedium),
          actions: [
            TextButton(
              onPressed: _finish,
              style: welcome ? TextButton.styleFrom(foregroundColor: AppColors.onDarkSky) : null,
              child: const Text('Skip'),
            ),
            const SizedBox(width: AppSpace.s),
          ],
        ),
        body: AnimatedSwitcher(
          duration: MediaQuery.disableAnimationsOf(context) ? Duration.zero : const Duration(milliseconds: 260),
          switchInCurve: Curves.easeOut,
          child: switch (_step) {
            0 => _WelcomeStep(
              key: const ValueKey(0),
              city: OnboardingPage.welcomeCity,
              onStart: () => setState(() => _step = 1),
            ),
            1 => SafeArea(
              key: const ValueKey(1),
              top: false,
              child: _HomeStep(
                guess: guess,
                onPick: (c) => setState(() {
                  _home = c;
                  _others.remove(c);
                  _step = 2;
                }),
              ),
            ),
            2 => SafeArea(
              key: const ValueKey(2),
              top: false,
              child: _OthersStep(
                home: _home,
                suggestions: _suggestions.where((c) => c != _home).toList(),
                selected: _others,
                onToggle: (c) => setState(() => _others.contains(c) ? _others.remove(c) : _others.add(c)),
                onContinue: () => setState(() => _step = 3),
              ),
            ),
            _ => SafeArea(
              key: const ValueKey(3),
              top: false,
              child: _HomeScreenStep(onWidget: _addWidget, onWallpaper: _setWallpaper, onLater: _finish),
            ),
          },
        ),
      ),
    );
  }
}

/// Full-screen live scene: the day plays through, from yesterday evening to
/// the real sky right now, under the app's one line.
class _WelcomeStep extends ConsumerStatefulWidget {
  const _WelcomeStep({super.key, required this.city, required this.onStart});

  final City? city;
  final VoidCallback onStart;

  @override
  ConsumerState<_WelcomeStep> createState() => _WelcomeStepState();
}

class _WelcomeStepState extends ConsumerState<_WelcomeStep> with SingleTickerProviderStateMixin {
  late final AnimationController _day = AnimationController(vsync: this, duration: const Duration(milliseconds: 4800));
  static const _sweep = Duration(hours: 18);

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
    final city = widget.city;
    final now = (ref.watch(minuteProvider).value ?? DateTime.now()).toUtc();
    final padding = MediaQuery.paddingOf(context);
    final images = city == null ? null : ref.watch(sceneAllImagesProvider(city));
    if (city == null || images!.hasValue || images.hasError) _startSweep();
    return ColoredBox(
      color: AppColors.night,
      child: Stack(
        fit: StackFit.expand,
        children: [
          if (city != null)
            AnimatedBuilder(
              animation: _day,
              builder: (context, _) {
                final t = Curves.easeInOutCubic.transform(_day.value);
                final at = now.subtract(_sweep * (1 - t));
                return SceneView(
                  frame: computeFrame(utc: at, lat: city.lat, lon: city.lon),
                  images: images!.value,
                  seedKey: city.id,
                  reserveBottom: 240 + padding.bottom,
                  loading: !images.hasValue,
                  ambient: ref.watch(ambientMotionProvider).value ?? false,
                );
              },
            ),
          // A dark foot so the line reads over any sky.
          const DecoratedBox(
            decoration: BoxDecoration(
              gradient: LinearGradient(
                begin: Alignment.topCenter,
                end: Alignment.bottomCenter,
                stops: [0.45, 1],
                colors: [Color(0x000E1220), Color(0xE60E1220)],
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
                Text(
                  'HourScape',
                  style: theme.textTheme.titleMedium?.copyWith(color: AppColors.accent, letterSpacing: 0.4),
                ),
                const SizedBox(height: AppSpace.s),
                Text(
                  'Every place,\nunder its real sky.',
                  style: theme.textTheme.displaySmall?.copyWith(color: AppColors.onDarkSky, height: 1.1),
                ),
                const SizedBox(height: AppSpace.s),
                Text(
                  'See the time, the light and the weather where your people are.',
                  style: theme.textTheme.bodyLarge?.copyWith(color: AppColors.onDarkSky2),
                ),
                const SizedBox(height: AppSpace.l),
                Pressable(
                  child: FilledButton(
                    onPressed: widget.onStart,
                    style: FilledButton.styleFrom(
                      minimumSize: const Size.fromHeight(52),
                      backgroundColor: AppColors.accent,
                      foregroundColor: AppColors.ink,
                    ),
                    child: const Text('Start'),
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

class _Heading extends StatelessWidget {
  const _Heading(this.title, this.body);

  final String title;
  final String body;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Padding(
      padding: const EdgeInsets.fromLTRB(AppSpace.l, AppSpace.s, AppSpace.l, AppSpace.m),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Text(title, style: theme.textTheme.headlineMedium),
          const SizedBox(height: AppSpace.s),
          Text(body, style: theme.textTheme.bodyLarge),
        ],
      ),
    );
  }
}

bool _nightAt(City c) => computeFrame(utc: DateTime.now().toUtc(), lat: c.lat, lon: c.lon).look.night > 0.5;

class _HomeStep extends StatelessWidget {
  const _HomeStep({required this.guess, required this.onPick});

  final City? guess;
  final ValueChanged<City> onPick;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final guess = this.guess;
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        const _Heading('Where\'s home?', 'Start with the place you live. Its sky is the first one you\'ll see.'),
        if (guess != null) ...[
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: AppSpace.m),
            child: Material(
              color: theme.colorScheme.surfaceContainerHigh,
              borderRadius: BorderRadius.circular(AppRadius.card),
              child: Padding(
                padding: const EdgeInsets.fromLTRB(12, 12, AppSpace.m, 12),
                child: Row(
                  children: [
                    LandmarkThumb(city: guess, night: _nightAt(guess), size: 52),
                    const SizedBox(width: 12),
                    Expanded(
                      child: Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text('From your phone\'s time zone', style: theme.textTheme.bodySmall),
                          Text(guess.name, style: theme.textTheme.titleLarge),
                          Text(guess.country, style: theme.textTheme.bodyMedium),
                        ],
                      ),
                    ),
                    Pressable(
                      child: FilledButton(onPressed: () => onPick(guess), child: const Text('Use this')),
                    ),
                  ],
                ),
              ),
            ),
          ),
          Padding(
            padding: const EdgeInsets.fromLTRB(AppSpace.l, AppSpace.m, AppSpace.l, 0),
            child: Text('Not right? Search', style: theme.textTheme.titleSmall),
          ),
        ],
        Expanded(child: PlaceSearch(autofocus: false, markSaved: false, onPick: (c, _) => onPick(c))),
      ],
    );
  }
}

class _OthersStep extends StatelessWidget {
  const _OthersStep({
    required this.home,
    required this.suggestions,
    required this.selected,
    required this.onToggle,
    required this.onContinue,
  });

  final City? home;
  final List<City> suggestions;
  final List<City> selected;
  final ValueChanged<City> onToggle;
  final VoidCallback onContinue;

  Future<void> _search(BuildContext context) => showModalBottomSheet<void>(
    context: context,
    isScrollControlled: true,
    useSafeArea: true,
    sheetAnimationStyle: AppMotion.sheet,
    builder: (sheet) => SizedBox(
      height: MediaQuery.sizeOf(sheet).height * 0.85,
      child: Padding(
        padding: EdgeInsets.only(bottom: MediaQuery.viewInsetsOf(sheet).bottom),
        child: PlaceSearch(
          markSaved: false,
          onPick: (c, _) {
            if (c != home && !selected.contains(c)) onToggle(c);
            Navigator.of(sheet).pop();
          },
        ),
      ),
    ),
  );

  @override
  Widget build(BuildContext context) {
    final extra = selected.where((c) => !suggestions.contains(c)).toList();
    final places = [...suggestions, ...extra];
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        const _Heading(
          'Who else do you keep time with?',
          'Pick the places where your family, friends or team are. You can change these any time.',
        ),
        Expanded(
          child: GridView.builder(
            padding: const EdgeInsets.symmetric(horizontal: AppSpace.m),
            gridDelegate: const SliverGridDelegateWithMaxCrossAxisExtent(
              maxCrossAxisExtent: 128,
              mainAxisSpacing: AppSpace.s,
              crossAxisSpacing: AppSpace.s,
              childAspectRatio: 0.92,
            ),
            itemCount: places.length + 1,
            itemBuilder: (context, i) => i == places.length
                ? _PlaceTile.search(onTap: () => _search(context))
                : _PlaceTile(city: places[i], selected: selected.contains(places[i]), onTap: () => onToggle(places[i])),
          ),
        ),
        Padding(
          padding: const EdgeInsets.all(AppSpace.l),
          child: FilledButton(
            onPressed: onContinue,
            style: FilledButton.styleFrom(minimumSize: const Size.fromHeight(52)),
            child: Text(selected.isEmpty ? 'Continue with just home' : 'Continue with ${selected.length + 1} places'),
          ),
        ),
      ],
    );
  }
}

/// A landmark tile, lit for its place's current time; selected tiles wear the
/// accent ring and a check.
class _PlaceTile extends StatelessWidget {
  const _PlaceTile({required City this.city, required this.selected, required this.onTap});

  const _PlaceTile.search({required this.onTap}) : city = null, selected = false;

  final City? city;
  final bool selected;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final city = this.city;
    final label = city?.name ?? 'Another place';
    return Semantics(
      button: true,
      selected: selected,
      label: label,
      excludeSemantics: true,
      child: Pressable(
        child: Material(
          color: selected ? theme.colorScheme.surfaceContainerHighest : theme.colorScheme.surfaceContainerLow,
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(AppRadius.card),
            side: BorderSide(color: selected ? AppColors.accent : Colors.transparent, width: 2),
          ),
          clipBehavior: Clip.antiAlias,
          child: InkWell(
            onTap: onTap,
            child: Stack(
              children: [
                Center(
                  child: Column(
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      if (city != null)
                        LandmarkThumb(city: city, night: _nightAt(city), size: 56)
                      else
                        const SizedBox.square(dimension: 56, child: Icon(Icons.search, size: 28)),
                      const SizedBox(height: 6),
                      Padding(
                        padding: const EdgeInsets.symmetric(horizontal: 6),
                        child: Text(
                          label,
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: theme.textTheme.labelLarge,
                        ),
                      ),
                    ],
                  ),
                ),
                if (selected)
                  const Positioned(
                    top: 6,
                    right: 6,
                    child: Icon(Icons.check_circle, size: 20, color: AppColors.accent),
                  ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}

class _HomeScreenStep extends StatelessWidget {
  const _HomeScreenStep({required this.onWidget, required this.onWallpaper, required this.onLater});

  final VoidCallback onWidget;
  final VoidCallback onWallpaper;
  final VoidCallback onLater;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    Widget option(IconData icon, String title, String body) => ListTile(
      leading: Icon(icon, color: AppColors.accent),
      title: Text(title, style: theme.textTheme.titleMedium),
      subtitle: Text(body),
    );
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        Expanded(
          child: ListView(
            children: [
              const _Heading(
                'Keep it on your home screen',
                'HourScape is best where you glance a hundred times a day.',
              ),
              option(
                Icons.widgets_outlined,
                'Widget',
                'A place under its sky, with a clock that is always right. The large one shows four.',
              ),
              option(
                Icons.wallpaper_outlined,
                'Live wallpaper',
                'Your home\'s sky behind your apps: it moves with the sun, and rain falls when it rains.',
              ),
            ],
          ),
        ),
        Padding(
          padding: const EdgeInsets.fromLTRB(AppSpace.l, 0, AppSpace.l, AppSpace.s),
          child: FilledButton.icon(
            onPressed: onWidget,
            style: FilledButton.styleFrom(minimumSize: const Size.fromHeight(52)),
            icon: const Icon(Icons.widgets_outlined),
            label: const Text('Add widget'),
          ),
        ),
        Padding(
          padding: const EdgeInsets.fromLTRB(AppSpace.l, 0, AppSpace.l, AppSpace.s),
          child: OutlinedButton.icon(
            onPressed: onWallpaper,
            style: OutlinedButton.styleFrom(minimumSize: const Size.fromHeight(52)),
            icon: const Icon(Icons.wallpaper_outlined),
            label: const Text('Set live wallpaper'),
          ),
        ),
        Padding(
          padding: const EdgeInsets.fromLTRB(AppSpace.l, 0, AppSpace.l, AppSpace.l),
          child: TextButton(
            onPressed: onLater,
            style: TextButton.styleFrom(minimumSize: const Size.fromHeight(48)),
            child: const Text('Not now'),
          ),
        ),
      ],
    );
  }
}
