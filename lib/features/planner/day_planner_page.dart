import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/solar/moon.dart';
import '../../core/solar/solar.dart';
import '../../core/time/call_window.dart';
import '../../core/time/day_plan.dart';
import '../../core/time/time_format.dart';
import '../../data/calendar/device_calendar.dart';
import '../../data/models/city.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../../theme/motion.dart';
import '../../theme/sky_dot.dart';
import '../reminders/reminder_sheet.dart';

/// Day planner (P3-04): your day hour by hour next to [city]'s clock, the
/// hours when you're both awake lit in mint, and your calendar's events in
/// place (read-only; the calendar is only read after the user allows it).
/// It opens on the current hour (or the first shared one on other days);
/// tapping an hour offers a reminder at that time there, or copies it.
class DayPlannerPage extends ConsumerStatefulWidget {
  const DayPlannerPage({super.key, required this.city});

  final City city;

  @override
  ConsumerState<DayPlannerPage> createState() => _DayPlannerPageState();
}

class _DayPlannerPageState extends ConsumerState<DayPlannerPage> {
  late DateTime _day = DateUtils.dateOnly(DateTime.now());
  bool? _access;
  List<CalendarEvent> _events = const [];
  final _target = GlobalKey();
  bool _scrolled = false;

  static const _mint = Color(0xFF7FD8BE);

  @override
  void initState() {
    super.initState();
    _load();
  }

  Future<void> _load() async {
    final access = await DeviceCalendar.hasAccess();
    final start = DateTime(_day.year, _day.month, _day.day).toUtc();
    final end = DateTime(_day.year, _day.month, _day.day + 1).toUtc();
    final events = access ? await DeviceCalendar.events(start, end) : const <CalendarEvent>[];
    if (!mounted) return;
    setState(() {
      _access = access;
      _events = events;
    });
  }

  Future<void> _allow() async {
    await DeviceCalendar.requestAccess();
    await _load();
  }

  Future<void> _pickDay() async {
    final now = DateTime.now();
    final d = await showDatePicker(
      context: context,
      initialDate: _day,
      firstDate: now.subtract(const Duration(days: 365)),
      lastDate: now.add(const Duration(days: 730)),
    );
    if (d != null) {
      setState(() => _day = d);
      _load();
    }
  }

  void _shift(int days) {
    setState(() {
      _day = DateTime(_day.year, _day.month, _day.day + days);
      _scrolled = false;
    });
    _load();
  }

  /// Brings the current hour (or the first shared one) into view, once per
  /// day shown.
  void _scrollToTarget() {
    if (_scrolled) return;
    _scrolled = true;
    WidgetsBinding.instance.addPostFrameCallback((_) {
      final c = _target.currentContext;
      if (c == null || !c.mounted) return;
      Scrollable.ensureVisible(
        c,
        alignment: 0.3,
        duration: AppMotion.of(context, const Duration(milliseconds: 420)),
        curve: AppMotion.emphasized,
      );
    });
  }

