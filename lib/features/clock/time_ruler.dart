import 'package:flutter/material.dart';
import 'package:flutter/physics.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/solar/daylight.dart';
import '../../core/solar/moon.dart';
import '../../core/time/call_window.dart';
import '../../core/time/city_time.dart';
import '../../core/time/time_format.dart';
import '../../data/models/city.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../../theme/motion.dart';
import '../../theme/sky_dot.dart';

/// Time ruler (design.md §6, PRD F3): a day-wide strip that slides under a
/// fixed cursor, from a day back to three days ahead in 15-minute steps.
/// Every scene and clock follows live. Each place gets a day/night band and a
/// sky dot (sun or moon, there, at the cursor's time); the hours when every
/// shown place is awake are lit across all rows with a one-line "good time
/// to call" under them (PRD F6, P2-07).
///
/// Drag or fling the strip; tap a spot to glide there.
/// It sits on a fixed dark panel, so it reads the same over any sky.
class TimeRuler extends ConsumerStatefulWidget {
  const TimeRuler({super.key, required this.places, required this.focus, this.maxRows = 5, this.closable = true});

  /// Saved places; at most [maxRows] are shown, [focus] always among them.
  final List<City> places;
  final City focus;
  final int maxRows;

  /// Shows the close button (the ruler over the clock); the Compare tab has
  /// none.
  final bool closable;

  /// How much time the strip shows at once.
  static const view = Duration(hours: 24);

  @override
  ConsumerState<TimeRuler> createState() => _TimeRulerState();
}

class _TimeRulerState extends ConsumerState<TimeRuler> with SingleTickerProviderStateMixin {
  /// The cursor's offset from now in minutes, unsnapped while dragging.
  double _pos = 0;
  late final AnimationController _glide = AnimationController.unbounded(vsync: this)..addListener(_onGlide);

  static final _viewMin = TimeRuler.view.inMinutes.toDouble();
  static final _minPos = -TimeTravelNotifier.past.inMinutes.toDouble();
  static final _maxPos = TimeTravelNotifier.future.inMinutes.toDouble();

  List<City> get _rows {
    final rest = widget.places.where((c) => c != widget.focus).take(widget.maxRows - 1);
    return [widget.focus, ...rest];
  }

  @override
  void dispose() {
    _glide.dispose();
    super.dispose();
  }

  TimeTravelNotifier get _notifier => ref.read(timeTravelProvider.notifier);

  void _set(double minutes) {
    _pos = minutes.clamp(_minPos, _maxPos);
    final before = ref.read(timeTravelProvider).offset;
    if (_notifier.setOffset(Duration(minutes: _pos.round()))) {
      final after = ref.read(timeTravelProvider).offset;
      // A tick per hour crossed, not per 15 minutes.
      if (before.inMinutes ~/ 60 != after.inMinutes ~/ 60 || after.inMinutes % 60 == 0) {
        HapticFeedback.selectionClick();
      }
    }
  }

  void _onGlide() {
    _set(_glide.value);
    if (_glide.value <= _minPos || _glide.value >= _maxPos) _glide.stop();
  }

  void _dragStart(DragStartDetails _) {
    _glide.stop();
    _pos = ref.read(timeTravelProvider).offset.inMinutes.toDouble();
  }

  void _dragUpdate(DragUpdateDetails d, double width) => _set(_pos - (d.primaryDelta ?? 0) / width * _viewMin);

  void _dragEnd(DragEndDetails d, double width) {
    final v = -(d.primaryVelocity ?? 0) / width * _viewMin; // minutes per second
    if (v.abs() < 30 || AppMotion.reduced(context)) return;
    _glide.value = _pos;
    _glide.animateWith(FrictionSimulation(0.12, _pos, v));
  }

  void _tap(TapUpDetails d, double width) {
    final from = ref.read(timeTravelProvider).offset.inMinutes.toDouble();
    final to = (from + (d.localPosition.dx / width - 0.5) * _viewMin).clamp(_minPos, _maxPos);
    _glide.value = from;
    if (AppMotion.reduced(context)) {
      _set(to);
    } else {
      _glide.animateTo(to, duration: const Duration(milliseconds: 320), curve: AppMotion.emphasized);
    }
  }

