import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/solar/moon.dart';
import '../../core/solar/solar.dart';
import '../../data/models/city.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../../theme/sky_dot.dart';
import '../cities/places_page.dart';
import '../clock/clock_page.dart';
import '../clock/time_ruler.dart';
import '../common/landmark_thumb.dart';
import '../settings/settings_page.dart';
import 'launch_reveal.dart';

/// The app's frame: four tabs behind a floating dock (phones) or a slim rail
/// (600 dp and wider). Now sits in the middle and is where the app opens;
/// back from any other tab returns to it.
class HomeShell extends ConsumerStatefulWidget {
  const HomeShell({super.key});

  static const places = 0;
  static const now = 1;
  static const compare = 2;
  static const settings = 3;

  @override
  ConsumerState<HomeShell> createState() => _HomeShellState();
}

class _HomeShellState extends ConsumerState<HomeShell> {
  int _tab = HomeShell.now;

  /// Tabs are built the first time they're opened, then kept (their scroll
  /// and state survive switching).
  final _built = <int>{HomeShell.now};

  void _open(int tab) {
    if (tab == _tab) return;
    HapticFeedback.selectionClick();
    setState(() {
      _tab = tab;
      _built.add(tab);
    });
  }

  Widget _page(int tab) => switch (tab) {
    HomeShell.places => PlacesPage(
      onSelect: (i) {
        ref.read(focusIndexProvider.notifier).set(i);
        _open(HomeShell.now);
      },
    ),
    HomeShell.now => const LaunchReveal(child: ClockPage()),
    HomeShell.compare => const ComparePage(),
    _ => const SettingsPage(),
  };

  @override
  Widget build(BuildContext context) {
    final wide = MediaQuery.sizeOf(context).width >= AppBreakpoints.twoPane;
    final mq = MediaQuery.of(context);
    final dockSpace = wide ? 0.0 : _Dock.height + AppSpace.m;
    // Every tab lays out as if the dock were part of the system's bottom
    // inset, so SafeAreas, list padding and FABs clear it.
    final inner = mq.copyWith(
      padding: mq.padding.copyWith(bottom: mq.padding.bottom + dockSpace),
      viewPadding: mq.viewPadding.copyWith(bottom: mq.viewPadding.bottom + dockSpace),
    );

    final stack = MediaQuery(
      data: inner,
      child: Stack(
        fit: StackFit.expand,
        children: [
          for (final t in _built.toList()..sort())
            Offstage(
              key: ValueKey(t),
              offstage: t != _tab,
              child: TickerMode(enabled: t == _tab, child: _page(t)),
            ),
        ],
      ),
    );

    return PopScope(
      canPop: _tab == HomeShell.now,
      onPopInvokedWithResult: (didPop, _) {
        if (!didPop) _open(HomeShell.now);
      },
      child: wide
          ? Scaffold(
              body: Row(
                children: [
                  _Rail(tab: _tab, onOpen: _open),
                  Expanded(child: stack),
                ],
              ),
            )
          : Scaffold(
              body: Stack(
                children: [
                  Positioned.fill(child: stack),
                  Positioned(
                    left: AppSpace.l,
                    right: AppSpace.l,
                    bottom: mq.padding.bottom + AppSpace.s + 4,
                    child: Center(
                      child: _Dock(tab: _tab, onOpen: _open),
                    ),
                  ),
                ],
              ),
            ),
    );
  }
}

/// The sky right now over the focused place: sun or moon for the dock.
({bool day, MoonPhase moon}) _focusSky(WidgetRef ref) {
  final now = ref.watch(minuteProvider).value ?? DateTime.now().toUtc();
  final cities = ref.watch(savedCitiesProvider).value ?? const <City>[];
  final i = ref.watch(focusIndexProvider);
  final city = cities.isEmpty ? null : cities[i.clamp(0, cities.length - 1)];
  final day = city == null || solarPosition(now, city.lat, city.lon).elevation > -4;
  return (day: day, moon: moonPhase(now));
}

const _destinations = [
  (HomeShell.places, Icons.place_outlined, Icons.place, 'Places'),
  (HomeShell.now, Icons.wb_twilight_outlined, Icons.wb_twilight, 'Now'),
  (HomeShell.compare, Icons.view_timeline_outlined, Icons.view_timeline, 'Compare'),
  (HomeShell.settings, Icons.tune_outlined, Icons.tune, 'Settings'),
];

/// Floating pill at the bottom (design §10: solid surface, no glass). The
/// selected tab wears the sky dot of the focused place, so the dock carries
/// the app's mark.
class _Dock extends ConsumerWidget {
  const _Dock({required this.tab, required this.onOpen});

  static const height = 64.0;

