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

/// "Add a place" sheet (design.md §6).
///
/// Tap a place to add it and close. Hold a place (or tap "Select") to pick
/// several, then add them all at once.
class PlaceSearchSheet extends ConsumerStatefulWidget {
  const PlaceSearchSheet({super.key});

  @override
  ConsumerState<PlaceSearchSheet> createState() => _PlaceSearchSheetState();
}

class _PlaceSearchSheetState extends ConsumerState<PlaceSearchSheet> {
  /// Picked places in the order they were picked; null when not selecting.
  Map<String, City>? _picked;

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
                child: AnimatedSwitcher(
                  duration: AppMotion.fast,
                  child: Text(
                    selecting ? 'Tap places to pick or unpick them.' : 'Tip: hold a place to pick several.',
                    key: ValueKey(selecting),
                    style: theme.textTheme.bodySmall,
                  ),
                ),
              ),
              Expanded(
                child: PlaceSearch(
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

  /// Matches for [q], places with their own landmark scene first (the order
  /// within each group is the search's own).
  Future<List<City>> _search(String q) async {
    final found = await ref.read(cityRepositoryProvider).search(q);
    try {
      final catalog = await SceneCatalogLoader.load();
      bool landmark(City c) => catalog.resolve(c)?.cityIds.contains(c.id) ?? false;
      return [...found.where(landmark), ...found.where((c) => !landmark(c))];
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
                        ? 'All the popular places are already yours. Search for any other.'
                        : 'No new places match "$_query". Try the city name in English, or the country.',
                    style: theme.textTheme.bodyMedium,
                  ),
                );
              }
              return ListView.builder(
                padding: const EdgeInsets.only(bottom: AppSpace.l),
                keyboardDismissBehavior: ScrollViewKeyboardDismissBehavior.onDrag,
                itemCount: list.length + 1,
                itemBuilder: (context, i) {
                  if (i == 0) {
                    return Padding(
                      padding: const EdgeInsets.fromLTRB(20, AppSpace.m, 20, AppSpace.s),
                      child: Text(
                        _query.isEmpty ? 'Popular places' : '${list.length} places',
                        style: theme.textTheme.bodySmall?.copyWith(fontWeight: FontWeight.w600),
                      ),
                    );
                  }
                  final c = list[i - 1];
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
