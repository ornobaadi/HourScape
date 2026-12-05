import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/engine/scene_catalog.dart';

void main() {
  Map<String, dynamic> entry({int? rev}) => {
    'id': 'rangpur',
    'path': 'rangpur',
    'bundled': false,
    'files': {'day': 'day.webp'},
    'rev': ?rev,
  };

  test('a re-rendered downloadable scene carries its revision', () {
    const roots = ['https://example.test/scenes-v3/assets/scenes'];
    expect(SceneAsset.fromJson(entry(), root: 'assets/scenes', remoteRoots: roots).rev, 1);
    final a = SceneAsset.fromJson(entry(rev: 2), root: 'assets/scenes', remoteRoots: roots);
    expect(a.rev, 2);
    expect(a.isRemote, isTrue);
    expect(a.basePath, 'https://example.test/scenes-v3/assets/scenes/rangpur');
  });
}
