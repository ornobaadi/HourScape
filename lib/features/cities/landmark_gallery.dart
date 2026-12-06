import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/geo/regions.dart';
import '../../data/models/city.dart';
import '../../engine/scene_assets.dart';
import '../../engine/scene_frame.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../../theme/motion.dart';
import '../common/landmark_thumb.dart';

/// One landmark scene and the place it is drawn for.
typedef LandmarkPlace = ({String id, String title, City city, WorldRegion? region});

/// Every landmark scene with its first place, grouped by region, then
/// country, then title.
final landmarkPlacesProvider = FutureProvider<List<LandmarkPlace>>((ref) async {
  final catalog = await SceneCatalogLoader.load();
  final all = {for (final c in await ref.read(cityRepositoryProvider).all()) c.id: c};
  final list = <LandmarkPlace>[
    for (final l in catalog.landmarks)
      if (l.cityIds.isNotEmpty && all[l.cityIds.first] != null)
        (id: l.id, title: l.title, city: all[l.cityIds.first]!, region: regionOf(all[l.cityIds.first]!.countryCode)),
  ];
  list.sort((a, b) {
    final r = (a.region?.index ?? 99).compareTo(b.region?.index ?? 99);
    if (r != 0) return r;
    final c = a.city.country.compareTo(b.city.country);
    return c != 0 ? c : a.title.compareTo(b.title);
  });
  return list;
});

/// "Landmarks" in the Add a place sheet: every monument as a picture, lit
/// for its local time, filtered by region. Tap to pick (several at once),
/// "Pick all" picks every one shown that isn't saved yet.
class LandmarkGallery extends ConsumerStatefulWidget {
  const LandmarkGallery({super.key, required this.picked, required this.onToggle, required this.onPickAll});

  /// Ids of the places picked so far.
  final Set<String> picked;
  final void Function(City city) onToggle;
  /// Picks (or, with false, unpicks) every one of [cities].
  final void Function(List<City> cities, bool pick) onPickAll;

  @override
  ConsumerState<LandmarkGallery> createState() => _LandmarkGalleryState();
}

class _LandmarkGalleryState extends ConsumerState<LandmarkGallery> {
  WorldRegion? _region;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final places = ref.watch(landmarkPlacesProvider);
    final saved = {for (final c in ref.watch(savedCitiesProvider).value ?? const <City>[]) c.id};
    final now = (ref.watch(minuteProvider).value ?? DateTime.now()).toUtc();
    final all = places.value;
    if (all == null) {
      return places.hasError
          ? Padding(
              padding: const EdgeInsets.all(AppSpace.l),
              child: Text('The landmarks could not be listed.', style: theme.textTheme.bodyMedium),
            )
          : const Center(child: CircularProgressIndicator());
    }
    final shown = _region == null ? all : all.where((p) => p.region == _region).toList();
    final fresh = [for (final p in shown) if (!saved.contains(p.city.id)) p.city];
    final allPicked = fresh.isNotEmpty && fresh.every((c) => widget.picked.contains(c.id));
    final width = MediaQuery.sizeOf(context).width;
    final columns = width >= 900 ? 6 : width >= 600 ? 4 : 3;
    return Column(
      crossAxisAlignment: CrossAxisAlignment.stretch,
      children: [
        SizedBox(
          height: 44,
          child: ListView(
            scrollDirection: Axis.horizontal,
            padding: const EdgeInsets.symmetric(horizontal: AppSpace.m),
            children: [
              for (final r in <WorldRegion?>[null, ...WorldRegion.values])
                Padding(
                  padding: const EdgeInsets.only(right: AppSpace.s),
                  child: ChoiceChip(
                    label: Text(
                      '${r?.label ?? 'All'} · ${r == null ? all.length : all.where((p) => p.region == r).length}',
                    ),
                    selected: _region == r,
                    onSelected: (_) => setState(() => _region = r),
                  ),
                ),
            ],
          ),
        ),
        Padding(
          padding: const EdgeInsets.fromLTRB(20, AppSpace.s, AppSpace.s, 0),
          child: Row(
            children: [
              Expanded(
                child: Text(
                  fresh.isEmpty
                      ? 'All ${shown.length} are in your places.'
                      : '${shown.length} landmarks · ${shown.length - fresh.length} added',
                  style: theme.textTheme.bodySmall?.copyWith(fontWeight: FontWeight.w600),
                ),
              ),
              if (fresh.isNotEmpty)
                TextButton(
                  onPressed: () => widget.onPickAll(fresh, !allPicked),
                  child: Text(allPicked ? 'Unpick all' : 'Pick all ${fresh.length}'),
                ),
            ],
          ),
        ),
        Expanded(
          child: GridView.builder(
            padding: const EdgeInsets.fromLTRB(AppSpace.m, AppSpace.xs, AppSpace.m, AppSpace.l),
            gridDelegate: SliverGridDelegateWithFixedCrossAxisCount(
              crossAxisCount: columns,
              mainAxisSpacing: AppSpace.s,
              crossAxisSpacing: AppSpace.s,
              childAspectRatio: 0.72,
            ),
            itemCount: shown.length,
            itemBuilder: (context, i) {
              final p = shown[i];
              final night = computeFrame(utc: now, lat: p.city.lat, lon: p.city.lon).look.night > 0.5;
              return _LandmarkCard(
                place: p,
                night: night,
                added: saved.contains(p.city.id),
                picked: widget.picked.contains(p.city.id),
                onTap: () => widget.onToggle(p.city),
              );
            },
          ),
        ),
      ],
    );
  }
}

