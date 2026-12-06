import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../data/models/city.dart';
import '../../engine/scene_assets.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../../widgets_sync/widget_sync.dart';
import '../cities/landmark_gallery.dart';
import '../lab/scene_lab_page.dart';
import '../shell/launch_reveal.dart';

/// Shows Settings › Developer options, in release builds too, for testing on
/// a phone. Set to false before the Play release (docs/HANDOFF.md).
const kDevTools = true;

/// Tools for seeing what the app rarely shows: every landmark at once,
/// holidays, forced weather, the sky's rare passers-by, first downloads and
/// the first run.
class DevOptionsPage extends ConsumerStatefulWidget {
  const DevOptionsPage({super.key});

  @override
  ConsumerState<DevOptionsPage> createState() => _DevOptionsPageState();
}

class _DevOptionsPageState extends ConsumerState<DevOptionsPage> {
  /// "3 / 250" while downloading every scene; null when idle.
  String? _downloading;
  late Future<int> _bytes = SceneAssets.instance.downloadedBytes();

  void _say(String text) => ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(text)));

  Future<bool> _confirm(String title, String body, String action) async =>
      await showDialog<bool>(
        context: context,
        builder: (context) => AlertDialog(
          title: Text(title),
          content: Text(body),
          actions: [
            TextButton(onPressed: () => Navigator.pop(context, false), child: const Text('Cancel')),
            FilledButton(onPressed: () => Navigator.pop(context, true), child: Text(action)),
          ],
        ),
      ) ??
      false;

  Future<void> _addEveryLandmark(List<City> fresh) async {
    if (fresh.isEmpty) return;
    final ok = await _confirm(
      'Add ${fresh.length} places?',
      'One place for every landmark scene not in your list yet. Their scenes download in the background '
          '(roughly 0.6 MB each).',
      'Add all',
    );
    if (!ok) return;
    await ref.read(savedCitiesProvider.notifier).addAll(fresh);
    if (mounted) _say('Added ${fresh.length} places');
  }

  Future<void> _keepFirst(List<City> saved) async {
    if (saved.length < 2) return;
    final ok = await _confirm(
      'Keep only ${saved.first.name}?',
      'Removes the other ${saved.length - 1} places from your list.',
      'Remove',
    );
    if (!ok) return;
    await ref.read(savedCitiesProvider.notifier).replaceAll([saved.first]);
    if (mounted) _say('Back to one place');
  }

  Future<void> _downloadAll() async {
    final catalog = await SceneCatalogLoader.load();
    final remote = catalog.landmarks.where((l) => l.isRemote).toList();
    var failed = 0;
    for (var i = 0; i < remote.length; i++) {
      if (!mounted) return;
      setState(() => _downloading = '${i + 1} / ${remote.length}');
      if (!await SceneAssets.instance.prefetch(remote[i])) failed++;
    }
    if (!mounted) return;
    setState(() {
      _downloading = null;
      _bytes = SceneAssets.instance.downloadedBytes();
    });
    _say(failed == 0 ? 'Every scene is on the phone' : '$failed scenes could not download');
  }

  Future<void> _clearDownloads() async {
    final ok = await _confirm(
      'Delete downloaded scenes?',
      'Landmarks that are not bundled show their generic stand-in until they download again, '
          'which they do the next time they are shown with a connection.',
      'Delete',
    );
    if (!ok) return;
    await SceneAssets.instance.clearDownloads();
    ref.invalidate(sceneImagesProvider);
    ref.invalidate(sceneAllImagesProvider);
    if (!mounted) return;
    setState(() => _bytes = SceneAssets.instance.downloadedBytes());
    _say('Downloaded scenes deleted');
  }

  Future<void> _replayOnboarding() async {
    final ok = await _confirm(
      'Replay the first run?',
      'Shows onboarding again from the welcome. Finishing it replaces your places with the ones you pick there.',
      'Replay',
    );
    if (!ok || !mounted) return;
    LaunchReveal.played = false;
    Navigator.of(context).popUntil((r) => r.isFirst);
    await ref.read(settingsProvider.notifier).update((s) => s.copyWith(onboarded: false));
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final lab = ref.watch(sceneLabProvider);
    final saved = ref.watch(savedCitiesProvider).value ?? const <City>[];
    final savedIds = {for (final c in saved) c.id};
    final landmarks = ref.watch(landmarkPlacesProvider).value;
    final fresh = [
      for (final p in landmarks ?? const <LandmarkPlace>[])
        if (!savedIds.contains(p.city.id)) p.city,
    ];

    Widget section(String title) => Padding(
      padding: const EdgeInsets.fromLTRB(AppSpace.m, AppSpace.l, AppSpace.m, AppSpace.s),
      child: Text(title, style: theme.textTheme.titleMedium),
    );

    return Scaffold(
      appBar: AppBar(title: const Text('Developer options')),
      body: ListView(
        padding: EdgeInsets.only(bottom: MediaQuery.paddingOf(context).bottom + AppSpace.l),
        children: [
          Padding(
            padding: const EdgeInsets.fromLTRB(AppSpace.m, AppSpace.s, AppSpace.m, 0),
            child: Text(
              'For testing on this phone. Removed before release.',
              style: theme.textTheme.bodySmall,
            ),
          ),
          section('Places'),
          ListTile(
            leading: const Icon(Icons.account_balance_outlined),
            title: const Text('Add every landmark place'),
            subtitle: Text(
              landmarks == null
                  ? 'Counting landmarks…'
                  : fresh.isEmpty
                  ? 'All ${landmarks.length} landmark places are in your list.'
                  : '${fresh.length} of ${landmarks.length} landmark places are not in your list yet.',
            ),
            enabled: fresh.isNotEmpty,
            onTap: () => _addEveryLandmark(fresh),
          ),
          ListTile(
            leading: const Icon(Icons.layers_clear_outlined),
            title: const Text('Keep only the first place'),
            subtitle: Text('You have ${saved.length} places.'),
            enabled: saved.length > 1,
            onTap: () => _keepFirst(saved),
          ),
          section('Sky'),
          ListTile(
            leading: const Icon(Icons.tune_rounded),
            title: const Text('Scene lab'),
            subtitle: const Text('Move the clock ±24 h, force any weather, preview any holiday on every place'),
            trailing: const Icon(Icons.chevron_right),
            onTap: () => Navigator.of(context).push(MaterialPageRoute(builder: (_) => const SceneLabPage())),
          ),
          SwitchListTile(
            secondary: const Icon(Icons.auto_awesome_outlined),
            title: const Text('Sky showcase'),
            subtitle: const Text(
              'Shooting stars, birds and planes every few seconds. Stars show only at night: move the clock in '
              'the Scene lab. Needs Reduce motion and battery saver off.',
            ),
            value: lab.showcase,
            onChanged: ref.read(sceneLabProvider.notifier).setShowcase,
          ),
          if (lab.offset != Duration.zero || lab.weather != null || lab.festival != null || lab.showcase)
            ListTile(
              leading: const Icon(Icons.restart_alt),
              title: const Text('Back to the real sky'),
              subtitle: const Text('Clears every Scene lab override and the showcase'),
              onTap: ref.read(sceneLabProvider.notifier).reset,
            ),
          section('Scenes'),
          FutureBuilder<int>(
            future: _bytes,
            builder: (context, snap) => ListTile(
              leading: const Icon(Icons.download_outlined),
              title: const Text('Download every scene now'),
              subtitle: Text(
                _downloading != null
                    ? 'Downloading $_downloading…'
                    : 'On the phone: ${((snap.data ?? 0) / 1e6).toStringAsFixed(1)} MB',
              ),
              trailing: _downloading != null
                  ? const SizedBox.square(dimension: 20, child: CircularProgressIndicator(strokeWidth: 2))
                  : null,
              enabled: _downloading == null,
              onTap: _downloadAll,
            ),
          ),
          ListTile(
            leading: const Icon(Icons.delete_outline),
            title: const Text('Delete downloaded scenes'),
            subtitle: const Text('Test first downloads and the offline stand-ins'),
            enabled: _downloading == null,
            onTap: _clearDownloads,
          ),
          section('Home screen'),
          ListTile(
            leading: const Icon(Icons.widgets_outlined),
            title: const Text('Refresh widgets now'),
            subtitle: const Text('Redraws every home-screen widget with the current sky'),
            onTap: () async {
              await WidgetSync.updateAll();
              if (mounted) _say('Widgets refreshed');
            },
          ),
          section('First run'),
          ListTile(
            leading: const Icon(Icons.replay),
            title: const Text('Replay onboarding'),
            subtitle: const Text('The welcome, home, places and widget steps, then the launch reveal'),
            onTap: _replayOnboarding,
          ),
        ],
      ),
    );
  }
}
