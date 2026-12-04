import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/time/city_time.dart';
import '../../core/time/time_format.dart';
import '../../data/models/city.dart';
import '../../data/models/reminder.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import 'reminder_sheet.dart';

/// All reminders (P3-06): on/off, edit, swipe to delete with Undo, and a
/// button to add one for any saved place.
class RemindersPage extends ConsumerWidget {
  const RemindersPage({super.key});

  Future<void> _add(BuildContext context, WidgetRef ref) async {
    final places = ref.read(savedCitiesProvider).value ?? const [];
    if (places.isEmpty) return;
    final now = DateTime.now().toUtc();
    final city = places.length == 1
        ? places.first
        : await showModalBottomSheet<City>(
            context: context,
            useSafeArea: true,
            builder: (context) => ListView(
              shrinkWrap: true,
              padding: const EdgeInsets.only(bottom: AppSpace.m),
              children: [
                const ListTile(title: Text('Which place\'s time?')),
                for (final c in places)
                  ListTile(
                    leading: const Icon(Icons.place_outlined),
                    title: Text(c.name),
                    subtitle: Text(c.country),
                    onTap: () => Navigator.of(context).pop(c),
                  ),
              ],
            ),
          );
    if (city == null || !context.mounted) return;
    await showReminderSheet(context, draftReminder(city, now));
  }

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final reminders = ref.watch(remindersProvider);
    final use24h = MediaQuery.alwaysUse24HourFormatOf(context);
    final theme = Theme.of(context);

    String hm(int h, int m) {
      final t = clockLabel(h, m, use24h: use24h);
      return use24h ? t : '$t ${amPm(h)}';
    }

    return Scaffold(
      appBar: AppBar(title: const Text('Reminders')),
      floatingActionButton: FloatingActionButton.extended(
        onPressed: () => _add(context, ref),
        icon: const Icon(Icons.alarm_add),
        label: const Text('New reminder'),
      ),
      body: reminders.when(
        loading: () => const Center(child: CircularProgressIndicator()),
        error: (_, _) => const SizedBox.shrink(),
        data: (list) {
          if (list.isEmpty) {
            return Padding(
              padding: const EdgeInsets.all(AppSpace.l),
              child: Text(
                'Get a nudge at a time in another place, like 9:00 in London. '
                'Add one here, or from a place\'s details.',
                style: theme.textTheme.bodyLarge,
              ),
            );
          }
          final now = DateTime.now().toUtc();
          return ListView(
            padding: EdgeInsets.only(bottom: MediaQuery.paddingOf(context).bottom + 96),
            children: [
              for (final r in list)
                Dismissible(
                  key: ValueKey('reminder-${r.id}'),
                  direction: DismissDirection.endToStart,
                  background: Container(
                    alignment: Alignment.centerRight,
                    padding: const EdgeInsets.only(right: AppSpace.l),
                    color: theme.colorScheme.surfaceContainerHigh,
                    child: const Icon(Icons.delete_outline),
                  ),
                  onDismissed: (_) {
                    final notifier = ref.read(remindersProvider.notifier);
                    notifier.remove(r);
                    ScaffoldMessenger.of(context)
                      ..hideCurrentSnackBar()
                      ..showSnackBar(
                        SnackBar(
                          content: const Text('Reminder deleted'),
                          action: SnackBarAction(label: 'Undo', onPressed: () => notifier.upsert(r)),
                        ),
                      );
                  },
                  child: _ReminderTile(reminder: r, hm: hm, now: now),
                ),
            ],
          );
        },
      ),
    );
  }
}

class _ReminderTile extends ConsumerWidget {
  const _ReminderTile({required this.reminder, required this.hm, required this.now});

  final Reminder reminder;
  final String Function(int, int) hm;
  final DateTime now;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final r = reminder;
    final next = r.daily || r.onceUtc == null ? nextWallTime(r.timezone, r.hour, r.minute, now) : r.onceUtc!;
    final here = next.toLocal();
    final details = [
      if (r.label.isNotEmpty) r.label,
      r.daily ? 'Every day' : (r.isPast(now) ? 'Done' : 'Once'),
      '${hm(here.hour, here.minute)} your time',
    ].join(' · ');
    return ListTile(
      leading: Icon(r.enabled ? Icons.alarm : Icons.alarm_off, color: r.enabled ? AppColors.accent : null),
      title: Text(
        '${hm(r.hour, r.minute)} in ${r.cityName}',
        style: const TextStyle(fontFamily: AppFonts.display, fontSize: 20, fontFeatures: AppFonts.tabular),
      ),
      subtitle: Text(details),
      trailing: Switch(
        value: r.enabled,
        onChanged: (v) => ref.read(remindersProvider.notifier).setEnabled(r, v),
      ),
      onTap: () => showReminderSheet(context, r, isNew: false),
    );
  }
}
