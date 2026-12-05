import 'dart:math' as math;
import 'dart:ui' as ui;

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/solar/moon.dart';
import '../../core/solar/solar.dart';
import '../../data/models/city.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../../theme/motion.dart';
import '../../theme/sky_dot.dart';
import '../cities/places_page.dart';
import '../clock/clock_page.dart';
import '../clock/time_ruler.dart';
import '../common/landmark_thumb.dart';
import '../settings/settings_page.dart';
import 'launch_reveal.dart';

/// The app's frame: four tabs behind a floating dock (phones) or a slim rail
/// (600 dp and wider). Now comes first and is where the app opens; back
/// from any other tab returns to it, and back from Now leaves the app.
class HomeShell extends ConsumerStatefulWidget {
  const HomeShell({super.key});

  static const now = 0;
  static const places = 1;
  static const compare = 2;
  static const settings = 3;

  @override
  ConsumerState<HomeShell> createState() => _HomeShellState();
}

class _HomeShellState extends ConsumerState<HomeShell> with SingleTickerProviderStateMixin {
  int _tab = HomeShell.now;

  /// The opened tab fades in and settles from a hair larger.
  late final AnimationController _enter = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 260),
    value: 1,
  );
  late final _enterCurve = CurvedAnimation(parent: _enter, curve: Curves.easeOutCubic);
  late final _enterScale = Tween<double>(begin: 1.015, end: 1).animate(_enterCurve);

  @override
  void dispose() {
    _enter.dispose();
    super.dispose();
  }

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
    if (MediaQuery.disableAnimationsOf(context)) {
      _enter.value = 1;
    } else {
      _enter.forward(from: 0);
    }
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
              child: TickerMode(
                enabled: t == _tab,
                child: FadeTransition(
                  opacity: t == _tab ? _enterCurve : kAlwaysCompleteAnimation,
                  child: ScaleTransition(
                    scale: t == _tab ? _enterScale : kAlwaysCompleteAnimation,
                    child: _page(t),
                  ),
                ),
              ),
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
  (HomeShell.now, Icons.wb_twilight_outlined, Icons.wb_twilight, 'Now'),
  (HomeShell.places, Icons.place_outlined, Icons.place, 'Places'),
  (HomeShell.compare, Icons.view_timeline_outlined, Icons.view_timeline, 'Compare'),
  (HomeShell.settings, Icons.tune_outlined, Icons.tune, 'Settings'),
];

/// Floating glass at the bottom: the scene shows through, blurred and
/// dimmed, so the dock takes the colour of whatever sky is behind it. The
/// selected tab sits in a drop of brighter glass that flows to the next tab
/// (its leading edge first, the trailing edge catching up), and wears the
/// sky dot of the place you're looking at.
class _Dock extends ConsumerStatefulWidget {
  const _Dock({required this.tab, required this.onOpen});

  static const height = 64.0;

  final int tab;
  final ValueChanged<int> onOpen;

  @override
  ConsumerState<_Dock> createState() => _DockState();
}

class _DockState extends ConsumerState<_Dock> with SingleTickerProviderStateMixin {
  late final AnimationController _flow = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 560),
    value: 1,
  );
  late int _from = widget.tab;

  @override
  void didUpdateWidget(_Dock old) {
    super.didUpdateWidget(old);
    if (old.tab != widget.tab) {
      // Start from wherever the drop is now (a quick second tap mid-flow).
      _from = old.tab;
      if (MediaQuery.disableAnimationsOf(context)) {
        _flow.value = 1;
      } else {
        _flow.forward(from: 0);
      }
    }
  }

  @override
  void dispose() {
    _flow.dispose();
    super.dispose();
  }

  int _slot(int tab) => _destinations.indexWhere((d) => d.$1 == tab);

  @override
  Widget build(BuildContext context) {
    final sky = _focusSky(ref);
    return ConstrainedBox(
      constraints: const BoxConstraints(maxWidth: 380),
      child: DecoratedBox(
        decoration: BoxDecoration(
          borderRadius: BorderRadius.circular(32),
          boxShadow: const [BoxShadow(color: Color(0x47000000), blurRadius: 28, offset: Offset(0, 10))],
        ),
        child: ClipRRect(
          borderRadius: BorderRadius.circular(32),
          child: BackdropFilter(
            filter: ui.ImageFilter.blur(sigmaX: 22, sigmaY: 22),
            child: CustomPaint(
              painter: const _GlassPainter(radius: 32, tint: Color(0x750E1220), rim: 0.34),
              child: SizedBox(
                height: _Dock.height,
                child: LayoutBuilder(
                  builder: (context, box) {
                    final slotW = box.maxWidth / _destinations.length;
                    return Stack(
                      children: [
                        // The drop.
                        AnimatedBuilder(
                          animation: _flow,
                          builder: (context, _) {
                            final a = _slot(_from), b = _slot(widget.tab);
                            final t = _flow.value;
                            final right = b >= a;
                            // The leading edge rushes ahead, the trailing one follows
                            // with a little overshoot: the drop stretches, then settles.
                            final lead = Curves.easeOutCubic.transform((t / 0.7).clamp(0.0, 1.0));
                            final trail = Curves.easeOutBack.transform(((t - 0.12) / 0.88).clamp(0.0, 1.0));
                            double edge(int slot, double side) => slot * slotW + (side < 0 ? 6 : slotW - 6);
                            final l = right
                                ? ui.lerpDouble(edge(a, -1), edge(b, -1), trail)!
                                : ui.lerpDouble(edge(a, -1), edge(b, -1), lead)!;
                            final r = right
                                ? ui.lerpDouble(edge(a, 1), edge(b, 1), lead)!
                                : ui.lerpDouble(edge(a, 1), edge(b, 1), trail)!;
                            final stretch = ((r - l) / (slotW - 12) - 1).clamp(0.0, 2.0);
                            final h = _Dock.height - 12 - 6 * stretch.clamp(0.0, 1.0);
                            return Positioned(
                              left: math.min(l, r - 8),
                              width: math.max(8, r - l),
                              top: (_Dock.height - h) / 2,
                              height: h,
                              child: CustomPaint(
                                painter: _GlassPainter(radius: h / 2, tint: const Color(0x2EFFFFFF), rim: 0.5),
                              ),
                            );
                          },
                        ),
                        Row(
                          children: [
                            for (final (t, icon, selectedIcon, label) in _destinations)
                              Expanded(
                                child: _DockButton(
                                  icon: t == widget.tab ? selectedIcon : icon,
                                  label: label,
                                  selected: t == widget.tab,
                                  sky: sky,
                                  onTap: () => widget.onOpen(t),
                                ),
                              ),
                          ],
                        ),
                      ],
                    );
                  },
                ),
              ),
            ),
          ),
        ),
      ),
    );
  }
}

