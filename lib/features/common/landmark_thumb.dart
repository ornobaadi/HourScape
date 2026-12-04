import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../../data/models/city.dart';
import '../../providers.dart';

/// A small icon of the landmark [city] is drawn with (day or night cut),
/// cut from the rendered layers by tools/blender/make_thumbs.py. Places
/// without artwork get a quiet globe. Decorative: rows already name the place.
class LandmarkThumb extends ConsumerWidget {
  const LandmarkThumb({super.key, required this.city, required this.night, this.size = 56, this.color});

  final City city;

  /// Night cut (lit windows) instead of the day cut.
  final bool night;
  final double size;

  /// Globe colour for places without artwork.
  final Color? color;

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final asset = ref.watch(sceneAssetProvider(city)).value;
    final dpr = MediaQuery.devicePixelRatioOf(context);
    final fallback = Icon(
      Icons.public,
      size: size * 0.5,
      color: color ?? Theme.of(context).colorScheme.onSurfaceVariant,
    );
    // Thumbnails are always bundled, also for landmarks that download.
    final Widget child = asset == null
        ? fallback
        : Image.asset(
            '${asset.localPath}/thumb_${night ? 'night' : 'day'}.webp',
            key: ValueKey('${asset.id}-$night'),
            width: size,
            height: size,
            cacheWidth: (size * dpr).round(),
            filterQuality: FilterQuality.medium,
            gaplessPlayback: true,
            errorBuilder: (_, _, _) => fallback,
            frameBuilder: (context, child, frame, sync) => sync
                ? child
                : AnimatedOpacity(
                    opacity: frame == null ? 0 : 1,
                    duration: const Duration(milliseconds: 280),
                    curve: Curves.easeOut,
                    child: child,
                  ),
          );
    return ExcludeSemantics(
      child: SizedBox.square(
        dimension: size,
        child: Center(
          child: AnimatedSwitcher(
            duration: const Duration(milliseconds: 400),
            switchInCurve: Curves.easeOut,
            child: child,
          ),
        ),
      ),
    );
  }
}
