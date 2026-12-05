import 'package:flutter/material.dart';
import 'package:flutter/semantics.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../core/time/city_time.dart';
import '../../core/time/time_format.dart';
import '../../data/models/city.dart';
import '../../data/models/settings.dart';
import '../../engine/scene_look.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../../theme/motion.dart';
import '../common/landmark_thumb.dart';
import '../shell/home_shell.dart';
import 'place_search_sheet.dart';

/// Saved places, each row tinted with that place's current sky
/// (design.md §6, "Places"). Used full screen on phones and as the side pane
/// on tablets.
///
/// Reorder with a long-press drag (the first place is the home-screen
/// widgets' default, the first four fill the large widget), swipe to remove
/// with Undo. TalkBack users get the same actions as custom actions on each
/// row.
class PlacesList extends ConsumerWidget {
  const PlacesList({super.key, required this.onSelect, this.selectedIndex, this.bottomPadding = 96});

  /// Called with the tapped place's index.
  final ValueChanged<int> onSelect;

  /// Highlights a row (two-pane layout).
  final int? selectedIndex;

  /// Room for the floating "Add place" button.
  final double bottomPadding;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final saved = ref.watch(savedCitiesProvider);
    return saved.when(
      loading: () => const Center(child: CircularProgressIndicator()),
      error: (_, _) => const _Message(
        icon: Icons.error_outline,
        title: 'Could not load your places',
        body: 'Close the app and open it again. Your places are stored on this phone.',
      ),
      data: (places) {
        if (places.isEmpty) return const _EmptyPlaces();
        final margin = AppSpace.margin(MediaQuery.sizeOf(context).width);
        return ReorderableListView.builder(
          padding: EdgeInsets.fromLTRB(margin, AppSpace.s, margin, bottomPadding),
          itemCount: places.length,
          onReorderItem: (from, to) => ref.read(savedCitiesProvider.notifier).reorder(from, to),
          proxyDecorator: (child, _, _) => Material(color: Colors.transparent, child: child),
          itemBuilder: (context, i) => Padding(
            key: ValueKey(places[i].id),
            padding: const EdgeInsets.only(bottom: AppSpace.s),
            child: EntranceMotion(
              delay: EntranceMotion.stagger(i),
              child: _DismissiblePlace(
                city: places[i],
                index: i,
                count: places.length,
                selected: selectedIndex == i,
                onTap: () => onSelect(i),
              ),
            ),
          ),
        );
      },
    );
  }
}

/// Opens the search sheet (also used by the empty state and the FAB).
Future<void> showAddPlaceSheet(BuildContext context) => showModalBottomSheet<void>(
  context: context,
  isScrollControlled: true,
  useSafeArea: true,
  sheetAnimationStyle: AppMotion.sheet,
  builder: (_) => const PlaceSearchSheet(),
);

class _DismissiblePlace extends ConsumerWidget {
  const _DismissiblePlace({
    required this.city,
    required this.index,
    required this.count,
    required this.selected,
    required this.onTap,
  });

  final City city;
  final int index;
  final int count;
  final bool selected;
  final VoidCallback onTap;

