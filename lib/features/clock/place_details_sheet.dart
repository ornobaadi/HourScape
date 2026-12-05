import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/solar/solar.dart';
import '../../core/time/city_time.dart';
import '../../core/time/time_format.dart';
import '../../data/models/city.dart';
import '../../data/models/settings.dart';
import '../../data/models/weather.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../../theme/motion.dart';
import '../common/weather_icon.dart';
import '../reminders/reminder_sheet.dart';
import '../share/share_sky.dart';

Future<void> showPlaceDetails(BuildContext context, City city) => showModalBottomSheet<void>(
      context: context,
      isScrollControlled: true,
      useSafeArea: true,
      sheetAnimationStyle: AppMotion.sheet,
      builder: (_) => PlaceDetailsSheet(city: city),
    );

/// Sun, moon and the next hours of weather for one place (PRD F5, P1).
class PlaceDetailsSheet extends ConsumerWidget {
  const PlaceDetailsSheet({super.key, required this.city});

  final City city;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final theme = Theme.of(context);
    final frame = ref.watch(sceneFrameProvider(city));
    final wx = ref.watch(weatherProvider(city)).value;
    final unit = ref.watch(settingsProvider).tempUnit;
    final use24h = MediaQuery.alwaysUse24HourFormatOf(context);

    final now = frame.utc;
    final local = cityTime(city, now);
    final midnight = cityMidnightUtc(city, now);
    final sun = ref.watch(sunEventsProvider((city: city, midnightUtc: midnight)));

    String hm(DateTime utc) {
      final t = cityTime(city, utc);
      final s = clockLabel(t.hour, t.minute, use24h: use24h);
      return use24h ? s : '$s ${amPm(t.hour)}';
    }

    String dur(Duration d) => '${d.inHours} h ${d.inMinutes % 60} min';

    final polarUp = sun.sunrise == null && sun.sunset == null
        ? solarPosition(sun.solarNoon, city.lat, city.lon).elevation > 0
        : null;

    final facts = <(IconData, String, String)>[
      (Icons.wb_twilight, 'Sunrise', sun.sunrise != null ? hm(sun.sunrise!) : (polarUp == true ? 'Up all day' : 'None today')),
      (Icons.nights_stay_outlined, 'Sunset', sun.sunset != null ? hm(sun.sunset!) : (polarUp == true ? 'None today' : 'Down all day')),
      (Icons.timelapse, 'Daylight', sun.dayLength != null ? dur(sun.dayLength!) : (polarUp == true ? '24 h' : '0 h')),
      (Icons.light_mode_outlined, 'Solar noon', hm(sun.solarNoon)),
      (Icons.dark_mode_outlined, 'Moon', '${frame.moon.name}, ${(frame.moon.illumination * 100).round()}% lit'),
      if (wx != null) (Icons.air, 'Wind', formatWind(wx.windKph, unit)),
      if (wx != null) (Icons.water_drop_outlined, 'Rain, last hour', formatPrecip(wx.precipitationMm, unit)),
    ];

    // The app clock (not DateTime.now) so tests, and any clock override, drive the forecast too.
    final nowUtc = (ref.watch(minuteProvider).value ?? DateTime.now()).toUtc();
    final hourStart = nowUtc.subtract(const Duration(minutes: 59));
    final hours = (wx?.hourly ?? const []).where((h) => h.timeUtc.isAfter(hourStart)).take(12).toList();

