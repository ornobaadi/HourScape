import 'package:flutter/material.dart';
import 'package:flutter/semantics.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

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
import '../common/weather_icon.dart';
import 'place_details_sheet.dart';
import 'time_ruler.dart';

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
    required this.onOpenLab,
    this.onOpenPlaces,
    this.onNext,
    this.onPrevious,
  });

  final City city;

  /// Position among the saved places, for the page dots.
  final int index;
  final int count;

  final VoidCallback onOpenLab;

  /// Null hides the Places button (the two-pane layout shows the list already).
  final VoidCallback? onOpenPlaces;

  /// Semantic actions, so swiping is never the only way between places.
  final VoidCallback? onNext;
  final VoidCallback? onPrevious;

  @override
  ConsumerState<CityClockView> createState() => _CityClockViewState();
}

class _CityClockViewState extends ConsumerState<CityClockView> {
  /// Height of the placard, so the diorama sits above it.
  double _placardHeight = 220;

  @override
  Widget build(BuildContext context) {
    final city = widget.city;
    final frame = ref.watch(sceneFrameProvider(city));
    final images = ref.watch(sceneImagesProvider(city)).value;
    final wx = ref.watch(weatherProvider(city)).value;
    final lab = ref.watch(sceneLabProvider);
    final travel = ref.watch(timeTravelProvider);
    final unit = ref.watch(settingsProvider).tempUnit;
    final places = ref.watch(savedCitiesProvider).value ?? [city];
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
    final isLab = lab.offset != Duration.zero || lab.weather != null;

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
      temperature: wx == null ? null : spokenTemp(wx.temperatureC, unit),
      condition: (lab.weather ?? wx?.condition)?.label,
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
          ),
          if (top.scrim > 0) _Scrim(alignment: Alignment.topCenter, light: top.light, opacity: top.scrim),
          if (bottom.scrim > 0)
            _Scrim(alignment: Alignment.bottomCenter, light: bottom.light, opacity: bottom.scrim),
          SafeArea(
            child: LayoutBuilder(
              builder: (context, box) {
                final margin = AppSpace.margin(box.maxWidth);
                return Column(
                  children: [
                    _TopBar(
                      color: _fg(top),
                      index: widget.index,
                      count: widget.count,
                      onOpenPlaces: widget.onOpenPlaces,
                      travelOpen: travel.open,
                      onTimeTravel: () {
                        final n = ref.read(timeTravelProvider.notifier);
                        travel.open ? n.close() : n.open();
                      },
                    ),
                    Expanded(
                      child: CustomScrollView(
                          slivers: [
                            SliverFillRemaining(
                              hasScrollBody: false,
                              child: Padding(
                                padding: EdgeInsets.fromLTRB(margin + AppSpace.s, AppSpace.s, margin + AppSpace.s, AppSpace.l),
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
                                      child: _TimeLine(
                                        city: city,
                                        width: box.maxWidth,
                                        colors: _colors(top),
                                        use24h: use24h,
                                        travel: travel.offset == Duration.zero ? null : travelLabel(travel.offset),
                                      ),
                                    ),
                                    const Spacer(),
                                    _SizeReporter(
                                      onSize: (s) {
                                        if ((s.height - _placardHeight).abs() > 1) {
                                          setState(() => _placardHeight = s.height);
                                        }
                                      },
                                      child: travel.open
                                          ? TimeRuler(places: places, focus: city)
                                          : Semantics(
                                              button: true,
                                              label: 'Sun, moon and hourly weather for ${city.name}',
                                              excludeSemantics: true,
                                              child: GestureDetector(
                                                behavior: HitTestBehavior.opaque,
                                                onTap: () => showPlaceDetails(context, city),
                                                // The Scene Lab hides behind a long-press (and in
                                                // Settings in debug builds).
                                                onLongPress: widget.onOpenLab,
                                                child: _Placard(
                                                  city: city,
                                                  colors: _colors(bottom),
                                                  offsetText: _offsetText(offset, myOffset),
                                                  weather: wx,
                                                  unit: unit,
                                                  forcedWeather: lab.weather,
                                                  moon: frame.look.night > 0.3 ? frame.moon.name : null,
                                                  sun: sun,
                                                  midnightUtc: midnight,
                                                  nowUtc: now,
                                                  use24h: use24h,
                                                  isLab: isLab,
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
        ],
      ),
    );
  }

  static Color _fg(TextOnSky t) => t.light ? AppColors.onDarkSky : AppColors.onLightSky;

  static _SkyColors _colors(TextOnSky t) => t.light
      ? const _SkyColors(AppColors.onDarkSky, AppColors.onDarkSky2, true)
      : const _SkyColors(AppColors.onLightSky, AppColors.onLightSky2, false);

  static String _offsetText(Duration city, Duration mine) {
    final s = offsetLabel(city, mine);
    return s == 'Same time' ? 'Same time as you' : s;
  }
}

class _SkyColors {
  final Color fg;
  final Color fg2;
  final bool light;
  const _SkyColors(this.fg, this.fg2, this.light);

  List<Shadow> get shadow => [Shadow(color: Colors.black.withValues(alpha: light ? 0.15 : 0.0), blurRadius: 12)];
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
                colors: [c.withValues(alpha: opacity), c.withValues(alpha: 0)],
                stops: const [0.55, 1],
              ),
            ),
          ),
        ),
      ),
    );
  }
}

class _TopBar extends StatelessWidget {
  const _TopBar({
    required this.color,
    required this.index,
    required this.count,
    required this.travelOpen,
    required this.onTimeTravel,
    this.onOpenPlaces,
  });

  final Color color;
  final int index;
  final int count;
  final bool travelOpen;
  final VoidCallback onTimeTravel;
  final VoidCallback? onOpenPlaces;

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.symmetric(horizontal: AppSpace.xs, vertical: AppSpace.xs),
      child: Row(
        children: [
          SizedBox(
            width: 48,
            child: onOpenPlaces == null
                ? null
                : IconButton(
                    onPressed: onOpenPlaces,
                    icon: Icon(Icons.grid_view_rounded, color: color),
                    tooltip: 'Places',
                  ),
          ),
          Expanded(child: Center(child: _PageDots(index: index, count: count, color: color))),
          SizedBox(
            width: 48,
            child: IconButton(
              onPressed: onTimeTravel,
              isSelected: travelOpen,
              style: IconButton.styleFrom(
                backgroundColor: travelOpen ? AppColors.accent : null,
              ),
              icon: Icon(Icons.history_rounded, color: travelOpen ? AppColors.ink : color),
              tooltip: 'Time travel', // on/off state comes from isSelected
            ),
          ),
        ],
      ),
    );
  }
}