  final int tab;
  final ValueChanged<int> onOpen;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final sky = _focusSky(ref);
    return ConstrainedBox(
      constraints: const BoxConstraints(maxWidth: 360),
      child: Material(
        color: AppColors.surface.withValues(alpha: 0.96),
        elevation: 6,
        shadowColor: Colors.black54,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(32),
          side: const BorderSide(color: AppColors.line),
        ),
        clipBehavior: Clip.antiAlias,
        child: SizedBox(
          height: height,
          child: Row(
            children: [
              for (final (t, icon, selectedIcon, label) in _destinations)
                Expanded(
                  flex: t == HomeShell.now ? 5 : 4,
                  child: _DockButton(
                    icon: t == tab ? selectedIcon : icon,
                    label: label,
                    selected: t == tab,
                    big: t == HomeShell.now,
                    sky: sky,
                    onTap: () => onOpen(t),
                  ),
                ),
            ],
          ),
        ),
      ),
    );
  }
}

class _DockButton extends StatelessWidget {
  const _DockButton({
    required this.icon,
    required this.label,
    required this.selected,
    required this.big,
    required this.sky,
    required this.onTap,
  });

  final IconData icon;
  final String label;
  final bool selected;
  final bool big;
  final ({bool day, MoonPhase moon}) sky;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final color = selected ? AppColors.text : AppColors.muted;
    final reduce = MediaQuery.disableAnimationsOf(context);
    return Tooltip(
      message: label,
      child: Semantics(
        selected: selected,
        button: true,
        label: label,
        excludeSemantics: true,
        child: InkResponse(
          onTap: onTap,
          radius: 32,
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              SizedBox(
                height: big ? 30 : 26,
                width: 40,
                child: Stack(
                  clipBehavior: Clip.none,
                  alignment: Alignment.center,
                  children: [
                    Icon(icon, size: big ? 28 : 24, color: color),
                    // The sky dot rides the selected tab's icon.
                    Positioned(
                      right: 2,
                      top: -2,
                      child: AnimatedScale(
                        scale: selected ? 1 : 0,
                        duration: reduce ? Duration.zero : const Duration(milliseconds: 220),
                        curve: Curves.easeOutBack,
                        child: SkyDotView(size: 9, day: sky.day, moon: sky.moon, ring: AppColors.surface),
                      ),
                    ),
                  ],
                ),
              ),
              const SizedBox(height: 2),
              Text(
                label,
                maxLines: 1,
                overflow: TextOverflow.clip,
                style: TextStyle(
                  fontFamily: AppFonts.text,
                  fontSize: 11,
                  fontWeight: selected ? FontWeight.w700 : FontWeight.w500,
                  color: color,
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

/// The same four places as a rail, for tablets and wide windows.
class _Rail extends ConsumerWidget {
  const _Rail({required this.tab, required this.onOpen});

  final int tab;
  final ValueChanged<int> onOpen;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final sky = _focusSky(ref);
    return NavigationRail(
      backgroundColor: AppColors.surface,
      selectedIndex: tab,
      onDestinationSelected: onOpen,
      labelType: NavigationRailLabelType.all,
      leading: Padding(
        padding: const EdgeInsets.symmetric(vertical: AppSpace.m),
        child: SkyDotView(size: 14, day: sky.day, moon: sky.moon),
      ),
      destinations: [
        for (final (_, icon, selectedIcon, label) in _destinations)
          NavigationRailDestination(
            icon: Tooltip(message: label, child: Icon(icon)),
            selectedIcon: Icon(selectedIcon),
            label: Text(label),
          ),
      ],
    );
  }
}

/// Compare: every saved place on one time ruler, under a strip naming the
/// place the hours are read in.
class ComparePage extends ConsumerWidget {
  const ComparePage({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final cities = ref.watch(savedCitiesProvider).value ?? const <City>[];
    final theme = Theme.of(context);
    final bottom = MediaQuery.paddingOf(context).bottom;
    if (cities.isEmpty) {
      return Scaffold(
        body: Center(
          child: Padding(
            padding: const EdgeInsets.all(AppSpace.l),
            child: Text('Add a place to compare its hours.', style: theme.textTheme.bodyLarge),
          ),
        ),
      );
    }
    final focus = cities[ref.watch(focusIndexProvider).clamp(0, cities.length - 1)];
    final sky = _focusSky(ref);
    return Scaffold(
      backgroundColor: AppColors.night,
      body: SafeArea(
        bottom: false,
        child: ListView(
          padding: EdgeInsets.fromLTRB(AppSpace.m, AppSpace.m, AppSpace.m, bottom + AppSpace.l),
          children: [
            Row(
              children: [
                LandmarkThumb(city: focus, night: !sky.day, size: 48),
                const SizedBox(width: AppSpace.m),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        'Hours in ${focus.name}',
                        style: theme.textTheme.titleLarge?.copyWith(color: AppColors.text),
                      ),
                      Text(
                        'All your places on one strip',
                        style: theme.textTheme.bodySmall?.copyWith(color: AppColors.muted),
                      ),
                    ],
                  ),
                ),
              ],
            ),
            const SizedBox(height: AppSpace.m),
            TimeRuler(places: cities, focus: focus, maxRows: 99, closable: false),
          ],
        ),
      ),
    );
  }
}
