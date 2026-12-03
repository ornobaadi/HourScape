/// Search over the place catalogue. Pure Dart, so it is unit-tested and can
/// run in an isolate.
library;

import '../models/city.dart';

const _fold = {
  'à': 'a', 'á': 'a', 'â': 'a', 'ã': 'a', 'ä': 'a', 'å': 'a', 'ā': 'a', 'ă': 'a', 'ą': 'a',
  'ç': 'c', 'ć': 'c', 'č': 'c',
  'ď': 'd', 'đ': 'd',
  'è': 'e', 'é': 'e', 'ê': 'e', 'ë': 'e', 'ē': 'e', 'ę': 'e', 'ě': 'e',
  'ğ': 'g',
  'ì': 'i', 'í': 'i', 'î': 'i', 'ï': 'i', 'ī': 'i', 'ı': 'i',
  'ł': 'l',
  'ñ': 'n', 'ń': 'n', 'ň': 'n',
  'ò': 'o', 'ó': 'o', 'ô': 'o', 'õ': 'o', 'ö': 'o', 'ø': 'o', 'ō': 'o', 'ő': 'o',
  'ř': 'r',
  'ś': 's', 'ş': 's', 'š': 's', 'ș': 's',
  'ť': 't', 'ţ': 't', 'ț': 't',
  'ù': 'u', 'ú': 'u', 'û': 'u', 'ü': 'u', 'ū': 'u', 'ů': 'u', 'ű': 'u',
  'ý': 'y', 'ÿ': 'y',
  'ź': 'z', 'ż': 'z', 'ž': 'z',
  'ß': 'ss', 'æ': 'ae', 'œ': 'oe', 'þ': 'th',
  '\'': '', '’': '', '‘': '', '-': ' ', '.': '',
};

/// Lower-cases, strips accents and punctuation, collapses spaces:
/// "São Paulo" → "sao paulo", "Cox's Bazar" → "coxs bazar".
String foldForSearch(String s) {
  final b = StringBuffer();
  for (final ch in s.toLowerCase().split('')) {
    b.write(_fold[ch] ?? ch);
  }
  return b.toString().replaceAll(RegExp(r'\s+'), ' ').trim();
}

class _Entry {
  final City city;
  final String name;
  final String region; // country + admin
  const _Entry(this.city, this.name, this.region);
}

/// Precomputed search keys for the whole catalogue (built once).
class PlaceIndex {
  PlaceIndex(List<City> byPopulation)
      : _entries = [
          for (final c in byPopulation)
            _Entry(c, foldForSearch(c.name), foldForSearch('${c.country} ${c.admin ?? ''}')),
        ];

  final List<_Entry> _entries;

  int get length => _entries.length;

  /// Best matches first: exact name, name prefix, a word of the name starting
  /// with the query, name contains it, then country/region matches. Ties keep
  /// catalogue order (largest population first). Empty query → most populous.
  List<City> search(String query, {int limit = 30}) {
    final q = foldForSearch(query);
    if (q.isEmpty) return [for (final e in _entries.take(limit)) e.city];

    final buckets = List.generate(6, (_) => <City>[]);
    for (final e in _entries) {
      final int rank;
      if (e.name == q) {
        rank = 0;
      } else if (e.name.startsWith(q)) {
        rank = 1;
      } else if (e.name.contains(' $q')) {
        rank = 2;
      } else if (e.name.contains(q)) {
        rank = 3;
      } else if (e.region.startsWith(q) || e.region.contains(' $q')) {
        rank = 4;
      } else if (e.region.contains(q)) {
        rank = 5;
      } else {
        continue;
      }
      buckets[rank].add(e.city);
      // The top bucket can't be beaten; stop early once it alone fills the page.
      if (buckets[0].length >= limit) break;
    }
    return buckets.expand((b) => b).take(limit).toList();
  }
}
