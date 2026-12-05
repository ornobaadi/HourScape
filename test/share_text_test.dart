import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/core/time/share_text.dart';

void main() {
  test('12-hour line with weather', () {
    final t = shareCardText(
      name: 'Dhaka',
      country: 'Bangladesh',
      hour: 4,
      minute: 18,
      use24h: false,
      condition: 'Light rain',
      temperature: '19°',
    );
    expect(t.place, 'Dhaka');
    expect(t.region, 'Bangladesh');
    expect(t.line, '4:18 AM · Light rain · 19°');
    expect(t.caption, 'The sky over Dhaka right now, 4:18 AM.');
  });

  test('24-hour line without weather, with a region', () {
    final t = shareCardText(
      name: 'Toronto',
      country: 'Canada',
      admin: 'Ontario',
      hour: 21,
      minute: 5,
      use24h: true,
    );
    expect(t.region, 'Ontario, Canada');
    expect(t.line, '21:05');
  });
}