/// A rounded pane of glass: a tint, a sheen on its upper half and a thin
/// rim that is bright on top and fades down the sides, like light caught on
/// a curved edge.
class _GlassPainter extends CustomPainter {
  const _GlassPainter({required this.radius, required this.tint, required this.rim});

  final double radius;
  final Color tint;
  final double rim;

  @override
  void paint(Canvas canvas, Size size) {
    final r = RRect.fromRectAndRadius(Offset.zero & size, Radius.circular(radius));
    canvas.drawRRect(r, Paint()..color = tint);
    canvas.save();
    canvas.clipRRect(r);
    canvas.drawRect(
      Offset.zero & Size(size.width, size.height * 0.55),
      Paint()
        ..shader = ui.Gradient.linear(Offset.zero, Offset(0, size.height * 0.55), [
          Colors.white.withValues(alpha: 0.10),
          Colors.white.withValues(alpha: 0),
        ]),
    );
    canvas.restore();
    canvas.drawRRect(
      r.deflate(0.5),
      Paint()
        ..style = PaintingStyle.stroke
        ..strokeWidth = 1
        ..shader = ui.Gradient.linear(Offset.zero, Offset(0, size.height), [
          Colors.white.withValues(alpha: rim),
          Colors.white.withValues(alpha: rim * 0.15),
          Colors.white.withValues(alpha: rim * 0.35),
        ], const [0, 0.6, 1]),
    );
  }

  @override
  bool shouldRepaint(_GlassPainter old) => old.radius != radius || old.tint != tint || old.rim != rim;
}

class _DockButton extends StatelessWidget {
  const _DockButton({
    required this.icon,
    required this.label,
    required this.selected,
    required this.sky,
    required this.onTap,
  });

  final IconData icon;
  final String label;
  final bool selected;
  final ({bool day, MoonPhase moon}) sky;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final reduce = MediaQuery.disableAnimationsOf(context);
    final dur = reduce ? Duration.zero : const Duration(milliseconds: 240);
    final color = selected ? Colors.white : Colors.white.withValues(alpha: 0.66);
    return Tooltip(
      message: label,
      child: Semantics(
        selected: selected,
        button: true,
        label: label,
        excludeSemantics: true,
        child: Pressable(
          child: GestureDetector(
            behavior: HitTestBehavior.opaque,
            onTap: onTap,
            child: Column(
              mainAxisAlignment: MainAxisAlignment.center,
              children: [
                SizedBox(
                  height: 26,
                  width: 40,
                  child: Stack(
                    clipBehavior: Clip.none,
                    alignment: Alignment.center,
                    children: [
                      AnimatedScale(
                        scale: selected ? 1.08 : 1,
                        duration: dur,
                        curve: Curves.easeOutBack,
                        child: Icon(icon, size: 24, color: color),
                      ),
                      // The sky dot rides the selected tab's icon.
                      Positioned(
                        right: 3,
                        top: -3,
                        child: AnimatedScale(
                          scale: selected ? 1 : 0,
                          duration: dur,
                          curve: Curves.easeOutBack,
                          child: SkyDotView(size: 9, day: sky.day, moon: sky.moon, ring: const Color(0x660E1220)),
                        ),
                      ),
                    ],
                  ),
                ),
                const SizedBox(height: 3),
                AnimatedDefaultTextStyle(
                  duration: dur,
                  style: TextStyle(
                    fontFamily: AppFonts.text,
                    fontSize: 11,
                    fontWeight: selected ? FontWeight.w700 : FontWeight.w500,
                    color: color,
                  ),
                  child: Text(label, maxLines: 1, overflow: TextOverflow.clip),
                ),
              ],
            ),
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
