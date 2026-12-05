import 'package:flutter/scheduler.dart';
import 'package:flutter/widgets.dart';

import 'scene_frame.dart';
import 'scene_renderer.dart';

/// Live, animated scene. Animates only while weather moves (rain, snow,
/// clouds, thunder) or holiday fireworks are up, so a clear day or a clear
/// night costs no frames. With the
/// system "Remove animations" setting on, the scene is drawn once and stays
/// still (design.md §8). The scene is decoration for TalkBack; the page reads
/// out its own sentence instead.
class SceneView extends StatefulWidget {
  const SceneView({
    super.key,
    required this.frame,
    this.images,
    this.seedKey = '',
    this.reserveBottom = 0,
    this.reserveTop = 0,
    this.loading = false,
    this.wrapLandmark,
    this.ambient = false,
    this.wrapSky,
  });

  final SceneFrame frame;
  final SceneImages? images;
  final String seedKey;

  /// Space kept free at the bottom for UI (see [SceneRenderer.paint]).
  final double reserveBottom;

  /// Where the clock text ends; the landmark stays below it.
  final double reserveTop;

  /// True while the landmark layers decode: the landmark stays hidden and
  /// fades in, instead of the procedural skyline flashing first.
  final bool loading;

  /// Wraps the landmark layer (the page parallax moves it).
  final Widget Function(Widget landmark)? wrapLandmark;

  /// Wraps the sky layers (behind and in front of the landmark): the pager
  /// holds them still and cross-fades them while the landmark slides.
  final Widget Function(Widget sky)? wrapSky;

  /// Ambient life (twinkle, shooting stars, birds, planes) may move: the
  /// visible page only, and not in battery saver. Reduce motion stops it
  /// regardless.
  final bool ambient;

  @override
  State<SceneView> createState() => _SceneViewState();
}

class _SceneViewState extends State<SceneView>
    with SingleTickerProviderStateMixin {
  final _time = ValueNotifier<double>(0);
  late final Ticker _ticker;
  bool _reduceMotion = false;

  bool _lastTick = false;
  double _lastPaint = 0;

  bool get _weatherMoves {
    final fx = widget.frame.fx;
    return fx.rain > 0 || fx.snow > 0 || fx.cloud > 0.05 || fx.thunder || widget.frame.fireworks;
  }

  bool get _ambientOn => !_reduceMotion && widget.ambient && SceneRenderer.hasAmbient(widget.frame);

  bool get _animates => !_reduceMotion && (_weatherMoves || _ambientOn);

  @override
  void initState() {
    super.initState();
    // Full display rate while weather moves: rain and drifting clouds at
    // 30 fps read as stutter. Still scenes cost no frames at all.
    // Ambient life alone runs at about 30 fps: twinkles and birds don't need
    // more, and the frames left out cost nothing.
    _ticker = createTicker((elapsed) {
      final t = elapsed.inMicroseconds / 1e6;
      if (!_lastTick && t - _lastPaint < 1 / 31) return;
      _lastPaint = t;
      _time.value = t;
    });
  }

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    _reduceMotion = MediaQuery.disableAnimationsOf(context);
    _syncTicker();
  }

  @override
  void didUpdateWidget(SceneView old) {
    super.didUpdateWidget(old);
    _syncTicker();
  }

  void _syncTicker() {
    _lastTick = _weatherMoves;
    if (_animates && !_ticker.isActive) {
      _ticker.start();
    } else if (!_animates && _ticker.isActive) {
      _ticker.stop();
      _time.value = 0;
      _lastPaint = 0; // a restarted ticker counts from zero again
    }
  }

  @override
  void dispose() {
    _ticker.dispose();
    _time.dispose();
    super.dispose();
  }

  Widget _sky(Widget layer) => widget.wrapSky?.call(layer) ?? layer;

  Widget _landmark(Widget layer) {
    final faded = AnimatedOpacity(
      opacity: widget.loading ? 0 : 1,
      duration: _reduceMotion ? Duration.zero : const Duration(milliseconds: 380),
      curve: Curves.easeOut,
      child: layer,
    );
    return widget.wrapLandmark?.call(faded) ?? faded;
  }

  @override
  Widget build(BuildContext context) {
    final f = widget.frame;
    // Four layers: the static ones repaint only when the frame changes (once a
    // minute); the animated ones repaint on the ticker. Each sits behind its
    // own RepaintBoundary so a raindrop never re-rasterises the landmark.
    Widget layer(CustomPainter p) => RepaintBoundary(
      child: CustomPaint(size: Size.infinite, painter: p),
    );
    // ClipRect: clouds and particles start off-canvas and must not spill
    // over neighbouring UI (the places pane on tablets).
    return ExcludeSemantics(
      child: ClipRect(
        child: Stack(
          fit: StackFit.expand,
          children: [
            _sky(
              Stack(
                fit: StackFit.expand,
                children: [
                  layer(_BackPainter(f, stars: !(_ambientOn && f.hasTwinkle))),
                  if (_ambientOn) layer(_AmbientPainter(f, _time, ambientSeed(widget.seedKey))),
                  if (SceneRenderer.hasClouds(f)) layer(_CloudPainter(f, _time)),
                ],
              ),
            ),
            _landmark(
              layer(
                _FrontPainter(
                  f,
                  widget.images,
                  widget.seedKey,
                  widget.reserveBottom,
                  widget.reserveTop,
                ),
              ),
            ),
            if (SceneRenderer.hasWeather(f)) _sky(layer(_WeatherPainter(f, _time))),
          ],
        ),
      ),
    );
  }
}