    return DraggableScrollableSheet(
      expand: false,
      initialChildSize: 0.7,
      maxChildSize: 0.95,
      builder: (context, controller) => ListView(
        controller: controller,
        padding: EdgeInsets.fromLTRB(AppSpace.l, 0, AppSpace.l, MediaQuery.paddingOf(context).bottom + AppSpace.l),
        children: [
          Row(
            children: [
              Expanded(child: Text(city.name, style: theme.textTheme.headlineMedium)),
              IconButton(
                onPressed: () => shareSky(context, ref, city),
                icon: const Icon(Icons.ios_share),
                tooltip: 'Share this sky',
              ),
            ],
          ),
          const SizedBox(height: AppSpace.xs),
          Text(
            '${[city.admin, city.country].whereType<String>().join(', ')} · ${utcLabel(local.timeZoneOffset)}',
            style: theme.textTheme.bodySmall,
          ),
          if (wx != null) ...[
            const SizedBox(height: AppSpace.l),
            Row(
              children: [
                Icon(weatherIcon(wx.condition, night: frame.look.night > 0.5), size: 32),
                const SizedBox(width: AppSpace.m),
                Text(
                  formatTemp(wx.temperatureC, unit),
                  style: theme.textTheme.headlineMedium?.copyWith(fontFeatures: AppFonts.tabular),
                ),
                const SizedBox(width: AppSpace.m),
                Expanded(child: Text(wx.condition.label, style: theme.textTheme.titleMedium)),
              ],
            ),
            if (dayRange(wx.hourly, midnight) case final r?) ...[
              const SizedBox(height: AppSpace.xs),
              Text(
                'High ${formatTemp(r.high, unit)} · Low ${formatTemp(r.low, unit)}',
                style: theme.textTheme.bodyMedium?.copyWith(fontFeatures: AppFonts.tabular),
              ),
            ],
          ],
          const SizedBox(height: AppSpace.m),
          Wrap(
            spacing: AppSpace.s,
            runSpacing: AppSpace.s,
            children: [
              OutlinedButton.icon(
                onPressed: () => showReminderSheet(context, draftReminder(city, nowUtc)),
                icon: const Icon(Icons.alarm_add),
                label: Text('Remind me in ${city.name} time'),
              ),

            ],
          ),
          const SizedBox(height: AppSpace.l),
          Text('Next hours', style: theme.textTheme.titleMedium),
          const SizedBox(height: AppSpace.s),
          if (hours.isEmpty)
            Text('The hourly forecast appears once HourScape has been online.', style: theme.textTheme.bodyMedium)
          else
            SizedBox(
              height: MediaQuery.textScalerOf(context).scale(96),
              child: ListView.separated(
                scrollDirection: Axis.horizontal,
                itemCount: hours.length,
                separatorBuilder: (_, _) => const SizedBox(width: AppSpace.s),
                itemBuilder: (context, i) {
                  final h = hours[i];
                  final t = cityTime(city, h.timeUtc);
                  final night = t.hour < 6 || t.hour >= 18;
                  return Semantics(
                    label: '${i == 0 ? 'Now' : hm(h.timeUtc)}, ${spokenTemp(h.temperatureC, unit)}, ${h.condition.label}',
                    excludeSemantics: true,
                    child: Container(
                      width: 64,
                      padding: const EdgeInsets.symmetric(vertical: AppSpace.s),
                      decoration: BoxDecoration(
                        color: theme.colorScheme.surfaceContainerHigh,
                        borderRadius: BorderRadius.circular(16),
                      ),
                      child: Column(
                        mainAxisAlignment: MainAxisAlignment.spaceEvenly,
                        children: [
                          Text(
                            i == 0 ? 'Now' : (use24h ? twoDigits(t.hour) : '${t.hour % 12 == 0 ? 12 : t.hour % 12} ${amPm(t.hour)}'),
                            style: theme.textTheme.bodySmall,
                          ),
                          Icon(weatherIcon(h.condition, night: night), size: 20),
                          Text(
                            formatTemp(h.temperatureC, unit),
                            style: theme.textTheme.titleMedium?.copyWith(fontFeatures: AppFonts.tabular),
                          ),
                        ],
                      ),
                    ),
                  );
                },
              ),
            ),
          const SizedBox(height: AppSpace.l),
          for (final (icon, title, value) in facts)
            MergeSemantics(
              child: Padding(
                padding: const EdgeInsets.symmetric(vertical: AppSpace.s),
                child: Row(
                  children: [
                    Icon(icon, size: 22, color: theme.colorScheme.onSurfaceVariant),
                    const SizedBox(width: AppSpace.m),
                    Expanded(child: Text(title, style: theme.textTheme.bodyLarge)),
                    Flexible(
                      child: Text(
                        value,
                        textAlign: TextAlign.end,
                        style: theme.textTheme.bodyLarge?.copyWith(fontWeight: FontWeight.w600, fontFeatures: AppFonts.tabular),
                      ),
                    ),
                  ],
                ),
              ),
            ),
          const SizedBox(height: AppSpace.m),
          Text('Weather data by Open-Meteo.com', style: theme.textTheme.bodySmall),
        ],
      ),
    );
  }
}
