import 'dart:io';
import 'dart:ui' as ui;

import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';
import 'package:path_provider/path_provider.dart';
import 'package:share_plus/share_plus.dart';

import '../../core/time/city_time.dart';
import '../../core/time/share_text.dart';
import '../../data/models/city.dart';
import '../../data/models/settings.dart';
import '../../engine/scene_frame.dart';
import '../../engine/scene_renderer.dart';
import '../../providers.dart';
import '../../theme/app_theme.dart';
import '../../theme/sky_dot.dart';

/// Shares [city]'s sky as it is now (or at the travelled time): a 1080×1350
/// card from the same renderer as the app, with the place, the moment and a
/// small HourScape mark, through the system share sheet.
Future<void> shareSky(BuildContext context, WidgetRef ref, City city) async {
  final messenger = ScaffoldMessenger.maybeOf(context);
  final use24h = MediaQuery.alwaysUse24HourFormatOf(context);
  final frame = ref.read(sceneFrameProvider(city));
  final images = ref.read(sceneImagesProvider(city)).value;
  final moment = ref.read(weatherMomentProvider(city));
  final unit = ref.read(settingsProvider).tempUnit;
  final local = cityTime(city, frame.utc);
  final text = shareCardText(
    name: city.name,
    country: city.country,
    admin: city.admin,
    hour: local.hour,
    minute: local.minute,
    use24h: use24h,
    condition: moment?.condition.label,
    temperature: moment == null ? null : formatTemp(moment.temperatureC, unit),
  );
  try {
    final png = await renderShareCard(frame, text, images: images, seedKey: city.id);
    final dir = await getTemporaryDirectory();
    final file = File('${dir.path}/hourscape-${city.id}.png');
    await file.writeAsBytes(png, flush: true);
    await SharePlus.instance.share(
      ShareParams(files: [XFile(file.path, mimeType: 'image/png')], text: text.caption),
    );
  } catch (_) {
    messenger?.showSnackBar(const SnackBar(content: Text('Couldn\'t share this sky')));
  }
}

/// The card's PNG. Portrait scene with the landmark kept clear of a dark
/// foot that carries the words.
Future<List<int>> renderShareCard(
  SceneFrame frame,
  ShareCardText text, {
  SceneImages? images,
  String seedKey = '',
  int width = 1080,
  int height = 1350,
}) async {
  final w = width.toDouble(), h = height.toDouble();
  final rec = ui.PictureRecorder();
  final canvas = Canvas(rec);
  final size = Size(w, h);
  SceneRenderer.paint(canvas, size, frame, images: images, seedKey: seedKey, reserveBottom: h * 0.3);

  canvas.drawRect(
    Offset(0, h * 0.5) & Size(w, h * 0.5),
    Paint()
      ..shader = ui.Gradient.linear(Offset(0, h * 0.5), Offset(0, h), const [
        Color(0x000E1220),
        Color(0xEB0E1220),
      ]),
  );

  const margin = 72.0;
  double put(String s, TextStyle style, double top, {bool right = false}) {
    final p = TextPainter(
      text: TextSpan(text: s, style: style),
      textDirection: TextDirection.ltr,
      maxLines: 1,
      ellipsis: '…',
    )..layout(maxWidth: w - margin * 2);
    p.paint(canvas, Offset(right ? w - margin - p.width : margin, top));
    return p.height;
  }

  const white = Color(0xFFFFFFFF);
  var y = h - 360;
  y += put(
    text.place,
    const TextStyle(fontFamily: AppFonts.display, fontSize: 92, fontWeight: FontWeight.w600, color: white, height: 1.05),
    y,
  );
  if (text.region.isNotEmpty) {
    y += put(text.region, const TextStyle(fontFamily: AppFonts.text, fontSize: 34, color: Color(0xB3FFFFFF)), y + 4);
  }
  put(
    text.line,
    const TextStyle(
      fontFamily: AppFonts.display,
      fontSize: 48,
      fontWeight: FontWeight.w400,
      color: AppColors.onDarkSky2,
      fontFeatures: AppFonts.tabular,
    ),
    y + 28,
  );

  // The mark: the sky dot of this sky, then the name.
  const markStyle = TextStyle(fontFamily: AppFonts.display, fontSize: 30, fontWeight: FontWeight.w600, color: white);
  final mark = TextPainter(
    text: const TextSpan(text: 'HourScape', style: markStyle),
    textDirection: TextDirection.ltr,
  )..layout();
  final markTop = h - 64 - mark.height;
  mark.paint(canvas, Offset(w - margin - mark.width, markTop));
  SkyDot.paint(
    canvas,
    Offset(w - margin - mark.width - 22, markTop + mark.height / 2),
    9,
    day: frame.look.night < 0.5,
    moon: frame.moon,
  );

  final img = await rec.endRecording().toImage(width, height);
  final data = await img.toByteData(format: ui.ImageByteFormat.png);
  img.dispose();
  return data!.buffer.asUint8List();
}