class _PageDots extends StatelessWidget {
  const _PageDots({required this.index, required this.count, required this.color});

  final int index;
  final int count;
  final Color color;

  @override
  Widget build(BuildContext context) {
    if (count < 2) return const SizedBox.shrink();
    final shown = count.clamp(0, 9);
    return Semantics(
      label: 'Place ${index + 1} of $count',
      child: ExcludeSemantics(
        child: Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            for (var i = 0; i < shown; i++)
              AnimatedContainer(
                duration: const Duration(milliseconds: 200),
                curve: Curves.easeOut,
                margin: const EdgeInsets.symmetric(horizontal: 3),
                width: i == index.clamp(0, shown - 1) ? 18 : 6,
                height: 6,
                decoration: BoxDecoration(
                  color: i == index.clamp(0, shown - 1) ? color : color.withValues(alpha: 0.35),
                  borderRadius: BorderRadius.circular(3),
                ),
              ),
          ],
        ),
      ),
    );
  }
}

/// The big time line. Rebuilds every second, on its own.
class _TimeLine extends ConsumerWidget {
  const _TimeLine({
    required this.city,
    required this.width,
    required this.colors,
    required this.use24h,
    this.travel,
  });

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
    // Plaza is extended (~3.4 em for "08:42"), so 0.235 of the width fills
    // the line with room for the seconds.
    final size = (width * 0.235).clamp(60.0, 108.0);