class _LandmarkCard extends StatelessWidget {
  const _LandmarkCard({
    required this.place,
    required this.night,
    required this.added,
    required this.picked,
    required this.onTap,
  });

  final LandmarkPlace place;
  final bool night;
  final bool added;
  final bool picked;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    final scheme = theme.colorScheme;
    return Semantics(
      button: !added,
      selected: picked,
      label: '${place.title}, ${place.city.name}, ${place.city.country}${added ? ', added' : ''}',
      child: Material(
        color: picked ? scheme.primary.withValues(alpha: 0.14) : scheme.surfaceContainerHigh,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(AppRadius.card),
          side: BorderSide(color: picked ? scheme.primary : Colors.transparent, width: 1.6),
        ),
        clipBehavior: Clip.antiAlias,
        child: InkWell(
          onTap: added ? null : onTap,
          child: Opacity(
            opacity: added ? 0.5 : 1,
            child: Padding(
              padding: const EdgeInsets.fromLTRB(AppSpace.s, AppSpace.s, AppSpace.s, AppSpace.s),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Expanded(
                    child: Stack(
                      children: [
                        Positioned.fill(
                          child: LayoutBuilder(
                            builder: (context, box) =>
                                LandmarkThumb(city: place.city, night: night, size: box.biggest.shortestSide),
                          ),
                        ),
                        Positioned(
                          top: 0,
                          right: 0,
                          child: added
                              ? Icon(Icons.check_circle, size: 20, color: scheme.onSurfaceVariant)
                              : AnimatedScale(
                                  scale: picked ? 1 : 0,
                                  duration: AppMotion.fast,
                                  curve: Curves.easeOutBack,
                                  child: Icon(Icons.check_circle, size: 22, color: scheme.primary),
                                ),
                        ),
                      ],
                    ),
                  ),
                  const SizedBox(height: AppSpace.xs),
                  Text(
                    place.title,
                    maxLines: 2,
                    overflow: TextOverflow.ellipsis,
                    style: theme.textTheme.labelLarge?.copyWith(height: 1.15),
                  ),
                  Text(
                    place.city.name == place.city.country ? place.city.name : '${place.city.name}, ${place.city.country}',
                    maxLines: 1,
                    overflow: TextOverflow.ellipsis,
                    style: theme.textTheme.bodySmall,
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
    );
  }
}
