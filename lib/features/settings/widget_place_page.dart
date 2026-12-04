import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:home_widget/home_widget.dart';

import '../../data/models/city.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../../theme/motion.dart';
import '../../widgets_sync/widget_sync.dart';
import '../cities/places_list.dart';

/// P2-04: the launcher opened the app to choose which place a home-screen
/// widget shows (when it is added on Android 11 and older, or from the
/// widget's long-press "Reconfigure" on 12+). Picking a place renders its
/// picture, then hands control back to the launcher.
class WidgetPlacePage extends ConsumerStatefulWidget {
  const WidgetPlacePage({super.key, required this.widgetId});

  final int widgetId;

  @override
  ConsumerState<WidgetPlacePage> createState() => _WidgetPlacePageState();
}

class _WidgetPlacePageState extends ConsumerState<WidgetPlacePage> {
  String? _current;
  String? _applying;

  @override
  void initState() {
    super.initState();
    HomeWidget.getWidgetData<String>(WidgetSync.choiceKey(widget.widgetId)).then((id) {
      if (mounted && id != null) setState(() => _current = id);
    });
  }

  Future<void> _choose(City city) async {
    if (_applying != null) return;
    setState(() => _applying = city.id);
    await HomeWidget.saveWidgetData<String>(WidgetSync.choiceKey(widget.widgetId), city.id);
    await WidgetSync.updateAll();
    await HomeWidget.finishHomeWidgetConfigure();
  }

  @override
  Widget build(BuildContext context) {
    final saved = ref.watch(savedCitiesProvider);
    final theme = Theme.of(context);
    final margin = AppSpace.margin(MediaQuery.sizeOf(context).width);
    return Scaffold(
      appBar: AppBar(
        // Leaving without a choice keeps the widget as it was.
        leading: const CloseButton(onPressed: SystemNavigator.pop),
        title: const Text('Place for this widget'),
        bottom: _applying == null
            ? null
            : const PreferredSize(preferredSize: Size.fromHeight(2), child: LinearProgressIndicator(minHeight: 2)),
      ),
      body: saved.when(
        loading: () => const Center(child: CircularProgressIndicator()),
        error: (_, _) => const SizedBox.shrink(),
        data: (places) => ListView(
          padding: EdgeInsets.fromLTRB(margin, AppSpace.s, margin, MediaQuery.paddingOf(context).bottom + AppSpace.l),
          children: [
            Text(
              places.isEmpty
                  ? 'Add a place first, then choose it here.'
                  : 'The widget shows this place\'s time, sky and weather.',
              style: theme.textTheme.bodyLarge,
            ),
            const SizedBox(height: AppSpace.m),
            for (final (i, c) in places.indexed)
              Padding(
                padding: const EdgeInsets.only(bottom: AppSpace.s),
                child: EntranceMotion(
                  delay: EntranceMotion.stagger(i),
                  child: Semantics(
                    selected: (_current ?? places.first.id) == c.id,
                    child: Pressable(
                      child: PlaceRow(
                        city: c,
                        selected: (_current ?? places.first.id) == c.id,
                        onTap: () => _choose(c),
                      ),
                    ),
                  ),
                ),
              ),
            const SizedBox(height: AppSpace.s),
            Align(
              alignment: Alignment.centerLeft,
              child: TextButton.icon(
                onPressed: _applying == null ? () => showAddPlaceSheet(context) : null,
                icon: const Icon(Icons.add),
                label: const Text('Add a place'),
              ),
            ),
          ],
        ),
      ),
    );
  }
}
