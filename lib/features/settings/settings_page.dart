import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../data/models/settings.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../lab/scene_lab_page.dart';
import '../reminders/reminders_page.dart';
import 'wallpaper_page.dart';
import 'widget_help_page.dart';

class SettingsPage extends ConsumerWidget {
  const SettingsPage({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final s = ref.watch(settingsProvider);
    final notifier = ref.read(settingsProvider.notifier);
    final theme = Theme.of(context);

    Widget section(String title) => Padding(
          padding: const EdgeInsets.fromLTRB(AppSpace.m, AppSpace.l, AppSpace.m, AppSpace.s),
          child: Text(title, style: theme.textTheme.titleMedium),
        );

    return Scaffold(
      appBar: AppBar(title: const Text('Settings')),
      body: ListView(
        padding: EdgeInsets.only(bottom: MediaQuery.paddingOf(context).bottom + AppSpace.l),
        children: [
          section('Clock'),
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: AppSpace.m),
            child: SegmentedButton<ClockFormat>(
              segments: const [
                ButtonSegment(value: ClockFormat.system, label: Text('Phone')),
                ButtonSegment(value: ClockFormat.h12, label: Text('12-hour')),
                ButtonSegment(value: ClockFormat.h24, label: Text('24-hour')),
              ],
              selected: {s.clockFormat},
              showSelectedIcon: false,
              onSelectionChanged: (v) => notifier.update((x) => x.copyWith(clockFormat: v.first)),
            ),
          ),
          section('Temperature'),
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: AppSpace.m),
            child: SegmentedButton<TempUnit>(
              segments: const [
                ButtonSegment(value: TempUnit.celsius, label: Text('°C')),
                ButtonSegment(value: TempUnit.fahrenheit, label: Text('°F')),
              ],
              selected: {s.tempUnit},
              showSelectedIcon: false,
              onSelectionChanged: (v) => notifier.update((x) => x.copyWith(tempUnit: v.first)),
            ),
          ),
          section('Motion'),
          SwitchListTile(
            title: const Text('Reduce motion'),
            subtitle: const Text('No rain, snow or cloud movement. Also on when your phone\'s "Remove animations" is on.'),
            value: s.reduceMotion,
            onChanged: (v) => notifier.update((x) => x.copyWith(reduceMotion: v)),
          ),
          section('Reminders'),
          ListTile(
            leading: const Icon(Icons.alarm),
            title: const Text("Reminders in a place's time"),
            subtitle: const Text('Like 9:00 in London, once or every day'),
            trailing: const Icon(Icons.chevron_right),
            onTap: () => Navigator.of(context).push(MaterialPageRoute(builder: (_) => const RemindersPage())),
          ),
          section('Home screen'),
          ListTile(
            leading: const Icon(Icons.battery_alert_outlined),
            title: const Text('Widget picture not updating?'),
            subtitle: const Text('Battery settings on some phones stop background updates'),
            trailing: const Icon(Icons.chevron_right),
            onTap: () => Navigator.of(context).push(MaterialPageRoute(builder: (_) => const WidgetHelpPage())),
          ),
          ListTile(
            leading: const Icon(Icons.wallpaper),
            title: const Text('Live wallpaper'),
            subtitle: const Text('A place under its real sky on your home screen'),
            trailing: const Icon(Icons.chevron_right),
            onTap: () => Navigator.of(context).push(MaterialPageRoute(builder: (_) => const WallpaperPage())),
          ),
          section('About'),
          const ListTile(
            title: Text('HourScape'),
            subtitle: Text('A world clock where every place lives under its real sky.'),
          ),
          const ListTile(
            dense: true,
            title: Text('Version'),
            // Set by CI: --dart-define=APP_VERSION="0.1.0 (build 42)".
            subtitle: Text(String.fromEnvironment('APP_VERSION', defaultValue: 'Development build')),
          ),
          const ListTile(
            dense: true,
            title: Text('Place data'),
            subtitle: Text('GeoNames (geonames.org), licensed CC BY 4.0'),
          ),
          const ListTile(
            dense: true,
            title: Text('Weather data'),
            subtitle: Text('Open-Meteo.com, licensed CC BY 4.0'),
          ),
          const ListTile(
            dense: true,
            title: Text('Fonts'),
            subtitle: Text('Gabarito and Manrope, SIL Open Font License'),
          ),
          ListTile(
            title: const Text('Open-source licences'),
            trailing: const Icon(Icons.chevron_right),
            onTap: () => showLicensePage(context: context, applicationName: 'HourScape'),
          ),
          if (kDebugMode) ...[
            section('Developer'),
            ListTile(
              leading: const Icon(Icons.tune_rounded),
              title: const Text('Scene lab'),
              subtitle: const Text('Scrub time and force weather. In release builds: long-press a place name.'),
              trailing: const Icon(Icons.chevron_right),
              onTap: () => Navigator.of(context).push(MaterialPageRoute(builder: (_) => const SceneLabPage())),
            ),
          ],
        ],
      ),
    );
  }
}
