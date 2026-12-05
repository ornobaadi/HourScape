import 'dart:math' as math;
import 'dart:ui' as ui;

import 'package:flutter/material.dart';
import 'package:flutter/physics.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/solar/moon.dart';
import '../../core/solar/solar.dart';
import '../../data/models/city.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../../theme/motion.dart';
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
  /// How far above the system inset a floating bar (snackbar) must sit to
  /// clear the dock on phones.
  static const dockClearance = _Dock.height + AppSpace.s + 4 + AppSpace.s;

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

  /// Switching tabs: the new tab slides in from the side of the dock it was
  /// picked on while the old one drifts the other way and fades.
  late final AnimationController _enter =
      AnimationController(vsync: this, duration: const Duration(milliseconds: 340), value: 1)..addStatusListener((s) {
        if (s == AnimationStatus.completed && _prev != null && mounted) setState(() => _prev = null);
      });
  late final _enterCurve = CurvedAnimation(parent: _enter, curve: AppMotion.emphasized);
  int? _prev;
  int _dir = 1;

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
    final still = MediaQuery.disableAnimationsOf(context);
    setState(() {
      _dir = tab > _tab ? 1 : -1;
      _prev = still ? null : _tab;
      _tab = tab;
      _built.add(tab);
    });
    if (still) {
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

  /// Built tabs in paint order: the rest by index, then the tab being
  /// left, then the current tab on top.
  List<int> _paintOrder() {
    final rest = _built.where((t) => t != _tab && t != _prev).toList()..sort();
    return [...rest, if (_prev != null && _prev != _tab) _prev!, _tab];
  }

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
          // The tab being opened paints last, over the one being left, and
          // every tab keeps the same widget shape at all times: swapping an
          // Opacity in and out would rebuild the page (the scene reloading
          // and blinking). The outgoing tab stays fully opaque underneath, so
          // the switch never shows the bare background between them.
          for (final t in _paintOrder())
            Offstage(
              key: ValueKey(t),
              offstage: t != _tab && t != _prev,
              child: TickerMode(
                enabled: t == _tab,
                child: IgnorePointer(
                  ignoring: t != _tab,
                  child: AnimatedBuilder(
                    animation: _enterCurve,
                    builder: (context, child) {
                      final v = _enterCurve.value;
                      final width = MediaQuery.sizeOf(context).width;
                      final shift = math.min(36.0, width * 0.08);
                      var opacity = 1.0;
                      var dx = 0.0;
                      if (_prev != null && t == _tab) {
                        opacity = Curves.easeOut.transform(v.clamp(0.0, 1.0));
                        dx = _dir * shift * (1 - v);
                      } else if (t == _prev) {
                        dx = -_dir * shift * 0.35 * v;
                      }
                      return Opacity(
                        opacity: opacity,
                        child: Transform.translate(offset: Offset(dx, 0), child: child),
                      );
                    },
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

/// The lamplight pill: a solid capsule that reads over any sky, noon
/// included. The chosen tab opens into a lamplight chip carrying its name.
/// One spring drives everything: the chip glides (and stretches with its
/// speed) to the next tab while that tab widens to make room, its name
/// unrolls and its icon fills in; the old one folds back to an icon.
class _Dock extends StatefulWidget {
  const _Dock({required this.tab, required this.onOpen});

  static const height = 64.0;

  final int tab;
  final ValueChanged<int> onOpen;

  @override
  State<_Dock> createState() => _DockState();
}

class _DockState extends State<_Dock> with SingleTickerProviderStateMixin {
  /// The selected slot as a fractional index; springs between tabs.
  late final AnimationController _pos = AnimationController.unbounded(vsync: this, value: _slot(widget.tab).toDouble());

  /// A touch under critical damping: the chip lands with a small settle.
  static const _spring = SpringDescription(mass: 1, stiffness: 380, damping: 31);

  static int _slot(int tab) => _destinations.indexWhere((d) => d.$1 == tab);

  @override
  void didUpdateWidget(_Dock old) {
    super.didUpdateWidget(old);
    if (old.tab == widget.tab) return;
    final to = _slot(widget.tab).toDouble();
    if (MediaQuery.disableAnimationsOf(context)) {
      _pos.value = to;
    } else {
      _pos.animateWith(SpringSimulation(_spring, _pos.value, to, _pos.velocity));
    }
  }

  @override
  void dispose() {
    _pos.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final scaler = MediaQuery.textScalerOf(context).clamp(maxScaleFactor: 1.2);
    return ConstrainedBox(
      constraints: const BoxConstraints(maxWidth: 400),
      child: DecoratedBox(
        decoration: BoxDecoration(
          color: const Color(0xF712162A),
          borderRadius: BorderRadius.circular(_Dock.height / 2),
          border: Border.all(color: AppColors.line),
          boxShadow: const [BoxShadow(color: Color(0x52000000), blurRadius: 26, offset: Offset(0, 10))],
        ),
        child: SizedBox(
          height: _Dock.height,
          child: Padding(
            padding: const EdgeInsets.all(5),
            child: LayoutBuilder(
              builder: (context, box) => AnimatedBuilder(
                animation: _pos,
                builder: (context, _) {
                  final p = _pos.value.clamp(0.0, _destinations.length - 1.0);
                  // How "on" each slot is (1 on its own tab, 0 a tab away),
                  // and the widths that follow: the chosen slot is ~2.2x.
                  final on = [for (var i = 0; i < _destinations.length; i++) (1 - (p - i).abs()).clamp(0.0, 1.0)];
                  final weights = [for (final o in on) 1 + 1.2 * Curves.easeInOut.transform(o)];
                  final total = weights.fold<double>(0, (a, w) => a + w);
                  final widths = [for (final w in weights) box.maxWidth * w / total];
                  final lefts = <double>[0];
                  for (var i = 0; i < widths.length - 1; i++) {
                    lefts.add(lefts[i] + widths[i]);
                  }
                  final i0 = p.floor().clamp(0, _destinations.length - 1);
                  final i1 = p.ceil().clamp(0, _destinations.length - 1);
                  final f = p - i0;
                  var chipL = ui.lerpDouble(lefts[i0], lefts[i1], f)!;
                  var chipW = ui.lerpDouble(widths[i0], widths[i1], f)!;
                  // Stretch along the way, in proportion to the chip's speed.
                  final stretch = (_pos.velocity.abs() * 6).clamp(0.0, 26.0);
                  chipL -= _pos.velocity < 0 ? stretch : 0;
                  chipW += stretch;
                  final squash = stretch / 26 * 4;
                  return Stack(
                    children: [
                      Positioned(
                        left: chipL.clamp(0.0, box.maxWidth - 8),
                        width: math.min(chipW, box.maxWidth - chipL.clamp(0.0, box.maxWidth)),
                        top: squash / 2,
                        bottom: squash / 2,
                        child: const DecoratedBox(
                          decoration: BoxDecoration(
                            color: AppColors.accent,
                            borderRadius: BorderRadius.all(Radius.circular(AppRadius.pill)),
                          ),
                        ),
                      ),
                      for (var i = 0; i < _destinations.length; i++)
                        Positioned(
                          left: lefts[i],
                          width: widths[i],
                          top: 0,
                          bottom: 0,
                          child: _DockButton(
                            destination: _destinations[i],
                            on: on[i],
                            selected: _destinations[i].$1 == widget.tab,
                            scaler: scaler,
                            onTap: () => widget.onOpen(_destinations[i].$1),
                          ),
                        ),
                    ],
                  );
                },
              ),
            ),
          ),
        ),
      ),
    );
  }
}

class _DockButton extends StatelessWidget {
  const _DockButton({
    required this.destination,
    required this.on,
    required this.selected,
    required this.scaler,
    required this.onTap,
  });

  final (int, IconData, IconData, String) destination;

  /// 0..1: how far the chip has arrived on this tab.
  final double on;
  final bool selected;
  final TextScaler scaler;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final (_, icon, selectedIcon, label) = destination;
    final color = Color.lerp(AppColors.muted, AppColors.night, Curves.easeIn.transform(on))!;
    // The label unrolls once the chip is mostly there.
    final reveal = Curves.easeOutCubic.transform(((on - 0.35) / 0.65).clamp(0.0, 1.0));
    return Tooltip(
      message: label,
      child: Semantics(
        selected: selected,
        button: true,
        label: label,
        excludeSemantics: true,
        child: Pressable(
          scale: 0.92,
          child: GestureDetector(
            behavior: HitTestBehavior.opaque,
            onTap: onTap,
            child: Center(
              child: FittedBox(
                fit: BoxFit.scaleDown,
                child: Row(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    Transform.scale(
                      scale: 1 + 0.06 * on,
                      child: Icon(on > 0.5 ? selectedIcon : icon, size: 22, color: color),
                    ),
                    ClipRect(
                      child: Align(
                        alignment: Alignment.centerLeft,
                        widthFactor: reveal,
                        child: Opacity(
                          opacity: reveal,
                          child: Padding(
                            padding: const EdgeInsets.only(left: 7, right: 2),
                            child: Text(
                              label,
                              maxLines: 1,
                              textScaler: scaler,
                              style: TextStyle(
                                fontFamily: AppFonts.text,
                                fontSize: 14,
                                fontWeight: FontWeight.w700,
                                letterSpacing: -0.1,
                                color: color,
                              ),
                            ),
                          ),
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

/// The same four places as a rail, for tablets and wide windows.
class _Rail extends ConsumerWidget {
  const _Rail({required this.tab, required this.onOpen});

  final int tab;
  final ValueChanged<int> onOpen;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    return NavigationRail(
      selectedIndex: tab,
      onDestinationSelected: onOpen,
      labelType: NavigationRailLabelType.all,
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