  void _step(int dir) {
    _glide.stop();
    final next = ref.read(timeTravelProvider).offset + TimeTravelNotifier.step * dir;
    if (_notifier.setOffset(next)) HapticFeedback.selectionClick();
  }

  @override
  Widget build(BuildContext context) {
    final travel = ref.watch(timeTravelProvider);
    final window = ref.watch(rulerWindowProvider);
    final use24h = MediaQuery.alwaysUse24HourFormatOf(context);
    final scaler = MediaQuery.textScalerOf(context);
    final focus = widget.focus;
    final rows = _rows;
    final rowH = (scaler.scale(14) + 10).clamp(22.0, 48.0);
    final at = window.start.add(TimeTravelNotifier.past).add(travel.offset);
    final spans = rows.length < 2 ? const <Span>[] : ref.watch(sharedAwakeProvider(PlaceSet(rows)));
    final call = callSuggestion(focus: focus, places: rows, spans: spans, at: at, use24h: use24h);
    final bands = [for (final c in rows) ref.watch(daylightBandsProvider(c))];
    final moon = moonPhase(at);

    final span = window.end.difference(window.start).inMinutes;
    double frac(DateTime t) => t.difference(window.start).inMinutes / span;
    final atFrac = frac(at);
    bool dayIn(List<DaySegment> segs) => segs.any((s) => atFrac >= s.start && atFrac <= s.end);

    String timeIn(City c) {
      final t = cityTime(c, at);
      final hm = clockLabel(t.hour, t.minute, use24h: use24h);
      return use24h ? hm : '$hm ${amPm(t.hour)}';
    }

    // Hour marks in the focused place's local time: a label every 6 hours,
    // a dot every hour.
    final marks = <(double, String?)>[];
    for (var m = 0; m <= span; m += 60) {
      final local = cityTime(focus, window.start.add(Duration(minutes: m)));
      if (local.minute != 0) continue;
      final label = local.hour % 6 != 0
          ? null
          : use24h
          ? twoDigits(local.hour)
          : local.hour == 12
          ? 'Noon'
          : local.hour == 0
          ? '12 AM'
          : '${local.hour % 12} ${amPm(local.hour)}';
      marks.add((m / span, label));
    }

    const fg = AppColors.text;
    const muted = AppColors.muted;
    final label = travelLabel(travel.offset);
    final order = at.millisecondsSinceEpoch ~/ 60000;
    final trackH = 22 + rows.length * (rowH + 10) + 24;

    return Container(
      padding: const EdgeInsets.fromLTRB(AppSpace.m, AppSpace.m, AppSpace.s, AppSpace.m),
      decoration: BoxDecoration(
        color: AppColors.surface.withValues(alpha: 0.96),
        borderRadius: BorderRadius.circular(AppRadius.card),
      ),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Row(
            children: [
              Expanded(
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const Text(
                      'Compare',
                      style: TextStyle(fontFamily: AppFonts.text, fontSize: 18, fontWeight: FontWeight.w600, color: fg),
                    ),
                    Text(
                      label == 'Now' ? 'Now · drag to see other hours' : label,
                      style: const TextStyle(fontSize: 13, color: muted),
                    ),
                  ],
                ),
              ),
              if (travel.offset != Duration.zero)
                TextButton(
                  onPressed: () {
                    _glide.stop();
                    _notifier.setOffset(Duration.zero);
                    HapticFeedback.selectionClick();
                  },
                  style: TextButton.styleFrom(foregroundColor: AppColors.accent),
                  child: const Text('Now'),
                ),
              if (widget.closable)
                IconButton(
                  onPressed: _notifier.close,
                  icon: const Icon(Icons.close, color: fg),
                  tooltip: 'Close time travel',
                ),
            ],
          ),
          const SizedBox(height: AppSpace.s),
          Row(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              // Names with their sky dots, aligned with the painted rows.
              SizedBox(
                width: 92,
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const SizedBox(height: 22),
                    for (var i = 0; i < rows.length; i++)
                      SizedBox(
                        height: rowH + 10,
                        child: Row(
                          children: [
                            SkyDotView(size: 10, day: dayIn(bands[i]), moon: moon),
                            const SizedBox(width: 6),
                            Expanded(
                              child: Text(
                                rows[i].name,
                                maxLines: 1,
                                overflow: TextOverflow.ellipsis,
                                style: TextStyle(
                                  fontSize: 14,
                                  fontWeight: rows[i] == focus ? FontWeight.w600 : FontWeight.w500,
                                  color: fg,
                                ),
                              ),
                            ),
                          ],
                        ),
                      ),
                  ],
                ),
              ),
              const SizedBox(width: AppSpace.s),
              Expanded(
                child: Semantics(
                  slider: true,
                  label: 'Time travel',
                  value: '${timeIn(focus)} in ${focus.name}, ${label.toLowerCase()}',
                  increasedValue: travelLabel(TimeTravelNotifier.snapOffset(travel.offset + TimeTravelNotifier.step)),
                  decreasedValue: travelLabel(TimeTravelNotifier.snapOffset(travel.offset - TimeTravelNotifier.step)),
                  onIncrease: () => _step(1),
                  onDecrease: () => _step(-1),
                  // Width is read at touch time: a LayoutBuilder here would break the
                  // intrinsic sizing SliverFillRemaining does on the placard.
                  child: Builder(
                    builder: (context) {
                      double w() => (context.size?.width ?? 1).clamp(1.0, double.infinity);
                      return GestureDetector(
                        behavior: HitTestBehavior.opaque,
                        onHorizontalDragStart: _dragStart,
                        onHorizontalDragUpdate: (d) => _dragUpdate(d, w()),
                        onHorizontalDragEnd: (d) => _dragEnd(d, w()),
                        onTapUp: (d) => _tap(d, w()),
                        child: CustomPaint(
                          size: Size(double.infinity, trackH),
                          painter: _RulerPainter(
                            bands: bands,
                            marks: marks,
                            center: atFrac,
                            view: TimeRuler.view.inMinutes / span,
                            now: TimeTravelNotifier.past.inMinutes / span,
                            rowH: rowH,
                            awake: [for (final s in spans) (frac(s.start), frac(s.end))],
                            day: dayIn(bands.first),
                            moon: moon,
                          ),
                        ),
                      );
                    },
                  ),
                ),
              ),
              const SizedBox(width: AppSpace.s),
              SizedBox(
                width: use24h ? 48 : 74,
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.end,
                  children: [
                    const SizedBox(height: 22),
                    for (final c in rows)
                      SizedBox(
                        height: rowH + 10,
                        child: Align(
                          alignment: Alignment.centerRight,
                          child: RollingText(
                            timeIn(c),
                            order: order,
                            duration: const Duration(milliseconds: 200),
                            style: const TextStyle(
                              fontFamily: AppFonts.display,
                              fontFeatures: AppFonts.tabular,
                              fontSize: 15,
                              fontWeight: FontWeight.w500,
                              color: fg,
                            ),
                          ),
                        ),
                      ),
                  ],
                ),
              ),
            ],
          ),
          if (call != null)
            Padding(
              padding: const EdgeInsets.only(top: AppSpace.s, right: AppSpace.s),
              child: Row(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Padding(
                    padding: const EdgeInsets.only(top: 1),
                    child: Icon(
                      Icons.call_outlined,
                      size: 16,
                      color: spans.any((s) => !at.isBefore(s.start) && at.isBefore(s.end)) ? awakeMint : muted,
                    ),
                  ),
                  const SizedBox(width: AppSpace.s),
                  Expanded(
                    child: Text(call, style: const TextStyle(fontSize: 13, color: fg)),
                  ),
                ],
              ),
            ),
          if (widget.places.length > widget.maxRows)
            Padding(
              padding: const EdgeInsets.only(top: AppSpace.xs),
              child: Text(
                'Showing ${rows.length} of ${widget.places.length} places',
                style: const TextStyle(fontSize: 12, color: muted),
              ),
            ),
        ],
      ),
    );
  }
}

