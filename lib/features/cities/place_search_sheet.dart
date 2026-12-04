import 'dart:async';

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/time/city_time.dart';
import '../../core/time/time_format.dart';
import '../../data/models/city.dart';
import '../../engine/scene_frame.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../common/landmark_thumb.dart';

/// "Add a place" sheet (design.md §6).
class PlaceSearchSheet extends ConsumerWidget {
  const PlaceSearchSheet({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    return Padding(
      padding: EdgeInsets.only(bottom: MediaQuery.viewInsetsOf(context).bottom),
      child: SizedBox(
        height: MediaQuery.sizeOf(context).height * 0.88,
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Padding(
              padding: const EdgeInsets.fromLTRB(20, 0, 20, AppSpace.s),
              child: Text('Add a place', style: Theme.of(context).textTheme.headlineSmall),
            ),
            Expanded(
              child: PlaceSearch(
                onPick: (c, alreadySaved) {
                  if (!alreadySaved) ref.read(savedCitiesProvider.notifier).add(c);
                  Navigator.of(context).pop();
                },
              ),
            ),
          ],
        ),
      ),
    );
  }
}

/// Search field plus results: popular places before typing, matches as you
/// type (debounced). Places already saved are marked "Added".
class PlaceSearch extends ConsumerStatefulWidget {
  const PlaceSearch({super.key, required this.onPick, this.autofocus = true, this.markSaved = true});

  /// Called with the tapped place and whether it is already saved.
  final void Function(City city, bool alreadySaved) onPick;
  final bool autofocus;
  final bool markSaved;

  @override
  ConsumerState<PlaceSearch> createState() => _PlaceSearchState();
}

class _PlaceSearchState extends ConsumerState<PlaceSearch> {
  final _controller = TextEditingController();
  Timer? _debounce;
  String _query = '';
  late Future<List<City>> _results = ref.read(cityRepositoryProvider).search('');

  void _onChanged(String q) {
    _debounce?.cancel();
    _debounce = Timer(const Duration(milliseconds: 150), () {
      if (!mounted) return;
      setState(() {
        _query = q.trim();
        _results = ref.read(cityRepositoryProvider).search(_query);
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
              final list = snap.data ?? const <City>[];
              if (list.isEmpty) {
                return Padding(
                  padding: const EdgeInsets.all(AppSpace.l),
                  child: Text(
                    'No places match "$_query". Try the city name in English, or the country.',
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
                  return ListTile(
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
                        : Text(
                            use24h ? time : '$time ${amPm(t.hour)}',
                            style: TextStyle(
                              fontFamily: AppFonts.display,
                              fontFeatures: AppFonts.tabular,
                              fontSize: 18,
                              fontWeight: FontWeight.w500,
                              color: theme.colorScheme.onSurface,
                            ),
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