  void _openHour(PlanHour h, String here, String there) {
    final city = widget.city;
    showModalBottomSheet<void>(
      context: context,
      useSafeArea: true,
      sheetAnimationStyle: AppMotion.sheet,
      builder: (sheet) {
        final theme = Theme.of(sheet);
        return Padding(
          padding: const EdgeInsets.fromLTRB(AppSpace.m, AppSpace.s, AppSpace.m, AppSpace.m),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Text('$here your time', style: theme.textTheme.titleLarge),
              const SizedBox(height: AppSpace.xs),
              Text(
                '$there in ${city.name}${h.bothAwake ? ' · you\'re both awake' : ''}',
                style: theme.textTheme.bodyLarge,
              ),
              const SizedBox(height: AppSpace.m),
              ListTile(
                contentPadding: EdgeInsets.zero,
                leading: const Icon(Icons.alarm_add_outlined),
                title: Text('Remind me at $there in ${city.name}'),
                onTap: () {
                  Navigator.of(sheet).pop();
                  final draft = draftReminder(city, DateTime.now().toUtc());
                  showReminderSheet(context, draft.copyWith(hour: h.there.hour, minute: h.there.minute));
                },
              ),
              ListTile(
                contentPadding: EdgeInsets.zero,
                leading: const Icon(Icons.copy_outlined),
                title: const Text('Copy the two times'),
                subtitle: const Text('To paste into a message or invite'),
                onTap: () {
                  final loc = MaterialLocalizations.of(context);
                  Clipboard.setData(
                    ClipboardData(text: '${loc.formatMediumDate(h.here)}: $here my time = $there in ${city.name}'),
                  );
                  Navigator.of(sheet).pop();
                  ScaffoldMessenger.of(context).showSnackBar(const SnackBar(content: Text('Copied')));
                },
              ),
            ],
          ),
        );
      },
    );
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final use24h = MediaQuery.alwaysUse24HourFormatOf(context);
    final hours = planDay(_day, widget.city);
    final nowUtc = (ref.watch(minuteProvider).value ?? DateTime.now()).toUtc();
    final loc = MaterialLocalizations.of(context);

    String hm(DateTime t) {
      final s = clockLabel(t.hour, t.minute, use24h: use24h);
      return use24h ? s : '$s ${amPm(t.hour)}';
    }

    final allDay = [
      for (final e in _events)
        if (e.allDay && e.startUtc.year == _day.year && e.startUtc.month == _day.month && e.startUtc.day == _day.day) e,
    ];
    final awake = hours.where((h) => h.bothAwake).toList();
    final summary = awake.isEmpty
        ? 'No hours on this day when you\'re both awake.'
        : 'Best hours: ${hm(awake.first.here)} to ${hm(awake.last.here.add(const Duration(hours: 1)))} your time '
              '(${awake.length} h).';
    final moon = moonPhase(hours.isEmpty ? nowUtc : hours[hours.length ~/ 2].utc);
    bool dayThere(PlanHour h) =>
        solarPosition(h.utc.add(const Duration(minutes: 30)), widget.city.lat, widget.city.lon).elevation > -4;
    bool isNowIn(PlanHour h) => !nowUtc.isBefore(h.utc) && nowUtc.isBefore(h.utc.add(const Duration(hours: 1)));
    final target = hours.where(isNowIn).firstOrNull ?? awake.firstOrNull;
    _scrollToTarget();

    return Scaffold(
      appBar: AppBar(
        title: Text('Your day and ${widget.city.name}'),
        actions: [
          IconButton(onPressed: () => _shift(-1), icon: const Icon(Icons.chevron_left), tooltip: 'Previous day'),
          IconButton(onPressed: _pickDay, icon: const Icon(Icons.calendar_month_outlined), tooltip: 'Pick a day'),
          IconButton(onPressed: () => _shift(1), icon: const Icon(Icons.chevron_right), tooltip: 'Next day'),
        ],
      ),
      body: ListView(
        padding: EdgeInsets.fromLTRB(
          AppSpace.m,
          AppSpace.s,
          AppSpace.m,
          MediaQuery.paddingOf(context).bottom + AppSpace.l,
        ),
        children: [
          Text(loc.formatFullDate(_day), style: theme.textTheme.titleMedium),
          const SizedBox(height: AppSpace.xs),
          Text(summary, style: theme.textTheme.bodyLarge),
          const SizedBox(height: AppSpace.s),
          Text(
            'Each row is one hour of your day, with the time in ${widget.city.name} on the right. '
            'Green rows are when you\'re both awake ($awakeFrom:00 to $awakeUntil:00), the easiest '
            'hours for a call. The dot shows the sun or moon there. Tap an hour to set a reminder or copy it.',
            style: theme.textTheme.bodyMedium?.copyWith(color: theme.colorScheme.onSurfaceVariant),
          ),
          if (_access == false) ...[
            const SizedBox(height: AppSpace.m),
            Card(
              child: Padding(
                padding: const EdgeInsets.all(AppSpace.m),
                child: Row(
                  children: [
                    const Icon(Icons.event_outlined),
                    const SizedBox(width: AppSpace.m),
                    const Expanded(
                      child: Text('Show your calendar\'s events here. HourScape only reads them, on this phone.'),
                    ),
                    TextButton(onPressed: _allow, child: const Text('Allow')),
                  ],
                ),
              ),
            ),
          ],
          for (final e in allDay) ...[
            const SizedBox(height: AppSpace.s),
            _EventChip(event: e, label: '${e.title} · all day'),
          ],
          const SizedBox(height: AppSpace.m),
          Row(
            children: [
              SizedBox(width: 76, child: Text('Your time', style: theme.textTheme.labelLarge)),
              const Expanded(child: SizedBox()),
              Text('In ${widget.city.name}', style: theme.textTheme.labelLarge),
              const SizedBox(width: 52),
            ],
          ),
          const SizedBox(height: AppSpace.xs),
          for (final h in hours)
            _HourRow(
              key: identical(h, target) ? _target : null,
              onTap: () => _openHour(h, hm(h.here), hm(h.there)),
              day: dayThere(h),
              moon: moon,
              hour: h,
              hereLabel: hm(h.here),
              thereLabel: hm(h.there),
              isNow: isNowIn(h),
              // Each event once, in the hour it starts (or the first hour if
              // it began the day before).
              events: [
                for (final e in _events)
                  if (!e.allDay &&
                      e.startUtc.isBefore(h.utc.add(const Duration(hours: 1))) &&
                      (identical(h, hours.first) || !e.startUtc.isBefore(h.utc)))
                    e,
              ],
              eventLabel: (e) => '${hm(e.startUtc.toLocal())} ${e.title}',
              mint: _mint,
            ),
        ],
      ),
    );
  }
}