  void _remove(BuildContext context, WidgetRef ref) {
    final notifier = ref.read(savedCitiesProvider.notifier);
    HapticFeedback.mediumImpact();
    notifier.remove(city);
    final messenger = ScaffoldMessenger.of(context);
    final phone = MediaQuery.sizeOf(context).width < 600;
    messenger.hideCurrentSnackBar();
    messenger.showSnackBar(
      SnackBar(
        content: Text('${city.name} removed'),
        // Five seconds, then it goes on its own even with an action, and it
        // floats above the dock instead of covering it.
        duration: const Duration(seconds: 5),
        persist: false,
        behavior: SnackBarBehavior.floating,
        margin: EdgeInsets.fromLTRB(AppSpace.l, 0, AppSpace.l, phone ? HomeShell.dockClearance : AppSpace.l),
        action: SnackBarAction(
          label: 'Undo',
          onPressed: () {
            HapticFeedback.selectionClick();
            notifier.insertAt(index, city);
          },
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final notifier = ref.read(savedCitiesProvider.notifier);
    return Dismissible(
      key: ValueKey('dismiss-${city.id}'),
      direction: DismissDirection.endToStart,
      background: _RemoveBackground(),
      // A light tick the moment the swipe goes far enough to remove, and
      // again if it is pulled back.
      onUpdate: (d) {
        if (d.reached != d.previousReached) HapticFeedback.selectionClick();
      },
      onDismissed: (_) => _remove(context, ref),
      child: Semantics(
        customSemanticsActions: {
          const CustomSemanticsAction(label: 'Remove'): () => _remove(context, ref),
          if (index > 0) const CustomSemanticsAction(label: 'Move up'): () => notifier.reorder(index, index - 1),
          if (index < count - 1)
            const CustomSemanticsAction(label: 'Move down'): () => notifier.reorder(index, index + 1),
        },
        child: Pressable(
          child: PlaceRow(city: city, isHome: index == 0, selected: selected, onTap: onTap),
        ),
      ),
    );
  }
}

/// One place: its sky as the background, name and offset on the left, local
/// time and weather on the right.
class PlaceRow extends ConsumerWidget {
  const PlaceRow({super.key, required this.city, required this.onTap, this.isHome = false, this.selected = false});

  final City city;
  final VoidCallback onTap;
  final bool isHome;
  final bool selected;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final frame = ref.watch(sceneFrameProvider(city));
    final wx = ref.watch(weatherProvider(city)).value;
    final lab = ref.watch(sceneLabProvider);
    final unit = ref.watch(settingsProvider).tempUnit;
    final use24h = MediaQuery.alwaysUse24HourFormatOf(context);

    final look = frame.look;
    final text = textOn(look.skyAt(0.5));
    final fg = text.light ? AppColors.onDarkSky : AppColors.onLightSky;
    final fg2 = text.light ? AppColors.onDarkSky2 : AppColors.onLightSky2;

    final local = cityTime(city, frame.utc);
    final offset = offsetLabel(local.timeZoneOffset, DateTime.now().timeZoneOffset);
    final time = clockLabel(local.hour, local.minute, use24h: use24h);
    final condition = lab.weather ?? wx?.condition;
    final weather = [
      if (wx != null && lab.weather == null) formatTemp(wx.temperatureC, unit),
      ?condition?.label,
    ].join(' ');

    Color c(Rgb rgb) => Color(rgb.toArgb());
    final scrim = text.light ? Colors.black : Colors.white;

    return Material(
      color: Colors.transparent,
      child: Ink(
        decoration: BoxDecoration(
          borderRadius: BorderRadius.circular(AppRadius.card),
          gradient: LinearGradient(
            begin: Alignment.topLeft,
            end: Alignment.bottomRight,
            colors: [
              Color.alphaBlend(scrim.withValues(alpha: text.scrim), c(look.skyTop)),
              Color.alphaBlend(scrim.withValues(alpha: text.scrim), c(look.skyBottom)),
            ],
          ),
          border: selected ? Border.all(color: AppColors.accent, width: 2) : null,
        ),
        child: InkWell(
          onTap: onTap,
          borderRadius: BorderRadius.circular(AppRadius.card),
          child: ConstrainedBox(
            constraints: const BoxConstraints(minHeight: 84),
            child: Padding(
              padding: const EdgeInsets.fromLTRB(10, AppSpace.s, 20, AppSpace.s),
              child: Row(
                children: [
                  LandmarkThumb(city: city, night: look.night > 0.5, size: 68, color: fg2),
                  const SizedBox(width: AppSpace.s + 2),
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      mainAxisSize: MainAxisSize.min,
                      children: [
                        Wrap(
                          spacing: AppSpace.s,
                          runSpacing: AppSpace.xs,
                          crossAxisAlignment: WrapCrossAlignment.center,
                          children: [
                            Text(
                              city.name,
                              style: TextStyle(
                                fontFamily: AppFonts.display,
                                fontSize: 22,
                                fontWeight: FontWeight.w500,
                                color: fg,
                              ),
                            ),
                            if (isHome)
                              Container(
                                padding: const EdgeInsets.symmetric(horizontal: AppSpace.s, vertical: 3),
                                decoration: BoxDecoration(
                                  color: fg.withValues(alpha: 0.14),
                                  borderRadius: BorderRadius.circular(AppRadius.pill),
                                ),
                                child: Text(
                                  'Home · on widget',
                                  style: TextStyle(fontSize: 12, fontWeight: FontWeight.w600, color: fg),
                                ),
                              ),
                          ],
                        ),
                        const SizedBox(height: 3),
                        Text(
                          '${city.country} · $offset',
                          maxLines: 1,
                          overflow: TextOverflow.ellipsis,
                          style: TextStyle(fontSize: 13, color: fg2),
                        ),
                      ],
                    ),
                  ),
                  const SizedBox(width: AppSpace.m),
                  Column(
                    crossAxisAlignment: CrossAxisAlignment.end,
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      Text(
                        use24h ? time : '$time ${amPm(local.hour)}',
                        style: TextStyle(
                          fontFamily: AppFonts.display,
                          fontFeatures: AppFonts.tabular,
                          fontSize: use24h ? 34 : 28,
                          height: 1.05,
                          fontWeight: FontWeight.w500,
                          letterSpacing: -0.5,
                          color: fg,
                        ),
                      ),
                      if (weather.isNotEmpty) Text(weather, style: TextStyle(fontSize: 13, color: fg2)),
                    ],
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

class _EmptyPlaces extends StatelessWidget {
  const _EmptyPlaces();

  @override
  Widget build(BuildContext context) {
    return _Message(
      icon: Icons.public,
      title: 'No places yet',
      body: 'Add the places where your people are, and see their sky right now.',
      action: FilledButton.icon(
        onPressed: () => showAddPlaceSheet(context),
        icon: const Icon(Icons.add),
        label: const Text('Add place'),
      ),
    );
  }
}

class _Message extends StatelessWidget {
  const _Message({required this.icon, required this.title, required this.body, this.action});

  final IconData icon;
  final String title;
  final String body;
  final Widget? action;

  @override
  Widget build(BuildContext context) {
    final theme = Theme.of(context);
    return Center(
      child: SingleChildScrollView(
        padding: const EdgeInsets.all(AppSpace.l),
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 360),
          child: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              Icon(icon, size: 40, color: theme.colorScheme.onSurfaceVariant),
              const SizedBox(height: AppSpace.m),
              Text(title, style: theme.textTheme.titleLarge, textAlign: TextAlign.center),
              const SizedBox(height: AppSpace.s),
              Text(body, style: theme.textTheme.bodyMedium, textAlign: TextAlign.center),
              if (action != null) ...[const SizedBox(height: AppSpace.l), action!],
            ],
          ),
        ),
      ),
    );
  }
}

/// Behind a row being swiped away: a quiet red wash so it reads as removal,
/// not an alarm.
class _RemoveBackground extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    final scheme = Theme.of(context).colorScheme;
    final red = scheme.error;
    return Container(
      alignment: Alignment.centerRight,
      padding: const EdgeInsets.only(right: AppSpace.l),
      decoration: BoxDecoration(
        color: Color.alphaBlend(red.withValues(alpha: 0.16), scheme.surfaceContainerHigh),
        borderRadius: BorderRadius.circular(AppRadius.card),
        border: Border.all(color: red.withValues(alpha: 0.22)),
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Icon(Icons.delete_outline, color: red),
          const SizedBox(width: AppSpace.s),
          Text('Remove', style: Theme.of(context).textTheme.labelLarge?.copyWith(color: red)),
        ],
      ),
    );
  }
}
