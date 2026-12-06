import 'dart:async';

import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/time/city_time.dart';
import '../../core/time/time_format.dart';
import '../../data/models/city.dart';
import '../../engine/scene_assets.dart';
import '../../engine/scene_frame.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../../theme/motion.dart';
import '../common/landmark_thumb.dart';
import 'landmark_gallery.dart';

/// "Add a place" sheet (design.md §6).
///
/// Two views: Search (tap a place to add it and close; hold one, or tap
/// "Select", to pick several) and Landmarks (every monument as a picture by
/// region; taps pick, "Pick all" picks a whole region). Picks from both add
/// together from the bar at the bottom.
class PlaceSearchSheet extends ConsumerStatefulWidget {
  const PlaceSearchSheet({super.key});

  @override
  ConsumerState<PlaceSearchSheet> createState() => _PlaceSearchSheetState();
}

class _PlaceSearchSheetState extends ConsumerState<PlaceSearchSheet> {
  /// Picked places in the order they were picked; null when not selecting.
  Map<String, City>? _picked;

  /// Showing the landmark gallery instead of the search.
  bool _gallery = false;

  void _pickAll(List<City> cities, bool pick) {
    HapticFeedback.mediumImpact();
    setState(() {
      final picked = _picked ??= <String, City>{};
      for (final c in cities) {
        if (pick) {
          picked[c.id] = c;
        } else {
          picked.remove(c.id);
        }
      }
    });
  }

  void _toggle(City c) {
    HapticFeedback.selectionClick();
    setState(() {
      final picked = _picked ??= <String, City>{};
      if (picked.remove(c.id) == null) picked[c.id] = c;
    });
  }

  void _startSelecting([City? first]) {
    HapticFeedback.mediumImpact();
    setState(() => _picked ??= <String, City>{});
    if (first != null && !_picked!.containsKey(first.id)) {
      setState(() => _picked![first.id] = first);
    }
  }

