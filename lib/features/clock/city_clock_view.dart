import 'package:flutter/material.dart';
import 'package:flutter/physics.dart';
import 'package:flutter/semantics.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/calendar/festivals.dart';
import '../../core/solar/moon.dart';
import '../../core/solar/solar.dart';
import '../../core/time/city_time.dart';
import '../../core/time/time_format.dart';
import '../../data/models/city.dart';
import '../../data/models/settings.dart';
import '../../data/models/weather.dart';
import '../../engine/scene_look.dart';
import '../../engine/scene_view.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../../theme/motion.dart';
import '../../theme/sky_dot.dart';
import '../common/weather_icon.dart';
import 'page_pills.dart';
import 'place_details_sheet.dart';

/// One place, full screen: the living scene with one big time line at the
/// top and a placard at the bottom (design.md §6, "Clock (home)").
///
/// Only the time line rebuilds every second; the rest rebuilds once a minute.
class CityClockView extends ConsumerStatefulWidget {
  const CityClockView({
    super.key,
    required this.city,
    required this.index,
    required this.count,
    this.onLongPress,
    this.onNext,
    this.onPrevious,
    this.pager,
    this.active = true,
  });

  final City city;

  /// The page on screen: only it runs the sky's ambient motion.
  final bool active;

  /// The home PageView's controller: the landmark drifts at a slower pace
  /// than the page while swiping (parallax). Null in the two-pane layout.
  final PageController? pager;

  /// Position among the saved places, for the page dots.
  final int index;
  final int count;

  /// Long-press on the placard (sharing the scene).
  final VoidCallback? onLongPress;

  /// Semantic actions, so swiping is never the only way between places.
  final VoidCallback? onNext;
  final VoidCallback? onPrevious;

  @override
  ConsumerState<CityClockView> createState() => _CityClockViewState();
}

class _CityClockViewState extends ConsumerState<CityClockView> with SingleTickerProviderStateMixin {
  /// Height of the placard, so the diorama sits above it.
  double _placardHeight = 220;

  /// Whether [_placardHeight] has been measured yet, and for which screen.
  /// After the first measurement it only grows (until the screen size
  /// changes): the moon line coming and going at dusk, the weather line
  /// arriving, or the ruler swapping in while you drag would otherwise move
  /// and resize the landmark, which must stay put day and night.
  Size? _placardMeasuredFor;

  /// Where the time line's date ends, from the top of the screen.
  double _timeBottom = 0;

  // ---------------------------------------------------------- time travel
  // Dragging the sun along the day bar moves through time at one bar width
  // per day; a fling coasts on with friction; "Back to now" glides home.
  // The controller's value is the offset in minutes.
  late final AnimationController _travel = AnimationController.unbounded(vsync: this)
    ..addListener(() => _apply(_travel.value));
  double _dragMinutes = 0;
  int? _lastHour;
  bool _ticks = false; // hour haptics while the finger (or its fling) drives
  bool _dragging = false;

  static final double _lo = -TimeTravelNotifier.past.inMinutes.toDouble();
  static final double _hi = TimeTravelNotifier.future.inMinutes.toDouble();

  double get _offsetMinutes => ref.read(timeTravelProvider).offset.inMinutes.toDouble();
  bool get _still => MediaQuery.disableAnimationsOf(context) || ref.read(settingsProvider).reduceMotion;

  void _apply(double minutes) {
    final m = minutes.clamp(_lo, _hi);
    if (m != minutes && _travel.isAnimating) _travel.stop();
    ref.read(timeTravelProvider.notifier).setOffset(Duration(minutes: m.round()), fine: true);
    // A light tick for every hour crossed.
    final hour = (DateTime.now().millisecondsSinceEpoch ~/ 60000 + m.round()) ~/ 60;
    if (_ticks && _lastHour != null && hour != _lastHour) HapticFeedback.selectionClick();
    _lastHour = hour;
  }

  void _scrubStart() {
    _travel.stop();
    _dragMinutes = _offsetMinutes;
    _lastHour = null;
    _ticks = true;
    setState(() => _dragging = true);
    HapticFeedback.lightImpact();
    if (!ref.read(settingsProvider).scrubHintSeen) {
      ref.read(settingsProvider.notifier).update((s) => s.copyWith(scrubHintSeen: true));
    }
  }

  void _scrubBy(double dayFraction) {
    _dragMinutes = (_dragMinutes + dayFraction * 1440).clamp(_lo, _hi);
    _apply(_dragMinutes);
  }

  void _scrubEnd(double dayFractionsPerSecond) {
    setState(() => _dragging = false);
    final v = dayFractionsPerSecond * 1440; // minutes per second
    if (v.abs() < 240 || _still) return;
    _travel.value = _dragMinutes;
    _travel.animateWith(FrictionSimulation(0.12, _dragMinutes, v));
  }

  /// Glides to [minutes] (instantly with reduced motion).
  void _glideTo(double minutes) {
    _travel.stop();
    _ticks = false;
    final from = _offsetMinutes;
    if (_still || (minutes - from).abs() < 1) {
      _apply(minutes);
      return;
    }
    _travel.value = from;
    final ms = (320 + (minutes - from).abs() / 5).clamp(320, 900).round();
    _travel.animateTo(
      minutes,
      duration: Duration(milliseconds: ms),
      curve: Curves.easeInOutCubic,
    );
  }

  void _backToNow() {
    HapticFeedback.selectionClick();
    _glideTo(0);
  }

  @override
  void dispose() {
    _travel.dispose();
    super.dispose();
  }