/// Shared waking hours: a cool mint that reads next to the lamplight
/// daylight bands without competing with them.
const awakeMint = Color(0xFF7FD8BE);

class _RulerPainter extends CustomPainter {
  _RulerPainter({
    this.awake = const [],
    required this.bands,
    required this.marks,
    required this.center,
    required this.view,
    required this.now,
    required this.rowH,
    required this.day,
    required this.moon,
  });

  /// Everything below is in fractions (0..1) of the whole ruler window.
  final List<List<DaySegment>> bands;
  final List<(double, String?)> marks;

  /// The cursor's time, drawn in the middle.
  final double center;

  /// How much of the window the strip shows at once.
  final double view;
  final double now;
  final double rowH;

  /// Spans when every row's place is awake.
  final List<(double, double)> awake;

  /// The sky at the focused place at the cursor's time.
  final bool day;
  final MoonPhase moon;

  @override
  void paint(Canvas canvas, Size size) {
    final w = size.width;
    double x(double f) => (f - center + view / 2) / view * w;
    final bottom = 22 + bands.length * (rowH + 10);

    // The strip fades out at both ends, so it reads as sliding past.
    canvas.saveLayer(Offset.zero & size, Paint());

    // Hour marks.
    final dot = Paint()..color = AppColors.muted.withValues(alpha: 0.55);
    for (final (f, text) in marks) {
      final mx = x(f);
      if (mx < -40 || mx > w + 40) continue;
      if (text == null) {
        canvas.drawCircle(Offset(mx, 13), 1.2, dot);
        continue;
      }
      final tp = TextPainter(
        text: TextSpan(
          text: text,
          style: const TextStyle(fontSize: 11, color: AppColors.muted, fontFeatures: AppFonts.tabular),
        ),
        textDirection: TextDirection.ltr,
      )..layout();
      tp.paint(canvas, Offset(mx - tp.width / 2, 6));
      tp.dispose();
    }

    // Rows: night track, daylight in lamplight with rounded ends.
    final night = Paint()..color = const Color(0xFF2A3150);
    final light = Paint()..color = AppColors.accent;
    var y = 22.0;
    for (final segs in bands) {
      final top = y + 5;
      final r = RRect.fromRectAndRadius(Rect.fromLTWH(0, top, w, rowH), const Radius.circular(6));
      canvas.drawRRect(r, night);
      for (final s in segs) {
        final a = x(s.start), b = x(s.end);
        if (b < 0 || a > w) continue;
        canvas.drawRRect(
          RRect.fromRectAndRadius(Rect.fromLTRB(a, top, b, top + rowH), const Radius.circular(6)),
          light,
        );
      }
      y += rowH + 10;
    }

    // Shared waking hours over the rows, with a mint edge on top.
    for (final (a, b) in awake) {
      final xa = x(a), xb = x(b);
      if (xb < 0 || xa > w) continue;
      canvas.drawRect(Rect.fromLTRB(xa, 22, xb, bottom - 5), Paint()..color = awakeMint.withValues(alpha: 0.22));
      canvas.drawRRect(
        RRect.fromRectAndRadius(Rect.fromLTRB(xa, 18, xb, 21), const Radius.circular(1.5)),
        Paint()..color = awakeMint,
      );
    }

    // "Now", moving with the strip.
    final nowX = x(now);
    if (nowX >= 0 && nowX <= w) {
      canvas.drawLine(
        Offset(nowX, 20),
        Offset(nowX, bottom),
        Paint()
          ..color = AppColors.muted.withValues(alpha: 0.7)
          ..strokeWidth = 1,
      );
    }

    // Edge fade.
    final fade = Paint()
      ..blendMode = BlendMode.dstIn
      ..shader = const LinearGradient(
        colors: [Color(0x00000000), Color(0xFF000000), Color(0xFF000000), Color(0x00000000)],
        stops: [0, 0.1, 0.9, 1],
      ).createShader(Offset.zero & size);
    canvas.drawRect(Offset.zero & size, fade);
    canvas.restore();

    // The cursor: a fixed line in the middle with the sky dot below it.
    final cx = w / 2;
    canvas.drawLine(
      Offset(cx, 16),
      Offset(cx, bottom + 2),
      Paint()
        ..color = Colors.white
        ..strokeWidth = 2,
    );
    SkyDot.paint(canvas, Offset(cx, bottom + 11), 9, day: day, moon: moon, ring: Colors.white);
  }

  @override
  bool shouldRepaint(_RulerPainter old) =>
      old.center != center ||
      old.rowH != rowH ||
      old.bands != bands ||
      old.marks.length != marks.length ||
      old.day != day ||
      old.awake.length != awake.length ||
      (awake.isNotEmpty && old.awake.first != awake.first);
}