  Future<void> _addPicked() async {
    final picked = _picked?.values.toList() ?? const <City>[];
    if (picked.isEmpty) return;
    HapticFeedback.mediumImpact();
    await ref.read(savedCitiesProvider.notifier).addAll(picked);
    if (mounted) Navigator.of(context).pop();
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final picked = _picked;
    final selecting = picked != null;
    final count = picked?.length ?? 0;
    final bottomInset = MediaQuery.viewInsetsOf(context).bottom;
    final safeBottom = MediaQuery.paddingOf(context).bottom;
    return PopScope(
      canPop: !selecting,
      onPopInvokedWithResult: (didPop, _) {
        if (!didPop) setState(() => _picked = null);
      },
      child: Padding(
        padding: EdgeInsets.only(bottom: bottomInset),
        child: SizedBox(
          height: MediaQuery.sizeOf(context).height * 0.88,
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Padding(
                padding: const EdgeInsets.fromLTRB(20, 0, AppSpace.s, AppSpace.xs),
                child: Row(
                  children: [
                    Expanded(
                      child: AnimatedSwitcher(
                        duration: AppMotion.fast,
                        layoutBuilder: (current, previous) =>
                            Stack(alignment: Alignment.centerLeft, children: [...previous, ?current]),
                        child: Text(
                          !selecting
                              ? 'Add a place'
                              : count == 0
                              ? 'Pick places'
                              : '$count picked',
                          key: ValueKey('$selecting$count'),
                          style: theme.textTheme.headlineSmall,
                        ),
                      ),
                    ),
                    TextButton(
                      onPressed: selecting ? () => setState(() => _picked = null) : _startSelecting,
                      child: Text(selecting ? 'Cancel' : 'Select'),
                    ),
                  ],
                ),
              ),
              Padding(
                padding: const EdgeInsets.fromLTRB(20, 0, 20, AppSpace.s),
                child: SegmentedButton<bool>(
                  showSelectedIcon: false,
                  segments: const [
                    ButtonSegment(value: false, icon: Icon(Icons.search), label: Text('Search')),
                    ButtonSegment(value: true, icon: Icon(Icons.account_balance_outlined), label: Text('Landmarks')),
                  ],
                  selected: {_gallery},
                  onSelectionChanged: (s) {
                    FocusScope.of(context).unfocus();
                    setState(() => _gallery = s.first);
                  },
                ),
              ),
              Padding(
                padding: const EdgeInsets.fromLTRB(20, 0, 20, AppSpace.s),
                child: AnimatedSwitcher(
                  duration: AppMotion.fast,
                  child: Text(
                    _gallery
                        ? 'Tap landmarks to pick them, then add them together.'
                        : selecting
                        ? 'Tap places to pick or unpick them.'
                        : 'Tip: hold a place to pick several.',
                    key: ValueKey('$_gallery$selecting'),
                    style: theme.textTheme.bodySmall,
                  ),
                ),
              ),
              Expanded(
                child: _gallery
                    ? LandmarkGallery(picked: picked?.keys.toSet() ?? const {}, onToggle: _toggle, onPickAll: _pickAll)
                    : PlaceSearch(
                        selected: picked?.keys.toSet(),
                        onHold: _startSelecting,
                        onPick: (c, alreadySaved) {
                          if (selecting) {
                            if (!alreadySaved) _toggle(c);
                            return;
                          }
                          if (!alreadySaved) ref.read(savedCitiesProvider.notifier).add(c);
                          Navigator.of(context).pop();
                        },
                      ),
              ),
              // The add bar slides up once something is picked.
              AnimatedSize(
                duration: AppMotion.medium,
                curve: AppMotion.emphasized,
                alignment: Alignment.topCenter,
                child: count == 0
                    ? const SizedBox(width: double.infinity)
                    : Padding(
                        padding: EdgeInsets.fromLTRB(
                          AppSpace.m,
                          AppSpace.s,
                          AppSpace.m,
                          AppSpace.m + (bottomInset > 0 ? 0 : safeBottom),
                        ),
                        child: SizedBox(
                          width: double.infinity,
                          height: 52,
                          child: FilledButton.icon(
                            onPressed: _addPicked,
                            icon: const Icon(Icons.add),
                            label: Text(count == 1 ? 'Add 1 place' : 'Add $count places'),
                          ),
                        ),
                      ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}

/// Search field plus results: popular places before typing, matches as you
/// type (debounced). Places already saved are marked "Added".
class PlaceSearch extends ConsumerStatefulWidget {
  const PlaceSearch({
    super.key,
    required this.onPick,
    this.autofocus = true,
    this.markSaved = true,
    this.selected,
    this.onHold,
  });

  /// Called with the tapped place and whether it is already saved.
  final void Function(City city, bool alreadySaved) onPick;

  /// Ids of the places picked so far; non-null while picking several, which
  /// shows a check on every row.
  final Set<String>? selected;

  /// Called when a place not yet saved is held down.
  final void Function(City city)? onHold;
  final bool autofocus;
  final bool markSaved;

  @override
  ConsumerState<PlaceSearch> createState() => _PlaceSearchState();
}

class _PlaceSearchState extends ConsumerState<PlaceSearch> {
  final _controller = TextEditingController();
  Timer? _debounce;
  String _query = '';
  late Future<List<City>> _results = _search('');

  /// Ids of the popular places in the last empty-query result; the rest of
  /// that result is "More landmarks".
  Set<String> _popularIds = const {};

  /// Matches for [q], places with their own landmark scene first (the order
  /// within each group is the search's own). With no query: the popular
  /// places, then every other place that has a landmark of its own, so the
  /// list never runs dry however many places are saved.
  Future<List<City>> _search(String q) async {
    final repo = ref.read(cityRepositoryProvider);
    final found = await repo.search(q);
    try {
      final catalog = await SceneCatalogLoader.load();
      if (q.isEmpty) {
        _popularIds = {for (final c in found) c.id};
        final all = {for (final c in await repo.all()) c.id: c};
        final extras = <City>[
          for (final l in catalog.landmarks)
            for (final id in l.cityIds)
              if (all[id] case final c? when !_popularIds.contains(id)) c,
        ];
        final seen = <String>{};
        extras
          ..retainWhere((c) => seen.add(c.id))
          ..sort((a, b) => b.population.compareTo(a.population));
        return [...found, ...extras];
      }
      bool own(City c) => catalog.ownLandmark(c) != null;
      return [...found.where(own), ...found.where((c) => !own(c))];
    } catch (_) {
      return found;
    }
  }

  void _onChanged(String q) {
    _debounce?.cancel();
    _debounce = Timer(const Duration(milliseconds: 150), () {
      if (!mounted) return;
      setState(() {
        _query = q.trim();
        _results = _search(_query);
      });
    });
  }

  void _clear() {
    _controller.clear();
    _onChanged('');
  }

  @override
  void dispose() {
    _debounce?.cancel();
    _controller.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final saved = widget.markSaved
        ? {for (final c in ref.watch(savedCitiesProvider).value ?? const <City>[]) c.id}
        : const <String>{};
    final now = (ref.watch(minuteProvider).value ?? DateTime.now()).toUtc();
    final use24h = MediaQuery.alwaysUse24HourFormatOf(context);

    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Padding(
          padding: const EdgeInsets.symmetric(horizontal: AppSpace.m),
          child: ListenableBuilder(
            listenable: _controller,
            builder: (context, _) => TextField(
              controller: _controller,
              autofocus: widget.autofocus,
              onChanged: _onChanged,
              textInputAction: TextInputAction.search,
              decoration: InputDecoration(
                prefixIcon: const Icon(Icons.search),
                hintText: 'Cities, countries',
                labelText: 'Search places',
                floatingLabelBehavior: FloatingLabelBehavior.never,
                suffixIcon: _controller.text.isEmpty
                    ? null
                    : IconButton(onPressed: _clear, icon: const Icon(Icons.close), tooltip: 'Clear search'),
              ),
            ),
          ),
        ),
        Expanded(
          child: FutureBuilder<List<City>>(
            future: _results,
            builder: (context, snap) {
              if (snap.connectionState != ConnectionState.done && !snap.hasData) {
                return const Center(child: CircularProgressIndicator());
              }
              // Places already saved are left out of the add list.
              final list = [...?snap.data?.where((c) => !saved.contains(c.id))];
              if (list.isEmpty) {
                return Padding(
                  padding: const EdgeInsets.all(AppSpace.l),
                  child: Text(
                    _query.isEmpty
                        ? 'Every landmark place is already yours. Search for any of the others.'
                        : 'No new places match "$_query". Try the city name in English, or the country.',
                    style: theme.textTheme.bodyMedium,
                  ),
                );
              }
              // Section headers (strings) between the places.
              final popular = _query.isEmpty ? list.where((c) => _popularIds.contains(c.id)).toList() : list;
              final more = _query.isEmpty ? list.where((c) => !_popularIds.contains(c.id)).toList() : const <City>[];
              final items = <Object>[
                if (_query.isNotEmpty) '${list.length} places' else if (popular.isNotEmpty) 'Popular places',
                ...popular,
                if (more.isNotEmpty) 'More landmarks · ${more.length}',
                ...more,
              ];
              return ListView.builder(
                padding: const EdgeInsets.only(bottom: AppSpace.l),
                keyboardDismissBehavior: ScrollViewKeyboardDismissBehavior.onDrag,
                itemCount: items.length,
                itemBuilder: (context, i) {
                  final item = items[i];
                  if (item is String) {
                    return Padding(
                      padding: EdgeInsets.fromLTRB(20, i == 0 ? AppSpace.m : AppSpace.l, 20, AppSpace.s),
                      child: Text(item, style: theme.textTheme.bodySmall?.copyWith(fontWeight: FontWeight.w600)),
                    );
                  }
                  final c = item as City;
                  final t = cityTime(c, now);
                  final added = saved.contains(c.id);
                  final time = clockLabel(t.hour, t.minute, use24h: use24h);
                  final night = computeFrame(utc: now, lat: c.lat, lon: c.lon).look.night > 0.5;
                  final selecting = widget.selected != null;
                  final picked = widget.selected?.contains(c.id) ?? false;
                  final timeText = Text(
                    use24h ? time : '$time ${amPm(t.hour)}',
                    style: TextStyle(
                      fontFamily: AppFonts.display,
                      fontFeatures: AppFonts.tabular,
                      fontSize: 18,
                      fontWeight: FontWeight.w500,
                      color: theme.colorScheme.onSurface,
                    ),
                  );
                  return ListTile(
                    selected: picked,
                    selectedTileColor: theme.colorScheme.primary.withValues(alpha: 0.10),
                    selectedColor: theme.colorScheme.onSurface,
                    onLongPress: added || widget.onHold == null ? null : () => widget.onHold!(c),
                    contentPadding: const EdgeInsets.only(left: 12, right: 20),
                    leading: LandmarkThumb(city: c, night: night, size: 48),
                    title: Text(c.name, style: theme.textTheme.titleMedium),
                    subtitle: Text(
                      [c.admin, c.country].whereType<String>().join(', '),
                      maxLines: 1,
                      overflow: TextOverflow.ellipsis,
                    ),
                    trailing: added
                        ? Row(
                            mainAxisSize: MainAxisSize.min,
                            children: [
                              Icon(Icons.check, size: 18, color: theme.colorScheme.onSurfaceVariant),
                              const SizedBox(width: AppSpace.xs),
                              Text('Added', style: theme.textTheme.bodySmall),
                            ],
                          )
                        : !selecting
                        ? timeText
                        : Row(
                            mainAxisSize: MainAxisSize.min,
                            children: [
                              timeText,
                              const SizedBox(width: AppSpace.m),
                              _PickMark(on: picked),
                            ],
                          ),
                    onTap: () => widget.onPick(c, added),
                  );
                },
              );
            },
          ),
        ),
      ],
    );
  }
}

/// The round check on a row while picking several places.
class _PickMark extends StatelessWidget {
  const _PickMark({required this.on});

  final bool on;

  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    return Semantics(
      checked: on,
      child: AnimatedContainer(
        duration: AppMotion.fast,
        curve: AppMotion.emphasized,
        width: 24,
        height: 24,
        decoration: BoxDecoration(
          shape: BoxShape.circle,
          color: on ? scheme.primary : Colors.transparent,
          border: Border.all(color: on ? scheme.primary : scheme.outline, width: 1.6),
        ),
        child: AnimatedScale(
          scale: on ? 1 : 0,
          duration: AppMotion.fast,
          curve: Curves.easeOutBack,
          child: Icon(Icons.check, size: 16, color: scheme.onPrimary),
        ),
      ),
    );
  }
}
