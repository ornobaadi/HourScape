import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/calendar/festivals.dart';
import '../../data/models/weather.dart';
import '../../providers.dart';
import '../../widgets_sync/widget_sync.dart';

/// Phase 0 tool: scrub the clock ±24 h and force any weather, so you can judge
/// every lighting/weather combination of a scene in seconds. Ship it hidden
/// (e.g. behind a long-press) or remove it in release builds.
class SceneLabPage extends ConsumerWidget {
  const SceneLabPage({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final lab = ref.watch(sceneLabProvider);
    final notifier = ref.read(sceneLabProvider.notifier);
    final cities = ref.watch(savedCitiesProvider).value ?? const [];
    final frame = cities.isEmpty ? null : ref.watch(sceneFrameProvider(cities.first));
    final hours = lab.offset.inMinutes / 60;

    return Scaffold(
      appBar: AppBar(
        title: const Text('Scene lab'),
        actions: [TextButton(onPressed: notifier.reset, child: const Text('Reset'))],
      ),
      body: ListView(
        padding: const EdgeInsets.all(20),
        children: [
          Text('Time offset: ${hours >= 0 ? '+' : ''}${hours.toStringAsFixed(2)} h',
              style: Theme.of(context).textTheme.titleMedium),
          Slider(
            min: -24,
            max: 24,
            divisions: 192, // 15-minute steps
            value: hours.clamp(-24.0, 24.0),
            label: '${hours.toStringAsFixed(2)} h',
            onChanged: (v) => notifier.setOffset(Duration(minutes: (v * 60).round())),
          ),
          if (frame != null)
            Text('${cities.first.name}: sun ${frame.sun.elevation.toStringAsFixed(1)}° '
                'at ${frame.sun.azimuth.toStringAsFixed(0)}°, night ${frame.look.night.toStringAsFixed(2)}, '
                'layers ${frame.weights.map((k, v) => MapEntry(k.name, v.toStringAsFixed(2)))}'),
          const SizedBox(height: 28),
          Text('Weather', style: Theme.of(context).textTheme.titleMedium),
          const SizedBox(height: 8),
          Wrap(
            spacing: 8,
            runSpacing: 8,
            children: [
              ChoiceChip(
                label: const Text('Live'),
                selected: lab.weather == null,
                onSelected: (_) => notifier.setWeather(null),
              ),
              for (final c in WeatherCondition.values)
                ChoiceChip(
                  label: Text(c.label),
                  selected: lab.weather == c,
                  onSelected: (_) => notifier.setWeather(c),
                ),
            ],
          ),
          const SizedBox(height: 28),
          Text('Holiday decorations', style: Theme.of(context).textTheme.titleMedium),
          const SizedBox(height: 8),
          Wrap(
            spacing: 8,
            runSpacing: 8,
            children: [
              ChoiceChip(
                label: const Text('Calendar'),
                selected: lab.festival == null,
                onSelected: (_) => notifier.setFestival(null),
              ),
              for (final f in Festival.values)
                ChoiceChip(
                  label: Text(f.title),
                  selected: lab.festival == f,
                  onSelected: (_) => notifier.setFestival(f),
                ),
            ],
          ),
          const SizedBox(height: 28),
          OutlinedButton.icon(
            onPressed: () async {
              await WidgetSync.updateAll();
              if (context.mounted) {
                ScaffoldMessenger.of(context)
                    .showSnackBar(const SnackBar(content: Text('Home-screen widget refreshed')));
              }
            },
            icon: const Icon(Icons.widgets_outlined),
            label: const Text('Refresh home-screen widget now'),
          ),
        ],
      ),
    );
  }
}
