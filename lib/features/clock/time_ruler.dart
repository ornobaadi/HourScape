import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/solar/daylight.dart';
import '../../core/time/call_window.dart';
import '../../core/time/city_time.dart';
import '../../core/time/time_format.dart';
import '../../data/models/city.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';

/// Time ruler (design.md §6, PRD F3): drag from a day back to three days
/// ahead in 15-minute steps.
/// Every scene and clock follows live. Each place gets a day/night band, and
/// the hours when every shown place is awake are lit across all rows with a
/// one-line "good time to call" under them (PRD F6, P2-07).
///
/// It sits on a fixed dark panel, so it reads the same over any sky.
class TimeRuler extends ConsumerWidget {
  const TimeRuler({super.key, required this.places, required this.focus});

  /// Saved places; at most [maxRows] are shown, [focus] always among them.
  final List<City> places;
  final City focus;

  static const maxRows = 5;

  List<City> get _rows {
    final rest = places.where((c) => c != focus).take(maxRows - 1);
    return [focus, ...rest];
  }

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final travel = ref.watch(timeTravelProvider);
    final notifier = ref.read(timeTravelProvider.notifier);
    final window = ref.watch(rulerWindowProvider);
    final use24h = MediaQuery.alwaysUse24HourFormatOf(context);
    final scaler = MediaQuery.textScalerOf(context);
    final rows = _rows;
    final rowH = (scaler.scale(14) + 10).clamp(22.0, 48.0);
    final at = window.start.add(TimeTravelNotifier.past).add(travel.offset);
    final spans = rows.length < 2 ? const <Span>[] : ref.watch(sharedAwakeProvider(PlaceSet(rows)));
    final call = callSuggestion(focus: focus, places: rows, spans: spans, at: at, use24h: use24h);

    String timeIn(City c) {
      final t = cityTime(c, at);
      final hm = clockLabel(t.hour, t.minute, use24h: use24h);
      return use24h ? hm : '$hm ${amPm(t.hour)}';
    }

    // Tick labels every 12 local hours of the focused place.
    final ticks = <(double, String)>[];
    final span = window.end.difference(window.start).inMinutes;
    double frac(DateTime t) => t.difference(window.start).inMinutes / span;
    for (var m = 0; m <= span; m += 60) {
      final local = cityTime(focus, window.start.add(Duration(minutes: m)));
      if (local.minute == 0 && local.hour % 12 == 0) {
        ticks.add((m / span, twoDigits(local.hour)));
      }
    }

    void dragTo(Offset local, double width) {
      final f = (local.dx / width).clamp(0.0, 1.0);
      final d = Duration(minutes: (f * span).round()) - TimeTravelNotifier.past;
      if (notifier.setOffset(d)) HapticFeedback.selectionClick();
    }

    void step(int dir) {
      if (notifier.setOffset(travel.offset + TimeTravelNotifier.step * dir)) HapticFeedback.selectionClick();
    }

    const fg = AppColors.text;
    const muted = AppColors.muted;
    final label = travelLabel(travel.offset);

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
                      'All places',
                      style: TextStyle(fontFamily: AppFonts.text, fontSize: 18, fontWeight: FontWeight.w600, color: fg),
                    ),
                    Text(
                      label == 'Now' ? 'Compare your places across the days' : label,
                      style: const TextStyle(fontSize: 13, color: muted),
                    ),
                  ],
                ),
              ),
              if (travel.offset != Duration.zero)
                TextButton(
                  onPressed: () {
                    notifier.setOffset(Duration.zero);
                    HapticFeedback.selectionClick();
                  },
                  style: TextButton.styleFrom(foregroundColor: AppColors.accent),
                  child: const Text('Now'),
                ),
              IconButton(
                onPressed: notifier.close,
                icon: const Icon(Icons.close, color: fg),
                tooltip: 'Close time travel',
              ),
            ],
          ),
          const SizedBox(height: AppSpace.s),
          Row(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              // Names, aligned with the painted rows (20 px of tick labels on top).
              SizedBox(
                width: 84,
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const SizedBox(height: 20),
                    for (final c in rows)
                      SizedBox(
                        height: rowH + 10,
                        child: Align(
                          alignment: Alignment.centerLeft,
                          child: Text(
                            c.name,
                            maxLines: 1,
                            overflow: TextOverflow.ellipsis,
                            style: TextStyle(
                              fontSize: 14,
                              fontWeight: c == focus ? FontWeight.w600 : FontWeight.w500,
                              color: fg,
                            ),
                          ),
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
                  onIncrease: () => step(1),
                  onDecrease: () => step(-1),
                  child: _Track(
                    onDrag: dragTo,
                    child: CustomPaint(
                      size: Size(double.infinity, 20 + rows.length * (rowH + 10) + 18),
                      painter: _RulerPainter(
                        bands: [for (final c in rows) ref.watch(daylightBandsProvider(c))],
                        ticks: ticks,
                        marker: (travel.offset + TimeTravelNotifier.past).inMinutes / span,
                        now: TimeTravelNotifier.past.inMinutes / span,
                        rowH: rowH,
                        awake: [for (final s in spans) (frac(s.start), frac(s.end))],
                      ),
                    ),
                  ),
                ),
              ),
              const SizedBox(width: AppSpace.s),
              SizedBox(
                width: use24h ? 48 : 72,
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.end,
                  children: [
                    const SizedBox(height: 20),
                    for (final c in rows)
                      SizedBox(
                        height: rowH + 10,
                        child: Align(
                          alignment: Alignment.centerRight,
                          child: Text(
                            timeIn(c),
                            maxLines: 1,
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
                      color: spans.any((s) => !at.isBefore(s.start) && at.isBefore(s.end)) ? _awake : muted,
                    ),
                  ),
                  const SizedBox(width: AppSpace.s),
                  Expanded(child: Text(call, style: const TextStyle(fontSize: 13, color: fg))),
                ],
              ),
            ),
          if (places.length > maxRows)
            Padding(
              padding: const EdgeInsets.only(top: AppSpace.xs),
              child: Text(
                'Showing ${rows.length} of ${places.length} places',
                style: const TextStyle(fontSize: 12, color: muted),
              ),
            ),
        ],
      ),
    );
  }
}

