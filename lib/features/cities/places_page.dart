import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../providers.dart';
import '../../theme/motion.dart';
import '../settings/settings_page.dart';
import 'places_list.dart';

/// Phone screen for the saved places. Tapping a place returns its index, so
/// the clock can jump to it; as a dock tab, [onSelect] gets it instead.
class PlacesPage extends ConsumerWidget {
  const PlacesPage({super.key, this.onSelect});

  /// Set when this is the dock's Places tab (no Settings button: the dock
  /// has one).
  final ValueChanged<int>? onSelect;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final hasPlaces = ref.watch(savedCitiesProvider).value?.isNotEmpty ?? false;
    return Scaffold(
      appBar: AppBar(
        title: const Text('Places'),
        actions: [
          if (onSelect == null)
            IconButton(
              onPressed: () => Navigator.of(context).push(MaterialPageRoute(builder: (_) => const SettingsPage())),
              icon: const Icon(Icons.settings_outlined),
              tooltip: 'Settings',
            ),
        ],
      ),
      floatingActionButton: hasPlaces
          ? Pressable(
              child: FloatingActionButton.extended(
                onPressed: () => showAddPlaceSheet(context),
                icon: const Icon(Icons.add),
                label: const Text('Add place'),
              ),
            )
          : null,
      body: SafeArea(top: false, child: PlacesList(onSelect: onSelect ?? (i) => Navigator.of(context).pop(i))),
    );
  }
}