  // ------------------------------------------------------------ swiping
  // Between places only the place changes: the sky stays where it is and
  // cross-fades into the next one, the landmark slides through like an
  // island passing a window, and the clock and placard stay put while their
  // words dissolve into the next place's. [d] is how far the pager is from
  // this page, -1..1 (0 on screen).

  double _d() {
    final pager = widget.pager;
    if (pager == null || _still || !pager.hasClients || !pager.position.hasContentDimensions) return 0;
    return ((pager.page ?? widget.index.toDouble()) - widget.index).clamp(-1.0, 1.0);
  }

  /// [key] keeps each wrapper's identity when siblings come and go (a scrim
  /// appears at dusk): without it the clock's UI would be remounted mid-drag.
  Widget _swipe(Widget child, Widget Function(double d, double width, Widget child) build, {Key? key}) {
    final pager = widget.pager;
    if (pager == null) return KeyedSubtree(key: key, child: child);
    return AnimatedBuilder(
      key: key,
      animation: pager,
      child: child,
      builder: (context, child) => build(_d(), MediaQuery.sizeOf(context).width, child!),
    );
  }

  /// The landmark moves at 65% of the page's speed, shrinking and dimming a
  /// little as it leaves.
  // Each wrapper builds the same widgets whatever [d] is: swapping the tree
  // would rebuild the page's state and drop a gesture in progress.
  // It also turns a little on a vertical axis as it goes, like a model on a
  // turntable, so the swipe has depth.
  Widget _parallax(Widget landmark) => _swipe(landmark, (d, w, child) {
    final a = d.abs();
    return FractionalTranslation(
      translation: Offset(d * 0.35, a * 0.03),
      child: Transform(
        alignment: Alignment.bottomCenter,
        transform: Matrix4.identity()
          ..setEntry(3, 2, 0.0011)
          ..rotateY(-d * 0.42),
        child: Transform.scale(
          scale: 1 - 0.1 * Curves.easeIn.transform(a),
          child: Opacity(opacity: (1 - 0.6 * a).clamp(0.0, 1.0), child: child),
        ),
      ),
    );
  });

  /// The sky holds still on screen; the incoming page's sky fades in over
  /// the outgoing one (pages later in the list paint on top).
  Widget _pinnedSky(Widget sky, {Key? key}) => _swipe(key: key, sky, (d, w, child) {
    final opacity = d.abs() >= 1 ? 0.0 : (d >= 0 ? 1.0 : Curves.easeInOut.transform(1 + d));
    return Transform.translate(
      offset: Offset(d * w, 0),
      child: Opacity(opacity: opacity, child: child),
    );
  });

  /// Words stay in place and dissolve: the outgoing set fades out early, the
  /// incoming set in late, with a small drift in the swipe's direction.
  Widget _pinnedUi(Widget ui) => _swipe(key: const ValueKey('ui'), ui, (d, w, child) {
    final v = 1 - d.abs();
    final opacity = Curves.easeOut.transform(((v - 0.4) / 0.6).clamp(0.0, 1.0));
    return IgnorePointer(
      ignoring: v < 0.5,
      child: Transform.translate(
        offset: Offset(d * w - d * 36, 0),
        child: Opacity(opacity: opacity, child: child),
      ),
    );
  });