/// Turns taps and horizontal drags into positions along the track.
class _Track extends StatelessWidget {
  const _Track({required this.onDrag, required this.child});

  final void Function(Offset local, double width) onDrag;
  final Widget child;

  @override
  Widget build(BuildContext context) {
    double width() => (context.size?.width ?? 1).clamp(1, double.infinity);
    return GestureDetector(
      behavior: HitTestBehavior.opaque,
      onTapDown: (d) => onDrag(d.localPosition, width()),
      onHorizontalDragStart: (d) => onDrag(d.localPosition, width()),
      onHorizontalDragUpdate: (d) => onDrag(d.localPosition, width()),
      child: child,
    );
  }
}

/// Shared waking hours: a cool mint that reads next to the lamplight
/// daylight bands without competing with them.
const _awake = Color(0xFF7FD8BE);

class _RulerPainter extends CustomPainter {
  _RulerPainter({
    this.awake = const [],
    required this.bands,
    required this.ticks,
    required this.marker,
    required this.now,
    required this.rowH,
  });

  final List<List<DaySegment>> bands;
  final List<(double, String)> ticks;
  final double marker;
  final double now;
  final double rowH;

  /// Spans (0..1) when every row's place is awake.
  final List<(double, double)> awake;

  @override
  void paint(Canvas canvas, Size size) {
    final w = size.width;

    // Tick labels (local hours of the focused place).
    for (final (f, text) in ticks) {
      final tp = TextPainter(
        text: TextSpan(
          text: text,
          style: const TextStyle(fontSize: 11, color: AppColors.muted, fontFeatures: AppFonts.tabular),
        ),
        textDirection: TextDirection.ltr,
      )..layout();
      final x = (f * w - tp.width / 2).clamp(0.0, w - tp.width);
      tp.paint(canvas, Offset(x, 2));
    }

    // Rows: night track, daylight in lamplight.
    final night = Paint()..color = const Color(0xFF2A3150);
    final day = Paint()..color = AppColors.accent;
    var y = 20.0;
    for (final segs in bands) {
      final top = y + 5;
      final r = RRect.fromRectAndRadius(Rect.fromLTWH(0, top, w, rowH), const Radius.circular(6));
      canvas.save();
      canvas.clipRRect(r);
      canvas.drawRect(r.outerRect, night);
      for (final s in segs) {
        canvas.drawRect(Rect.fromLTRB(s.start * w, top, s.end * w, top + rowH), day);
      }
      canvas.restore();
      y += rowH + 10;
    }

    // Shared waking hours over the rows, with a mint edge on top.
    for (final (a, b) in awake) {
      canvas.drawRect(Rect.fromLTRB(a * w, 20, b * w, y - 5), Paint()..color = _awake.withValues(alpha: 0.22));
      canvas.drawRRect(
        RRect.fromRectAndRadius(Rect.fromLTRB(a * w, 16, b * w, 19), const Radius.circular(1.5)),
        Paint()..color = _awake,
      );
    }

    // "Now" tick, then the travel marker and its handle.
    final nowX = now * w;
    canvas.drawLine(Offset(nowX, 18), Offset(nowX, y), Paint()
      ..color = AppColors.muted.withValues(alpha: 0.6)
      ..strokeWidth = 1);
    final mx = marker.clamp(0.0, 1.0) * w;
    canvas.drawLine(Offset(mx, 16), Offset(mx, y + 4), Paint()
      ..color = Colors.white
      ..strokeWidth = 2);
    canvas.drawCircle(Offset(mx, y + 9), 9, Paint()..color = Colors.white);
    canvas.drawCircle(Offset(mx, y + 9), 9, Paint()
      ..color = AppColors.surface
      ..style = PaintingStyle.stroke
      ..strokeWidth = 3);
  }

  @override
  bool shouldRepaint(_RulerPainter old) =>
      old.marker != marker ||
      old.rowH != rowH ||
      old.bands != bands ||
      old.ticks.length != ticks.length ||
      old.awake.length != awake.length ||
      (awake.isNotEmpty && old.awake.first != awake.first);
}