class _BackPainter extends CustomPainter {
  _BackPainter(this.frame, {required this.stars});
  final SceneFrame frame;
  final bool stars;

  @override
  void paint(Canvas canvas, Size size) => SceneRenderer.paintBack(canvas, size, frame, stars: stars);

  @override
  bool shouldRepaint(_BackPainter old) => old.frame != frame || old.stars != stars;
}

class _AmbientPainter extends CustomPainter {
  _AmbientPainter(this.frame, this.time, this.seed) : super(repaint: time);
  final SceneFrame frame;
  final ValueNotifier<double> time;
  final int seed;

  @override
  void paint(Canvas canvas, Size size) => SceneRenderer.paintAmbient(canvas, size, frame, time.value, seed: seed);

  @override
  bool shouldRepaint(_AmbientPainter old) => old.frame != frame || old.seed != seed;
}

class _FrontPainter extends CustomPainter {
  _FrontPainter(this.frame, this.images, this.seedKey, this.reserveBottom, this.reserveTop);
  final SceneFrame frame;
  final SceneImages? images;
  final String seedKey;
  final double reserveBottom;
  final double reserveTop;

  @override
  void paint(Canvas canvas, Size size) => SceneRenderer.paintFront(
    canvas,
    size,
    frame,
    images: images,
    seedKey: seedKey,
    reserveBottom: reserveBottom,
    reserveTop: reserveTop,
  );

  @override
  bool shouldRepaint(_FrontPainter old) =>
      old.frame != frame ||
      old.images != images ||
      old.seedKey != seedKey ||
      old.reserveBottom != reserveBottom ||
      old.reserveTop != reserveTop;
}

class _CloudPainter extends CustomPainter {
  _CloudPainter(this.frame, this.time) : super(repaint: time);
  final SceneFrame frame;
  final ValueNotifier<double> time;

  @override
  void paint(Canvas canvas, Size size) =>
      SceneRenderer.paintClouds(canvas, size, frame, time.value);

  @override
  bool shouldRepaint(_CloudPainter old) => old.frame != frame;
}

class _WeatherPainter extends CustomPainter {
  _WeatherPainter(this.frame, this.time) : super(repaint: time);
  final SceneFrame frame;
  final ValueNotifier<double> time;

  @override
  void paint(Canvas canvas, Size size) =>
      SceneRenderer.paintWeather(canvas, size, frame, time.value);

  @override
  bool shouldRepaint(_WeatherPainter old) => old.frame != frame;
}
