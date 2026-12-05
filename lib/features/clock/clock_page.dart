import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../data/models/city.dart';
import '../../engine/scene_look.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../../widgets_sync/widget_sync.dart';
import '../cities/places_list.dart';
import '../lab/scene_lab_page.dart';
import '../share/share_sky.dart';
import 'city_clock_view.dart';
import 'page_pills.dart';

/// Home. Below 600 dp: one full-screen scene per place, swipe between them.
/// From 600 dp (tablets, unfolded foldables, wide split-screen): the scene on
/// the left and the places list on the right (design.md §6, §10).
class ClockPage extends ConsumerStatefulWidget {
  const ClockPage({super.key});

  @override
  ConsumerState<ClockPage> createState() => _ClockPageState();
}

class _ClockPageState extends ConsumerState<ClockPage> {
  PageController? _pages;
  late int _index = ref.read(focusIndexProvider);
  late final AppLifecycleListener _lifecycle;

  @override
  void initState() {
    super.initState();
    _lifecycle = AppLifecycleListener(
      onResume: () {
        WidgetSync.updateAll();
        ref.invalidate(ambientMotionProvider); // battery saver may have changed
      },
    );
    WidgetsBinding.instance.addPostFrameCallback((_) => WidgetSync.updateAll());
  }

  @override
  void dispose() {
    _lifecycle.dispose();
    _pages?.dispose();
    super.dispose();
  }

  void _goTo(int i) {
    setState(() => _index = i);
    ref.read(focusIndexProvider.notifier).set(i);
    final pages = _pages;
    if (pages != null && pages.hasClients) {
      MediaQuery.disableAnimationsOf(context)
          ? pages.jumpToPage(i)
          : pages.animateToPage(i, duration: const Duration(milliseconds: 280), curve: Curves.easeOutCubic);
    }
  }

  /// Long-press on a place shares its sky; debug builds open the Scene lab.
  VoidCallback _longPress(City city) => kDebugMode
      ? () => Navigator.of(context).push(MaterialPageRoute(builder: (_) => const SceneLabPage()))
      : () => shareSky(context, ref, city);

  @override
  Widget build(BuildContext context) {
    final saved = ref.watch(savedCitiesProvider);
    // Another tab (Places, Compare) picked a place: show it.
    ref.listen(focusIndexProvider, (_, i) {
      if (i == _index) return;
      setState(() => _index = i);
      if (_pages?.hasClients ?? false) _pages!.jumpToPage(i);
    });
    return Scaffold(
      body: saved.when(
        // Plain night while the saved list loads (a few ms): no spinner flash.
        loading: () => const ColoredBox(color: AppColors.night, child: SizedBox.expand()),
        error: (_, _) => const ColoredBox(color: AppColors.night, child: SizedBox.expand()),
        data: (cities) {
          if (cities.isEmpty) {
            return SafeArea(child: PlacesList(onSelect: (_) {}));
          }
          if (_index >= cities.length) _index = cities.length - 1;

          return LayoutBuilder(
            builder: (context, box) {
              if (box.maxWidth >= AppBreakpoints.twoPane) {
                _dropPageController();
                return _TwoPane(
                  index: _index,
                  scene: CityClockView(
                    key: ValueKey(cities[_index].id),
                    city: cities[_index],
                    index: _index,
                    count: cities.length,
                    onLongPress: _longPress(cities[_index]),
                    onNext: _index < cities.length - 1 ? () => _goTo(_index + 1) : null,
                    onPrevious: _index > 0 ? () => _goTo(_index - 1) : null,
                  ),
                  paneWidth: (box.maxWidth * 0.4).clamp(320.0, 480.0),
                  onSelect: _goTo,
                );
              }

              final pages = _pages ??= PageController(initialPage: _index);
              final pager = PageView.builder(
                controller: pages,
                // Keep the neighbours built so a swipe never waits on a layout.
                allowImplicitScrolling: true,
                itemCount: cities.length,
                onPageChanged: (i) {
                  setState(() => _index = i);
                  ref.read(focusIndexProvider.notifier).set(i);
                  HapticFeedback.selectionClick(); // a soft detent as each place settles
                },
                itemBuilder: (_, i) => CityClockView(
                  key: ValueKey(cities[i].id),
                  city: cities[i],
                  index: i,
                  count: cities.length,
                  onLongPress: _longPress(cities[i]),
                  onNext: i < cities.length - 1 ? () => _goTo(i + 1) : null,
                  onPrevious: i > 0 ? () => _goTo(i - 1) : null,
                  pager: pages,
                  active: i == _index,
                ),
              );
              // The dots sit above the pages, so the pill glides between places
              // instead of being swapped with each page.
              return Stack(
                fit: StackFit.expand,
                children: [
                  pager,
                  Positioned(
                    top: MediaQuery.paddingOf(context).top,
                    left: 0,
                    right: 0,
                    height: 48,
                    child: IgnorePointer(
                      child: Center(child: _Pills(pages: pages, city: cities[_index], index: _index, count: cities.length)),
                    ),
                  ),
                ],
              );
            },
          );
        },
      ),
    );
  }

  /// The PageView isn't in the tree in two-pane mode; drop its controller so
  /// it is recreated on the current place when the window narrows again.
  void _dropPageController() {
    final old = _pages;
    if (old == null) return;
    _pages = null;
    WidgetsBinding.instance.addPostFrameCallback((_) => old.dispose());
  }
}

class _TwoPane extends StatelessWidget {
  const _TwoPane({required this.index, required this.scene, required this.paneWidth, required this.onSelect});

  final int index;
  final Widget scene;
  final double paneWidth;
  final ValueChanged<int> onSelect;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Row(
      children: [
        Expanded(child: scene),
        SizedBox(
          width: paneWidth,
          child: Material(
            color: theme.colorScheme.surface,
            child: SafeArea(
              left: false,
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.stretch,
                children: [
                  Padding(
                    padding: const EdgeInsets.fromLTRB(AppSpace.l, AppSpace.m, AppSpace.m, AppSpace.s),
                    child: Row(
                      children: [
                        Expanded(child: Text('Places', style: theme.textTheme.headlineSmall)),
                        FilledButton.icon(
                          onPressed: () => showAddPlaceSheet(context),
                          icon: const Icon(Icons.add),
                          label: const Text('Add place'),
                        ),
                      ],
                    ),
                  ),
                  Expanded(
                    child: PlacesList(onSelect: onSelect, selectedIndex: index, bottomPadding: AppSpace.l),
                  ),
                ],
              ),
            ),
          ),
        ),
      ],
    );
  }
}

/// The pill row over the pager. Its own widget, so the sky colour it reads
/// (which changes while dragging through time) rebuilds only the dots.
class _Pills extends ConsumerWidget {
  const _Pills({required this.pages, required this.city, required this.index, required this.count});

  final PageController pages;
  final City city;
  final int index;
  final int count;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final light = ref.watch(sceneFrameProvider(city).select((f) => textOn(f.look.skyAt(0.15)).light));
    return AnimatedBuilder(
      animation: pages,
      builder: (context, _) => TweenAnimationBuilder<Color?>(
        tween: ColorTween(end: light ? AppColors.onDarkSky : AppColors.onLightSky),
        duration: const Duration(milliseconds: 420),
        builder: (context, color, _) => PagePills(
          page: pages.hasClients && pages.position.hasContentDimensions
              ? (pages.page ?? index.toDouble())
              : index.toDouble(),
          count: count,
          color: color ?? AppColors.onDarkSky,
        ),
      ),
    );
  }
}