  @override
  Widget build(BuildContext context) {
    final city = widget.city;
    final frame = ref.watch(sceneFrameProvider(city));
    final imagesAsync = ref.watch(sceneImagesProvider(city));
    final images = imagesAsync.value;
    final moment = ref.watch(weatherMomentProvider(city));
    final hintSeen = ref.watch(settingsProvider.select((s) => s.scrubHintSeen));
    final lab = ref.watch(sceneLabProvider);
    final travel = ref.watch(timeTravelProvider);
    // A landmark's name sits over the place name, but only while its own art
    // is on screen (not the stand-in town shown while it downloads). The line
    // is reserved as soon as the catalogue says there is one, so the scene
    // doesn't shift when the art arrives.
    // Only a place's own monument is named; a borrowed national one isn't.
    final bespoke = ref.watch(sceneAssetProvider(city)).value?.cityIds.contains(city.id) ?? false;
    final unit = ref.watch(settingsProvider).tempUnit;
    final use24h = MediaQuery.alwaysUse24HourFormatOf(context);
    final padding = MediaQuery.paddingOf(context);

    // Text colours are picked per region from the real sky (design.md §5).
    final top = textOn(frame.look.skyAt(0.15));
    final bottom = textOn(frame.look.skyAt(0.9));

    // Minute-level facts for the placard and the TalkBack sentence.
    final now = frame.utc;
    final local = cityTime(city, now);
    final midnight = cityMidnightUtc(city, now);
    final sun = ref.watch(sunEventsProvider((city: city, midnightUtc: midnight)));
    final offset = local.timeZoneOffset;
    final myOffset = DateTime.now().timeZoneOffset;
    final isLab = lab.offset != Duration.zero || lab.weather != null || lab.festival != null;

    final sentence = placeSentence(
      name: city.name,
      weekday: local.weekday,
      day: local.day,
      month: local.month,
      hour: local.hour,
      minute: local.minute,
      use24h: use24h,
      offset: offsetPhrase(offset, myOffset),
      moon: frame.look.night > 0.3 ? frame.moon.name : null,
      temperature: moment == null ? null : spokenTemp(moment.temperatureC, unit),
      condition: (lab.weather ?? moment?.condition)?.label,
      travel: travel.offset == Duration.zero ? null : travelLabel(travel.offset),
    );

    return AnnotatedRegion<SystemUiOverlayStyle>(
      value: AppTheme.overlayFor(lightIcons: top.light),
      child: Stack(
        fit: StackFit.expand,
        children: [
          SceneView(
            frame: frame,
            images: images,
            seedKey: city.id,
            reserveBottom: _placardHeight + padding.bottom + AppSpace.l,
            reserveTop: _timeBottom == 0 ? 0 : _timeBottom + AppSpace.s,
            loading: !imagesAsync.hasValue,
            wrapLandmark: _parallax,
            wrapSky: widget.pager == null ? null : _pinnedSky,
            ambient: widget.active && (ref.watch(ambientMotionProvider).value ?? false),
          ),
          if (top.scrim > 0)
            _pinnedSky(
              key: const ValueKey('scrim-top'),
              _Scrim(alignment: Alignment.topCenter, light: top.light, opacity: top.scrim),
            ),
          if (bottom.scrim > 0)
            _pinnedSky(
              key: const ValueKey('scrim-bottom'),
              _Scrim(alignment: Alignment.bottomCenter, light: bottom.light, opacity: bottom.scrim),
            ),
          // Text colours cross-fade when the sky flips between light and dark
          // (dawn and dusk, or while dragging through time).
          _pinnedUi(
            _SkyTween(
              light: top.light,
              builder: (topColors) => _SkyTween(
                light: bottom.light,
                builder: (bottomColors) => SafeArea(
                  child: LayoutBuilder(
                    builder: (context, box) {
                      final margin = AppSpace.margin(box.maxWidth);
                      return Column(
                        children: [
                          // Places, Compare and Settings live in the dock; the top
                          // only says where you are among your places.
                          // In the pager the dots live above the pages (they
                          // slide between places); in two panes they're here.
                          SizedBox(
                            height: 48,
                            child: widget.pager != null
                                ? null
                                : Center(
                                    child: PagePills(
                                      page: widget.index.toDouble(),
                                      count: widget.count,
                                      color: topColors.fg,
                                    ),
                                  ),
                          ),
                          Expanded(
                            child: CustomScrollView(
                              slivers: [
                                SliverFillRemaining(
                                  hasScrollBody: false,
                                  child: Padding(
                                    padding: EdgeInsets.fromLTRB(
                                      margin + AppSpace.s,
                                      AppSpace.s,
                                      margin + AppSpace.s,
                                      AppSpace.l,
                                    ),
                                    child: Column(
                                      crossAxisAlignment: CrossAxisAlignment.start,
                                      children: [
                                        // TalkBack reads the whole place as one sentence here.
                                        Semantics(
                                          container: true,
                                          label: sentence,
                                          excludeSemantics: true,
                                          customSemanticsActions: {
                                            if (widget.onNext != null)
                                              const CustomSemanticsAction(label: 'Next place'): widget.onNext!,
                                            if (widget.onPrevious != null)
                                              const CustomSemanticsAction(label: 'Previous place'): widget.onPrevious!,
                                          },
                                          child: _BottomReporter(
                                            onBottom: (y) {
                                              if ((y - _timeBottom).abs() > 1) setState(() => _timeBottom = y);
                                            },
                                            child: _TimeLine(
                                              city: city,
                                              width: box.maxWidth,
                                              colors: topColors,
                                              use24h: use24h,
                                              travel: travel.offset == Duration.zero
                                                  ? null
                                                  : travelLabel(travel.offset),
                                            ),
                                          ),
                                        ),
                                        // Back to now: appears as soon as you leave the present.
                                        AnimatedSize(
                                          duration: const Duration(milliseconds: 240),
                                          curve: Curves.easeOutCubic,
                                          alignment: Alignment.topLeft,
                                          child: AnimatedSwitcher(
                                            duration: const Duration(milliseconds: 200),
                                            child: travel.offset == Duration.zero || _dragging
                                                ? const SizedBox(width: double.infinity)
                                                : Padding(
                                                    padding: const EdgeInsets.only(top: AppSpace.m),
                                                    child: Pressable(
                                                      child: _NowPill(colors: topColors, onTap: _backToNow),
                                                    ),
                                                  ),
                                          ),
                                        ),
                                        const Spacer(),
                                        _SizeReporter(
                                          onSize: (s) {
                                            final screen = MediaQuery.sizeOf(context);
                                            final fresh = _placardMeasuredFor != screen;
                                            if (fresh || s.height > _placardHeight + 1) {
                                              setState(() {
                                                _placardMeasuredFor = screen;
                                                _placardHeight = s.height;
                                              });
                                            }
                                          },
                                          // The ruler and the placard cross-fade and slide.
                                          child: AnimatedSwitcher(
                                            duration: _still ? Duration.zero : const Duration(milliseconds: 260),
                                            switchInCurve: Curves.easeOutCubic,
                                            switchOutCurve: Curves.easeInCubic,
                                            layoutBuilder: (current, previous) => Stack(
                                              alignment: Alignment.bottomCenter,
                                              children: [...previous, ?current],
                                            ),
                                            transitionBuilder: (child, anim) => FadeTransition(
                                              opacity: anim,
                                              child: SlideTransition(
                                                position: Tween(
                                                  begin: const Offset(0, 0.06),
                                                  end: Offset.zero,
                                                ).animate(anim),
                                                child: child,
                                              ),
                                            ),
                                            child: Semantics(
                                              key: const ValueKey('placard'),
                                              button: true,
                                              label: 'Sun, moon and hourly weather for ${city.name}',
                                              // Not excludeSemantics: the day bar inside is a
                                              // slider TalkBack users can adjust (P1-06).
                                              explicitChildNodes: true,
                                              child: GestureDetector(
                                                behavior: HitTestBehavior.opaque,
                                                onTap: () => showPlaceDetails(context, city),
                                                onLongPress: widget.onLongPress,
                                                child: _Placard(
                                                  city: city,
                                                  landmark: bespoke ? (images?.landmark ?? '') : null,
                                                  arrived: widget.active,
                                                  colors: bottomColors,
                                                  offsetText: _offsetText(offset, myOffset),
                                                  weather: moment,
                                                  unit: unit,
                                                  forcedWeather: lab.weather,
                                                  forcedFestival: lab.festival,
                                                  moon: frame.look.night > 0.3 ? frame.moon.name : null,
                                                  sun: sun,
                                                  midnightUtc: midnight,
                                                  nowUtc: now,
                                                  use24h: use24h,
                                                  isLab: isLab,
                                                  scrubber: _ScrubCallbacks(
                                                    active: _dragging,
                                                    showHint: !hintSeen && travel.offset == Duration.zero,
                                                    onStart: _scrubStart,
                                                    onDelta: _scrubBy,
                                                    onEnd: _scrubEnd,
                                                    // Lands on the quarter hour nearest the tap.
                                                    onTapAt: (from, to) => _glideTo(
                                                      _offsetMinutes +
                                                          (to * 1440 / 15).round() * 15 -
                                                          (from * 1440).floorToDouble(),
                                                    ),
                                                    onStep: (hours) => _glideTo(_offsetMinutes + hours * 60),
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
                              ],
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
        ],
      ),
    );
  }

  static String _offsetText(Duration city, Duration mine) {
    final s = offsetLabel(city, mine);
    return s == 'Same time' ? 'Same time as you' : s;
  }
}

class _SkyColors {
  final Color fg;
  final Color fg2;
  final bool light;

  /// 0 = dark text on a light sky, 1 = light text on a dark sky.
  final double t;
  const _SkyColors(this.fg, this.fg2, this.light, this.t);

  factory _SkyColors.at(double t) => _SkyColors(
    Color.lerp(AppColors.onLightSky, AppColors.onDarkSky, t)!,
    Color.lerp(AppColors.onLightSky2, AppColors.onDarkSky2, t)!,
    t >= 0.5,
    t,
  );

  List<Shadow> get shadow => [Shadow(color: Colors.black.withValues(alpha: 0.15 * t), blurRadius: 12)];
}

/// Animates text colours between the light-sky and dark-sky sets.
class _SkyTween extends StatelessWidget {
  const _SkyTween({required this.light, required this.builder});

  final bool light;
  final Widget Function(_SkyColors colors) builder;

  @override
  Widget build(BuildContext context) {
    return TweenAnimationBuilder<double>(
      tween: Tween(end: light ? 1 : 0),
      duration: MediaQuery.disableAnimationsOf(context) ? Duration.zero : const Duration(milliseconds: 420),
      curve: Curves.easeInOut,
      builder: (_, t, _) => builder(_SkyColors.at(t)),
    );
  }
}

/// "Back to now", shown while time-travelling.
class _NowPill extends StatelessWidget {
  const _NowPill({required this.colors, required this.onTap});

  final _SkyColors colors;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final bg = colors.light ? Colors.white.withValues(alpha: 0.16) : Colors.black.withValues(alpha: 0.08);
    return Material(
      color: bg,
      shape: const StadiumBorder(),
      clipBehavior: Clip.antiAlias,
      child: InkWell(
        onTap: onTap,
        child: ConstrainedBox(
          constraints: const BoxConstraints(minHeight: 44),
          child: Padding(
            padding: const EdgeInsets.symmetric(horizontal: AppSpace.m),
            child: Row(
              mainAxisSize: MainAxisSize.min,
              children: [
                Icon(Icons.restore_rounded, size: 20, color: colors.fg),
                const SizedBox(width: AppSpace.s),
                Text(
                  'Back to now',
                  style: TextStyle(fontSize: 15, fontWeight: FontWeight.w600, color: colors.fg),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}

/// What the day bar needs to act as the time scrubber.
class _ScrubCallbacks {
  const _ScrubCallbacks({
    required this.active,
    required this.showHint,
    required this.onStart,
    required this.onDelta,
    required this.onEnd,
    required this.onTapAt,
    required this.onStep,
  });

  final bool active;
  final bool showHint;
  final VoidCallback onStart;

  /// Drag distance as a fraction of the bar (one bar = one day).
  final ValueChanged<double> onDelta;

  /// Release velocity in bars per second.
  final ValueChanged<double> onEnd;

  /// Tap on the bar: glide from the current fraction to the tapped one.
  final void Function(double from, double to) onTapAt;

  /// TalkBack: an hour earlier or later.
  final ValueChanged<int> onStep;
}

/// Soft veil behind text when the sky alone can't reach 4.5:1.
class _Scrim extends StatelessWidget {
  const _Scrim({required this.alignment, required this.light, required this.opacity});

  final Alignment alignment;
  final bool light;
  final double opacity;

  @override
  Widget build(BuildContext context) {
    final c = light ? Colors.black : Colors.white;
    final top = alignment == Alignment.topCenter;
    return IgnorePointer(
      child: Align(
        alignment: alignment,
        child: FractionallySizedBox(
          heightFactor: 0.45,
          widthFactor: 1,
          child: DecoratedBox(
            decoration: BoxDecoration(
              gradient: LinearGradient(
                begin: top ? Alignment.topCenter : Alignment.bottomCenter,
                end: top ? Alignment.bottomCenter : Alignment.topCenter,
                colors: [
                  c.withValues(alpha: opacity),
                  c.withValues(alpha: 0),
                ],
                stops: const [0.55, 1],
              ),
            ),
          ),
        ),
      ),
    );
  }
}

/// The big time line. Rebuilds every second, on its own.
class _TimeLine extends ConsumerWidget {
  const _TimeLine({required this.city, required this.width, required this.colors, required this.use24h, this.travel});

  final City city;
  final double width;
  final _SkyColors colors;
  final bool use24h;

  /// "3 h ago" while time-travelling, shown in place of the seconds.
  final String? travel;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final offset = ref.watch(timeOffsetProvider);
    final now = (ref.watch(secondProvider).value ?? DateTime.now()).toUtc().add(offset);
    final t = cityTime(city, now);
    // Scales with the window, not with the font-size setting (design.md §9).
    final size = (width * 0.29).clamp(72.0, 132.0);

    final big = TextStyle(
      fontFamily: AppFonts.display,
      fontFeatures: AppFonts.tabular,
      fontWeight: FontWeight.w400,
      fontSize: size,
      height: 0.95,
      letterSpacing: -size * 0.03,
      color: colors.fg,
      shadows: colors.shadow,
    );
    final small = TextStyle(
      fontFamily: AppFonts.display,
      fontFeatures: AppFonts.tabular,
      fontSize: 24,
      height: 1,
      color: colors.fg2,
      shadows: colors.shadow,
    );

    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Row(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            // Shrinks rather than overflows in very narrow windows (split-screen).
            Flexible(
              child: FittedBox(
                fit: BoxFit.scaleDown,
                alignment: Alignment.topLeft,
                // Digits roll as the minute turns, and quickly (forwards or
                // backwards) while dragging through time.
                child: _SkyClock(
                  label: clockLabel(t.hour, t.minute, use24h: use24h),
                  style: big,
                  order: now.millisecondsSinceEpoch ~/ 60000,
                  fast: travel != null,
                  day: solarPosition(now, city.lat, city.lon).elevation > -4,
                ),
              ),
            ),
            const SizedBox(width: 6),
            Padding(
              padding: EdgeInsets.only(top: size * 0.1),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  if (travel == null)
                    RollingText(
                      twoDigits(t.second),
                      style: small,
                      duration: const Duration(milliseconds: 300),
                      textScaler: TextScaler.noScaling,
                    ),
                  if (!use24h) ...[
                    const SizedBox(height: 6),
                    Text(amPm(t.hour), style: small.copyWith(fontSize: 15), textScaler: TextScaler.noScaling),
                  ],
                ],
              ),
            ),
          ],
        ),
        const SizedBox(height: AppSpace.s),
        Text(
          ['${weekdayNames[t.weekday - 1]}, ${t.day} ${monthNames[t.month - 1]}', ?travel].join(' · '),
          style: TextStyle(fontSize: 17, fontWeight: FontWeight.w500, color: colors.fg2, shadows: colors.shadow),
        ),
      ],
    );
  }
}

/// "4:18" with HourScape's mark in it: the colon's top dot is the sky dot,
/// lamplight while the sun is up there, moonlight after dark.
class _SkyClock extends StatelessWidget {
  const _SkyClock({
    required this.label,
    required this.style,
    required this.order,
    required this.fast,
    required this.day,
  });

  final String label;
  final TextStyle style;
  final int order;
  final bool fast;
  final bool day;

  @override
  Widget build(BuildContext context) {
    final i = label.indexOf(':');
    final duration = Duration(milliseconds: fast ? 200 : 380);
    Widget part(String s) =>
        RollingText(s, style: style, order: order, duration: duration, textScaler: TextScaler.noScaling);
    if (i < 0) return part(label);

    // Split the colon between its dots: they sit about 0.47 and 0.05 of the
    // font size above the baseline, so 0.27 is safely between them.
    final size = style.fontSize ?? 14;
    final tp = TextPainter(
      text: TextSpan(text: ':', style: style),
      textDirection: TextDirection.ltr,
      textScaler: TextScaler.noScaling,
    )..layout();
    final split = ((tp.computeDistanceToActualBaseline(TextBaseline.alphabetic) - size * 0.27) / tp.height).clamp(
      0.0,
      1.0,
    );
    tp.dispose();
    final tint = SkyDot.tint(day: day);
    final fg = style.color ?? Colors.white;

    // The whole string sizes the clock and is what TalkBack reads; the
    // parts are drawn over it.
    return Stack(
      clipBehavior: Clip.none,
      children: [
        Opacity(
          opacity: 0,
          child: Text(label, style: style, textScaler: TextScaler.noScaling, maxLines: 1),
        ),
        Positioned(
          left: 0,
          top: 0,
          child: ExcludeSemantics(
            child: Row(
              mainAxisSize: MainAxisSize.min,
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                part(label.substring(0, i)),
                Stack(
                  children: [
                    // The shadow alone, then the dots, tinted.
                    Text(
                      ':',
                      style: style.copyWith(color: Colors.transparent),
                      textScaler: TextScaler.noScaling,
                    ),
                    TweenAnimationBuilder<Color?>(
                      tween: ColorTween(end: tint),
                      duration: const Duration(milliseconds: 400),
                      builder: (_, c, child) => ShaderMask(
                        blendMode: BlendMode.srcIn,
                        shaderCallback: (r) => LinearGradient(
                          begin: Alignment.topCenter,
                          end: Alignment.bottomCenter,
                          colors: [c ?? tint, c ?? tint, fg, fg],
                          stops: [0, split, split, 1],
                        ).createShader(r),
                        child: child,
                      ),
                      child: Text(
                        ':',
                        style: style.copyWith(shadows: const []),
                        textScaler: TextScaler.noScaling,
                      ),
                    ),
                  ],
                ),
                part(label.substring(i + 1)),
              ],
            ),
          ),
        ),
      ],
    );
  }
}

class _Placard extends StatelessWidget {
  const _Placard({
    required this.city,
    required this.landmark,
    required this.arrived,
    required this.colors,
    required this.offsetText,
    required this.weather,
    required this.unit,
    required this.forcedWeather,
    required this.forcedFestival,
    required this.moon,
    required this.sun,
    required this.midnightUtc,
    required this.nowUtc,
    required this.use24h,
    required this.isLab,
    required this.scrubber,
  });

  final City city;
  final _SkyColors colors;
  final String offsetText;

  /// The monument's name ('' while its art is still coming); null for places
  /// without one, which get no line at all.
  final String? landmark;

  /// True while this is the page on screen: the name writes itself in on
  /// each arrival.
  final bool arrived;

  /// Weather at the shown moment (live, past or forecast).
  final WeatherMoment? weather;
  final _ScrubCallbacks scrubber;
  final TempUnit unit;
  final WeatherCondition? forcedWeather;

  /// Scene lab: the holiday previewed on every place (null: the calendar).
  final Festival? forcedFestival;
  final String? moon;
  final SunEvents sun;
  final DateTime midnightUtc;
  final DateTime nowUtc;
  final bool use24h;
  final bool isLab;

  String _hm(DateTime utc) {
    final t = cityTime(city, utc);
    final hm = clockLabel(t.hour, t.minute, use24h: use24h);
    return use24h ? hm : '$hm ${amPm(t.hour)}';
  }

  @override
  Widget build(BuildContext context) {
    final detail = TextStyle(fontSize: 15, fontWeight: FontWeight.w500, color: colors.fg, shadows: colors.shadow);
    final muted = TextStyle(fontSize: 15, color: colors.fg2, shadows: colors.shadow);
    final condition = forcedWeather ?? weather?.condition;
    final night = moon != null;

    final rise = sun.sunrise, set = sun.sunset;
    final String riseText, setText;
    if (rise != null && set != null) {
      riseText = 'Sunrise ${_hm(rise)}';
      setText = 'Sunset ${_hm(set)}';
    } else {
      // Polar day or night: no sunrise or sunset in this local day.
      final up = solarPosition(sun.solarNoon, city.lat, city.lon).elevation > 0;
      riseText = up ? 'Sun up all day' : 'No sunrise today';
      setText = '';
    }

    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      mainAxisSize: MainAxisSize.min,
      children: [
        // The text is summarised by the placard's button label; only the
        // day bar (a slider) stays reachable on its own.
        ExcludeSemantics(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            mainAxisSize: MainAxisSize.min,
            children: [
              if (landmark case final name?)
                _LandmarkCaption(key: ValueKey('$name$arrived'), name: name, colors: colors),
              _Arrive(
                play: arrived,
                child: Text(
                  city.name,
                  maxLines: 2,
                  overflow: TextOverflow.ellipsis,
                  style: TextStyle(
                    fontFamily: AppFonts.display,
                    fontSize: 40,
                    height: 1.1,
                    fontWeight: FontWeight.w500,
                    letterSpacing: -0.5,
                    color: colors.fg,
                    shadows: colors.shadow,
                  ),
                ),
              ),
              const SizedBox(height: AppSpace.xs),
              Text('${city.country} · $offsetText', style: muted),
              // P3-03: the place's holiday, matching the decorations in the scene.
              if (forcedFestival ?? festivalFor(city, nowUtc) case final fest?) ...[
                const SizedBox(height: AppSpace.xs),
                Row(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    Icon(Icons.celebration_outlined, size: 16, color: colors.fg, shadows: colors.shadow),
                    const SizedBox(width: 6),
                    Flexible(child: Text('${fest.greeting} · ${fest.title}', style: detail)),
                  ],
                ),
              ],
              const SizedBox(height: AppSpace.m),
              // Always one line tall, so the placard (and the landmark above
              // it) keeps its size whether or not there is weather or a moon.
              ConstrainedBox(
                constraints: const BoxConstraints(minHeight: 24),
                child: Wrap(
                spacing: 18,
                runSpacing: AppSpace.s,
                children: [
                  if (weather != null || forcedWeather != null)
                    // Cross-fades as the weather changes while dragging.
                    AnimatedSwitcher(
                      duration: const Duration(milliseconds: 180),
                      layoutBuilder: (current, previous) =>
                          Stack(alignment: Alignment.centerLeft, children: [...previous, ?current]),
                      child: _IconText(
                        key: ValueKey('${condition!.name}$night'),
                        icon: weatherIcon(condition, night: night),
                        text: weather != null && forcedWeather == null
                            ? '${formatTemp(weather!.temperatureC, unit)} ${condition.label}'
                            : condition.label,
                        style: detail,
                      ),
                    ),
                  if (moon != null) _IconText(icon: Icons.dark_mode_outlined, text: moon!, style: detail),
                  if (isLab) _IconText(icon: Icons.tune_rounded, text: 'Scene lab', style: detail),
                ],
              ),
              ),
              const SizedBox(height: AppSpace.m),
              Row(
                mainAxisAlignment: MainAxisAlignment.spaceBetween,
                children: [
                  Flexible(
                    child: Text(riseText, style: muted.copyWith(fontSize: 13, fontFeatures: AppFonts.tabular)),
                  ),
                  if (setText.isNotEmpty)
                    Flexible(
                      child: Text(setText, style: muted.copyWith(fontSize: 13, fontFeatures: AppFonts.tabular)),
                    ),
                ],
              ),
            ],
          ),
        ),
        _DayScrubber(
          rise: rise == null ? null : dayFraction(midnightUtc, rise),
          set: set == null ? null : dayFraction(midnightUtc, set),
          now: dayFraction(midnightUtc, nowUtc),
          allDay: rise == null && set == null && riseText == 'Sun up all day',
          colors: colors,
          callbacks: scrubber,
          timeText: _hm(nowUtc),
          placeName: city.name,
          moonPhase: moonPhase(nowUtc),
        ),
        ExcludeSemantics(
          child: AnimatedSize(
            duration: const Duration(milliseconds: 240),
            curve: Curves.easeOutCubic,
            alignment: Alignment.topLeft,
            child: scrubber.showHint
                ? Padding(
                    padding: const EdgeInsets.only(top: 2),
                    child: Row(
                      children: [
                        Icon(Icons.swipe_rounded, size: 16, color: colors.fg2),
                        const SizedBox(width: 6),
                        Flexible(
                          child: Text(
                            'Drag the dot to see other hours and the forecast',
                            style: muted.copyWith(fontSize: 13),
                          ),
                        ),
                      ],
                    ),
                  )
                : const SizedBox(width: double.infinity),
          ),
        ),
      ],
    );
  }
}

/// Writes its child in from the left (a soft-edged wipe with a small lift)
/// each time [play] turns on: the place name on arriving at a page.
class _Arrive extends StatefulWidget {
  const _Arrive({required this.play, required this.child});

  final bool play;
  final Widget child;

  @override
  State<_Arrive> createState() => _ArriveState();
}

class _ArriveState extends State<_Arrive> with SingleTickerProviderStateMixin {
  late final AnimationController _c = AnimationController(
    vsync: this,
    duration: const Duration(milliseconds: 700),
    value: 1,
  );

  @override
  void didUpdateWidget(_Arrive old) {
    super.didUpdateWidget(old);
    if (widget.play && !old.play && !AppMotion.reduced(context)) _c.forward(from: 0);
  }

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) => AnimatedBuilder(
    animation: _c,
    child: widget.child,
    builder: (context, child) {
      final v = Curves.easeOutCubic.transform(_c.value);
      // Same shape whatever v is, so the text below never remounts.
      final edge = v * 1.3;
      return ShaderMask(
        blendMode: BlendMode.dstIn,
        shaderCallback: (r) => LinearGradient(
          colors: const [Colors.white, Colors.white, Color(0x00FFFFFF)],
          stops: [0, (edge - 0.3).clamp(0.0, 1.0), edge.clamp(0.0, 1.0)],
        ).createShader(r),
        child: Transform.translate(offset: Offset(0, 5 * (1 - v)), child: child),
      );
    },
  );
}

/// The monument's name, quiet, over the place name: a short rule draws
/// itself, then the words fade up beside it, like a museum caption.
class _LandmarkCaption extends StatelessWidget {
  const _LandmarkCaption({super.key, required this.name, required this.colors});

  final String name;
  final _SkyColors colors;

  @override
  Widget build(BuildContext context) {
    final style = TextStyle(
      fontSize: 13,
      height: 1.2,
      fontWeight: FontWeight.w600,
      letterSpacing: 0.3,
      color: colors.fg2,
      shadows: colors.shadow,
    );
    return Padding(
      padding: const EdgeInsets.only(bottom: 6),
      // Holds its height while empty so nothing moves when the name appears.
      child: SizedBox(
        height: 16 * MediaQuery.textScalerOf(context).clamp(maxScaleFactor: 1.3).scale(1),
        child: name.isEmpty
            ? null
            : TweenAnimationBuilder<double>(
                key: ValueKey(name),
                tween: Tween(begin: 0, end: 1),
                duration: AppMotion.of(context, const Duration(milliseconds: 900)),
                builder: (context, t, _) {
                  final rule = Curves.easeOutCubic.transform((t / 0.55).clamp(0.0, 1.0));
                  final words = Curves.easeOutCubic.transform(((t - 0.3) / 0.7).clamp(0.0, 1.0));
                  return Row(
                    children: [
                      Container(width: 16 * rule, height: 1.2, color: colors.fg2.withValues(alpha: 0.8)),
                      SizedBox(width: 8 * rule),
                      Flexible(
                        child: Opacity(
                          opacity: words,
                          child: Transform.translate(
                            offset: Offset(6 * (1 - words), 0),
                            child: Text(
                              name,
                              maxLines: 1,
                              overflow: TextOverflow.ellipsis,
                              textScaler: MediaQuery.textScalerOf(context).clamp(maxScaleFactor: 1.3),
                              style: style,
                            ),
                          ),
                        ),
                      ),
                    ],
                  );
                },
              ),
      ),
    );
  }
}

class _IconText extends StatelessWidget {
  const _IconText({super.key, required this.icon, required this.text, required this.style});

  final IconData icon;
  final String text;
  final TextStyle style;

  @override
  Widget build(BuildContext context) {
    return Row(
      mainAxisSize: MainAxisSize.min,
      children: [
        Icon(icon, size: 18, color: style.color, shadows: style.shadows),
        const SizedBox(width: 6),
        Flexible(child: Text(text, style: style)),
      ],
    );
  }
}

/// The local day as a track with a draggable sun: drag to move through time
/// (one bar width = one day), fling to coast, tap a spot to glide there.
/// A 48 dp tall touch area around the 6 dp track.
class _DayScrubber extends StatelessWidget {
  const _DayScrubber({
    required this.rise,
    required this.set,
    required this.now,
    required this.allDay,
    required this.colors,
    required this.callbacks,
    required this.timeText,
    required this.placeName,
    required this.moonPhase,
  });

  final MoonPhase moonPhase;
  final double? rise;
  final double? set;
  final double now;
  final bool allDay;
  final _SkyColors colors;
  final _ScrubCallbacks callbacks;
  final String timeText;
  final String placeName;

  @override
  Widget build(BuildContext context) {
    return Semantics(
      slider: true,
      label: 'Time in $placeName',
      value: timeText,
      increasedValue: 'One hour later',
      decreasedValue: 'One hour earlier',
      onIncrease: () => callbacks.onStep(1),
      onDecrease: () => callbacks.onStep(-1),
      // Width is read at touch time: a LayoutBuilder here would break the
      // intrinsic sizing SliverFillRemaining does on the placard.
      child: Builder(
        builder: (context) {
          double w() => (context.size?.width ?? 1).clamp(1.0, double.infinity);
          return GestureDetector(
            behavior: HitTestBehavior.opaque,
            onHorizontalDragStart: (_) => callbacks.onStart(),
            onHorizontalDragUpdate: (d) => callbacks.onDelta((d.primaryDelta ?? 0) / w()),
            onHorizontalDragEnd: (d) => callbacks.onEnd((d.primaryVelocity ?? 0) / w()),
            onHorizontalDragCancel: () => callbacks.onEnd(0),
            onTapUp: (d) => callbacks.onTapAt(now, (d.localPosition.dx / w()).clamp(0.0, 1.0)),
            child: TweenAnimationBuilder<double>(
              tween: Tween(end: callbacks.active ? 1 : 0),
              duration: const Duration(milliseconds: 160),
              curve: Curves.easeOut,
              builder: (_, grow, _) => SizedBox(
                height: 48,
                width: double.infinity,
                child: CustomPaint(
                  painter: _DayBarPainter(
                    rise: rise,
                    set: set,
                    now: now,
                    allDay: allDay,
                    fg: colors.fg,
                    ring: colors.light ? Colors.black.withValues(alpha: 0.25) : Colors.white.withValues(alpha: 0.5),
                    grow: grow,
                    moon: moonPhase,
                  ),
                ),
              ),
            ),
          );
        },
      ),
    );
  }
}

/// Local day as a track, daylight in lamplight, and the sky dot for now:
/// the sun while it is up, the moon in its phase after dark.
class _DayBarPainter extends CustomPainter {
  _DayBarPainter({
    required this.rise,
    required this.set,
    required this.now,
    required this.allDay,
    required this.fg,
    required this.ring,
    required this.moon,
    this.grow = 0,
  });

  final MoonPhase moon;

  bool get _day {
    if (allDay) return true;
    final a = rise, b = set;
    if (a == null || b == null) return false;
    return a < b ? now >= a && now <= b : now >= a || now <= b;
  }

  final double? rise;
  final double? set;
  final double now;
  final bool allDay;
  final Color fg;
  final Color ring;

  /// 0..1: the sun swells while it is being dragged.
  final double grow;

  @override
  void paint(Canvas canvas, Size size) {
    final cy = size.height / 2;
    const h = 6.0;
    final track = RRect.fromRectAndRadius(Rect.fromLTWH(0, cy - h / 2, size.width, h), const Radius.circular(3));
    canvas.drawRRect(track, Paint()..color = fg.withValues(alpha: 0.25));

    final day = Paint()..color = AppColors.accent;
    if (allDay) {
      canvas.drawRRect(track, day);
    } else if (rise != null && set != null) {
      final a = (rise! < set! ? rise! : set!) * size.width;
      final b = (rise! < set! ? set! : rise!) * size.width;
      canvas.drawRRect(
        RRect.fromRectAndRadius(Rect.fromLTRB(a, cy - h / 2, b, cy + h / 2), const Radius.circular(3)),
        day,
      );
    }

    final x = now * size.width;
    if (grow > 0) {
      canvas.drawCircle(Offset(x, cy), 22 * grow, Paint()..color = fg.withValues(alpha: 0.14 * grow));
    }
    SkyDot.paint(canvas, Offset(x, cy), 8 + 3 * grow, day: _day, moon: moon, ring: ring);
  }

  @override
  bool shouldRepaint(_DayBarPainter old) =>
      old.rise != rise ||
      old.set != set ||
      old.now != now ||
      old.fg != fg ||
      old.ring != ring ||
      old.allDay != allDay ||
      old.grow != grow ||
      old.moon.age != moon.age;
}

/// Reports its child's size after layout (used to keep the diorama above the
/// placard at any text size).
/// Reports where its child ends, measured from the top of the page (the
/// scene's canvas starts there too). Used to keep the landmark below the
/// clock on short screens.
class _BottomReporter extends StatefulWidget {
  const _BottomReporter({required this.onBottom, required this.child});

  final ValueChanged<double> onBottom;
  final Widget child;

  @override
  State<_BottomReporter> createState() => _BottomReporterState();
}

class _BottomReporterState extends State<_BottomReporter> {
  @override
  Widget build(BuildContext context) {
    WidgetsBinding.instance.addPostFrameCallback((_) {
      if (!mounted) return;
      final box = context.findRenderObject();
      final page = context.findAncestorStateOfType<_CityClockViewState>()?.context.findRenderObject();
      if (box is RenderBox && page is RenderBox && box.hasSize && page.attached) {
        widget.onBottom(box.localToGlobal(Offset(0, box.size.height), ancestor: page).dy);
      }
    });
    return widget.child;
  }
}

class _SizeReporter extends StatefulWidget {
  const _SizeReporter({required this.onSize, required this.child});

  final ValueChanged<Size> onSize;
  final Widget child;

  @override
  State<_SizeReporter> createState() => _SizeReporterState();
}

class _SizeReporterState extends State<_SizeReporter> {
  Size? _last;

  @override
  Widget build(BuildContext context) {
    WidgetsBinding.instance.addPostFrameCallback((_) {
      if (!mounted) return;
      final size = context.size;
      if (size != null && size != _last) {
        _last = size;
        widget.onSize(size);
      }
    });
    return widget.child;
  }
}
