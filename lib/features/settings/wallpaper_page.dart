import 'dart:io';

import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:home_widget/home_widget.dart';

import '../../data/models/city.dart';
import '../../engine/scene_view.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../../widgets_sync/widget_sync.dart';

/// Live wallpaper (P3-02): pick a place, preview it, and open Android's
/// wallpaper preview to set it. The picture refreshes with the widgets
/// (about every 30 minutes and when HourScape opens); rain, snow and
/// lightning are animated by SceneWallpaperService.
class WallpaperPage extends ConsumerStatefulWidget {
  const WallpaperPage({super.key});

  @override
  ConsumerState<WallpaperPage> createState() => _WallpaperPageState();
}

class _WallpaperPageState extends ConsumerState<WallpaperPage> {
  static const _channel = MethodChannel('hourscape/wallpaper');
  static bool get _supported => !kIsWeb && Platform.isAndroid;

  String? _choice;
  bool _active = false;
  bool _busy = false;
  late final AppLifecycleListener _lifecycle;

  @override
  void initState() {
    super.initState();
    _lifecycle = AppLifecycleListener(onResume: _refresh);
    _refresh();
  }

  @override
  void dispose() {
    _lifecycle.dispose();
    super.dispose();
  }

  Future<void> _refresh() async {
    if (!_supported) return;
    try {
      final choice = await HomeWidget.getWidgetData<String>('wallpaper_choice');
      final active = await _channel.invokeMethod<bool>('active') ?? false;
      if (!mounted) return;
      setState(() {
        _choice = choice;
        _active = active;
      });
    } catch (_) {}
  }

  Future<void> _choose(City c) async {
    setState(() => _choice = c.id);
    if (!_supported) return;
    await HomeWidget.saveWidgetData<String>('wallpaper_choice', c.id);
    if (_active) await WidgetSync.updateAll(wallpaper: true);
  }

  Future<void> _set() async {
    if (!_supported) return;
    setState(() => _busy = true);
    final view = View.of(context);
    final px = view.physicalSize;
    await HomeWidget.saveWidgetData<int>('wallpaper_w', px.width.round());
    await HomeWidget.saveWidgetData<int>('wallpaper_h', px.height.round());
    await WidgetSync.updateAll(wallpaper: true);
    try {
      await _channel.invokeMethod<bool>('open');
    } catch (_) {}
    if (mounted) setState(() => _busy = false);
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final places = ref.watch(savedCitiesProvider).value ?? const <City>[];
    final city = places.where((c) => c.id == _choice).firstOrNull ?? places.firstOrNull;

    return Scaffold(
      appBar: AppBar(title: const Text('Live wallpaper')),
      body: ListView(
        padding: EdgeInsets.fromLTRB(AppSpace.m, AppSpace.s, AppSpace.m, MediaQuery.paddingOf(context).bottom + AppSpace.l),
        children: [
          Text(
            'Your home screen shows a place under its real sky: day, dusk and night as they happen there. '
            'Rain and snow fall live, as in the app; the sky and light update about every 30 minutes. '
            'In battery saver it stays still.',
            style: theme.textTheme.bodyLarge,
          ),
          const SizedBox(height: AppSpace.m),
          if (city != null)
            Center(
              child: ClipRRect(
                borderRadius: BorderRadius.circular(22),
                child: SizedBox(width: 180, height: 380, child: _Preview(city: city)),
              ),
            ),
          const SizedBox(height: AppSpace.m),
          Text('Place', style: theme.textTheme.titleMedium),
          RadioGroup<String>(
            groupValue: city?.id,
            onChanged: (id) {
              final c = places.where((p) => p.id == id).firstOrNull;
              if (c != null) _choose(c);
            },
            child: Column(
              children: [
                for (final c in places)
                  RadioListTile<String>(
                    value: c.id,
                    title: Text(c.name),
                    subtitle: Text(c.country),
                  ),
              ],
            ),
          ),
          const SizedBox(height: AppSpace.m),
          FilledButton.icon(
            onPressed: _busy || city == null ? null : _set,
            style: FilledButton.styleFrom(minimumSize: const Size.fromHeight(52)),
            icon: const Icon(Icons.wallpaper),
            label: Text(_active ? 'Update wallpaper' : 'Set as wallpaper'),
          ),
          if (_active) ...[
            const SizedBox(height: AppSpace.s),
            Text('HourScape is your wallpaper.', style: theme.textTheme.bodyMedium),
          ],
        ],
      ),
    );
  }
}

class _Preview extends ConsumerWidget {
  const _Preview({required this.city});

  final City city;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final frame = ref.watch(sceneFrameProvider(city));
    final images = ref.watch(sceneImagesProvider(city)).value;
    return LayoutBuilder(
      builder: (context, box) => SceneView(
        frame: frame,
        images: images,
        seedKey: city.id,
        reserveTop: box.maxHeight * 0.3,
        reserveBottom: box.maxHeight * 0.12,
      ),
    );
  }
}
