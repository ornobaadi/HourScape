import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/time/call_window.dart';
import '../../core/time/city_time.dart';
import '../../core/time/time_format.dart';
import '../../data/models/city.dart';
import '../../data/models/reminder.dart';
import '../../data/reminders/reminder_service.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../../theme/motion.dart';

/// A new reminder for [city], starting at the next whole hour there.
Reminder draftReminder(City city, DateTime nowUtc) {
  final local = cityTime(city, nowUtc);
  return Reminder(
    id: Reminder.newId(nowUtc),
    cityId: city.id,
    cityName: city.name,
    timezone: city.timezone,
    hour: (local.hour + 1) % 24,
    minute: 0,
  );
}

/// Edits [reminder] (new or existing) in a bottom sheet (P3-06).
Future<void> showReminderSheet(BuildContext context, Reminder reminder, {bool isNew = true}) =>
    showModalBottomSheet<void>(
      context: context,
      isScrollControlled: true,
      useSafeArea: true,
      sheetAnimationStyle: AppMotion.sheet,
      builder: (_) => ReminderSheet(initial: reminder, isNew: isNew),
    );

class ReminderSheet extends ConsumerStatefulWidget {
  const ReminderSheet({super.key, required this.initial, required this.isNew});

  final Reminder initial;
  final bool isNew;

  @override
  ConsumerState<ReminderSheet> createState() => _ReminderSheetState();
}

class _ReminderSheetState extends ConsumerState<ReminderSheet> {
  late Reminder _r = widget.initial;
  late final _label = TextEditingController(text: widget.initial.label);
  bool _saving = false;

  @override
  void dispose() {
    _label.dispose();
    super.dispose();
  }

  String _hm(int h, int m, bool use24h) {
    final hm = clockLabel(h, m, use24h: use24h);
    return use24h ? hm : '$hm ${amPm(h)}';
  }

  Future<void> _pickTime() async {
    final t = await showTimePicker(
      context: context,
      initialTime: TimeOfDay(hour: _r.hour, minute: _r.minute),
      helpText: 'Time in ${_r.cityName}',
    );
    if (t != null) setState(() => _r = _r.copyWith(hour: t.hour, minute: t.minute));
  }

  Future<void> _save() async {
    setState(() => _saving = true);
    final messenger = ScaffoldMessenger.of(context);
    final navigator = Navigator.of(context);
    final svc = ReminderService.instance;
    final allowed = await svc.requestPermission();
    final now = DateTime.now().toUtc();
    final r = _r.copyWith(
      label: _label.text.trim(),
      enabled: true,
      onceUtc: _r.daily ? null : nextWallTime(_r.timezone, _r.hour, _r.minute, now),
    );
    await ref.read(remindersProvider.notifier).upsert(r);
    final exact = await svc.canBeExact();
    navigator.pop();
    messenger.hideCurrentSnackBar();
    messenger.showSnackBar(
      SnackBar(
        content: Text(
          !allowed
              ? 'Saved, but notifications are off for HourScape. Turn them on in Android settings.'
              : exact
              ? 'Reminder set for ${clockLabel(r.hour, r.minute, use24h: true)} in ${r.cityName}'
              : 'Reminder set. Android may deliver it a few minutes late.',
        ),
      ),
    );
  }

  Future<void> _delete() async {
    final navigator = Navigator.of(context);
    await ref.read(remindersProvider.notifier).remove(widget.initial);
    navigator.pop();
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final use24h = MediaQuery.alwaysUse24HourFormatOf(context);
    final nowUtc = (ref.watch(minuteProvider).value ?? DateTime.now()).toUtc();
    final next = nextWallTime(_r.timezone, _r.hour, _r.minute, nowUtc);
    final here = next.toLocal();
    final hereLabel = _hm(here.hour, here.minute, use24h);

    return Padding(
      padding: EdgeInsets.fromLTRB(
        AppSpace.l,
        AppSpace.s,
        AppSpace.l,
        MediaQuery.viewInsetsOf(context).bottom + MediaQuery.paddingOf(context).bottom + AppSpace.l,
      ),
      child: Column(
        mainAxisSize: MainAxisSize.min,
        crossAxisAlignment: CrossAxisAlignment.stretch,
        children: [
          Text(
            widget.isNew ? 'Remind me in ${_r.cityName} time' : 'Reminder in ${_r.cityName}',
            style: theme.textTheme.titleLarge,
          ),
          const SizedBox(height: AppSpace.m),
          Align(
            alignment: Alignment.centerLeft,
            child: Pressable(
              child: InkWell(
                onTap: _pickTime,
                borderRadius: BorderRadius.circular(AppRadius.card),
                child: Semantics(
                  button: true,
                  label: 'Time in ${_r.cityName}: ${_hm(_r.hour, _r.minute, use24h)}. Change',
                  excludeSemantics: true,
                  child: Padding(
                    padding: const EdgeInsets.symmetric(vertical: AppSpace.xs),
                    child: Text(
                      _hm(_r.hour, _r.minute, use24h),
                      style: const TextStyle(
                        fontFamily: AppFonts.display,
                        fontFeatures: AppFonts.tabular,
                        fontSize: 56,
                        fontWeight: FontWeight.w300,
                        height: 1.05,
                      ),
                    ),
                  ),
                ),
              ),
            ),
          ),
          Text(
            'That\'s $hereLabel your time, in ${hoursMinutes(next.difference(nowUtc))}',
            style: theme.textTheme.bodyMedium,
          ),
          const SizedBox(height: AppSpace.s),
          SwitchListTile(
            contentPadding: EdgeInsets.zero,
            title: const Text('Every day'),
            subtitle: Text(_r.daily ? 'Follows ${_r.cityName}\'s clock, daylight saving included' : 'Once'),
            value: _r.daily,
            onChanged: (v) => setState(() => _r = _r.copyWith(daily: v)),
          ),
          TextField(
            controller: _label,
            textCapitalization: TextCapitalization.sentences,
            maxLength: 80,
            decoration: const InputDecoration(labelText: 'Note (optional)', hintText: 'Call Ammu'),
          ),
          const SizedBox(height: AppSpace.s),
          Row(
            children: [
              if (!widget.isNew)
                TextButton.icon(
                  onPressed: _saving ? null : _delete,
                  icon: const Icon(Icons.delete_outline),
                  label: const Text('Delete'),
                ),
              const Spacer(),
              FilledButton(
                onPressed: _saving ? null : _save,
                style: FilledButton.styleFrom(minimumSize: const Size(120, 48)),
                child: const Text('Save'),
              ),
            ],
          ),
        ],
      ),
    );
  }
}