class _HourRow extends StatelessWidget {
  const _HourRow({
    super.key,
    required this.onTap,
    required this.day,
    required this.moon,
    required this.hour,
    required this.hereLabel,
    required this.thereLabel,
    required this.isNow,
    required this.events,
    required this.eventLabel,
    required this.mint,
  });

  final VoidCallback onTap;

  /// The sky there: sun or moon.
  final bool day;
  final MoonPhase moon;
  final PlanHour hour;
  final String hereLabel;
  final String thereLabel;
  final bool isNow;
  final List<CalendarEvent> events;
  final String Function(CalendarEvent) eventLabel;
  final Color mint;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final asleep = !hour.bothAwake;
    final shift = switch (hour.dayShift) {
      1 => ' +1 day',
      -1 => ' −1 day',
      _ => '',
    };
    final num = TextStyle(
      fontFamily: AppFonts.display,
      fontFeatures: AppFonts.tabular,
      fontSize: 16,
      color: asleep ? theme.colorScheme.onSurfaceVariant : theme.colorScheme.onSurface,
    );
    return Semantics(
      label:
          '$hereLabel your time, $thereLabel$shift there'
          '${hour.bothAwake ? ', both awake' : ''}'
          '${events.isEmpty ? '' : ', ${events.map((e) => e.title).join(', ')}'}',
      excludeSemantics: true,
      button: true,
      onTap: onTap,
      child: InkWell(
        onTap: onTap,
        borderRadius: BorderRadius.circular(8),
        child: Container(
          margin: const EdgeInsets.only(bottom: 2),
          constraints: const BoxConstraints(minHeight: 48),
          padding: const EdgeInsets.symmetric(horizontal: AppSpace.s, vertical: 6),
          decoration: BoxDecoration(
            color: hour.bothAwake ? mint.withValues(alpha: 0.14) : null,
            borderRadius: BorderRadius.circular(8),
            border: isNow ? Border.all(color: AppColors.accent, width: 1.5) : null,
          ),
          child: Row(
            crossAxisAlignment: CrossAxisAlignment.center,
            children: [
              SizedBox(width: 68, child: Text(hereLabel, style: num)),
              Expanded(
                child: Wrap(
                  spacing: 6,
                  runSpacing: 4,
                  children: [for (final e in events) _EventChip(event: e, label: eventLabel(e))],
                ),
              ),
              const SizedBox(width: AppSpace.s),
              SkyDotView(size: 12, day: day, moon: moon),
              const SizedBox(width: AppSpace.s),
              Text(thereLabel, style: num),
              SizedBox(
                width: 52,
                child: Text(shift, textAlign: TextAlign.end, style: theme.textTheme.labelSmall),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

class _EventChip extends StatelessWidget {
  const _EventChip({required this.event, required this.label});

  final CalendarEvent event;
  final String label;

  @override
  Widget build(BuildContext context) {
    final c = Color(event.color ?? AppColors.accent.toARGB32());
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
      decoration: BoxDecoration(
        color: c.withValues(alpha: 0.18),
        borderRadius: BorderRadius.circular(6),
        border: Border(left: BorderSide(color: c, width: 3)),
      ),
      child: Text(label, maxLines: 1, overflow: TextOverflow.ellipsis, style: Theme.of(context).textTheme.bodySmall),
    );
  }
}