    final big = TextStyle(
      fontFamily: AppFonts.display,
      fontFeatures: AppFonts.tabular,
      fontWeight: FontWeight.w500,
      fontSize: size,
      height: 0.95,
      letterSpacing: -size * 0.04,
      color: colors.fg,
      shadows: colors.shadow,
    );
    final small = TextStyle(
      fontFamily: AppFonts.display,
      fontFeatures: AppFonts.tabular,
      fontSize: 22,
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
                child: Text(
                  clockLabel(t.hour, t.minute, use24h: use24h),
                  style: big,
                  textScaler: TextScaler.noScaling,
                  maxLines: 1,
                ),
              ),
            ),
            const SizedBox(width: 6),
            Padding(
              padding: EdgeInsets.only(top: size * 0.1),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  if (travel == null) Text(twoDigits(t.second), style: small, textScaler: TextScaler.noScaling),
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
          [
            '${weekdayNames[t.weekday - 1]}, ${t.day} ${monthNames[t.month - 1]}',
            ?travel,
          ].join(' · '),
          style: TextStyle(fontSize: 17, fontWeight: FontWeight.w500, color: colors.fg2, shadows: colors.shadow),
        ),
      ],
    );
  }
}

class _Placard extends StatelessWidget {
  const _Placard({
    required this.city,
    required this.colors,
    required this.offsetText,
    required this.weather,
    required this.unit,
    required this.forcedWeather,
    required this.moon,
    required this.sun,
    required this.midnightUtc,
    required this.nowUtc,
    required this.use24h,
    required this.isLab,
  });

  final City city;
  final _SkyColors colors;
  final String offsetText;
  final WeatherNow? weather;
  final TempUnit unit;
  final WeatherCondition? forcedWeather;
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
        Text(
          city.name,
          maxLines: 2,
          overflow: TextOverflow.ellipsis,
          style: TextStyle(
            fontFamily: AppFonts.text,
            fontSize: 40,
            height: 1.1,
            fontWeight: FontWeight.w500,
            letterSpacing: -0.5,
            color: colors.fg,
            shadows: colors.shadow,
          ),
        ),
        const SizedBox(height: AppSpace.xs),
        Text('${city.country} · $offsetText', style: muted),
        const SizedBox(height: AppSpace.m),
        Wrap(
          spacing: 18,
          runSpacing: AppSpace.s,
          children: [
            if (weather != null || forcedWeather != null)
              _IconText(
                icon: weatherIcon(condition!, night: night),
                text: weather != null && forcedWeather == null
                    ? '${formatTemp(weather!.temperatureC, unit)} ${condition.label}'
                    : condition.label,
                style: detail,
              ),
            if (moon != null) _IconText(icon: Icons.dark_mode_outlined, text: moon!, style: detail),
            if (isLab) _IconText(icon: Icons.tune_rounded, text: 'Scene lab', style: detail),
          ],
        ),
        const SizedBox(height: AppSpace.m),
        Row(
          mainAxisAlignment: MainAxisAlignment.spaceBetween,
          children: [
            Flexible(child: Text(riseText, style: muted.copyWith(fontSize: 13, fontFeatures: AppFonts.tabular))),
            if (setText.isNotEmpty)
              Flexible(child: Text(setText, style: muted.copyWith(fontSize: 13, fontFeatures: AppFonts.tabular))),
          ],
        ),
        const SizedBox(height: AppSpace.s),
        SizedBox(
          height: 14,
          width: double.infinity,
          child: CustomPaint(
            painter: _DayBarPainter(
              rise: rise == null ? null : dayFraction(midnightUtc, rise),
              set: set == null ? null : dayFraction(midnightUtc, set),
              now: dayFraction(midnightUtc, nowUtc),
              allDay: rise == null && set == null && riseText == 'Sun up all day',
              fg: colors.fg,
              ring: colors.light ? Colors.black.withValues(alpha: 0.25) : Colors.white.withValues(alpha: 0.5),
            ),
          ),
        ),
      ],
    );
  }
}

class _IconText extends StatelessWidget {
  const _IconText({required this.icon, required this.text, required this.style});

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

/// Local day as a track, daylight in lamplight, a dot for now.
class _DayBarPainter extends CustomPainter {
  _DayBarPainter({
    required this.rise,
    required this.set,
    required this.now,
    required this.allDay,
    required this.fg,
    required this.ring,
  });

  final double? rise;
  final double? set;
  final double now;
  final bool allDay;
  final Color fg;
  final Color ring;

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
    canvas.drawCircle(Offset(x, cy), 9.5, Paint()..color = ring);
    canvas.drawCircle(Offset(x, cy), 7, Paint()..color = fg);
  }

  @override
  bool shouldRepaint(_DayBarPainter old) =>
      old.rise != rise || old.set != set || old.now != now || old.fg != fg || old.allDay != allDay;
}

/// Reports its child's size after layout (used to keep the diorama above the
/// placard at any text size).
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
