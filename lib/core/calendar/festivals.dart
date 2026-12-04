/// Holiday decorations per place (P3-03): which festival, if any, a place is
/// celebrating on its own local date. Pure Dart; the renderer draws the
/// decorations and the clock screen shows the greeting.
///
/// Lunar and lunisolar dates (Eid, Diwali, Lunar New Year) are tabled to
/// 2032. Eid depends on the moon sighting and can differ by a day between
/// countries, so every festival covers a few days around its main date.
library;

enum Festival {
  pohelaBoishakh('Pohela Boishakh', 'Shubho Noboborsho', fireworks: false),
  eidAlFitr('Eid al-Fitr', 'Eid Mubarak', fireworks: true),
  eidAlAdha('Eid al-Adha', 'Eid Mubarak', fireworks: false),
  diwali('Diwali', 'Happy Diwali', fireworks: true),
  lunarNewYear('Lunar New Year', 'Happy Lunar New Year', fireworks: true),
  christmas('Christmas', 'Merry Christmas', fireworks: false),
  newYear('New Year', 'Happy New Year', fireworks: true);

  const Festival(this.title, this.greeting, {required this.fireworks});

  final String title;
  final String greeting;

  /// Fireworks in the night sky.
  final bool fireworks;
}

/// Countries where Eid is the main public celebration.
const muslimMajority = {
  'AE', 'AF', 'AZ', 'BD', 'BH', 'BN', 'DJ', 'DZ', 'EG', 'GM', 'GN', 'ID', 'IQ', 'IR', 'JO', 'KG', 'KM', 'KW', //
  'LY', 'MA', 'ML', 'MR', 'MV', 'MY', 'NE', 'OM', 'PK', 'PS', 'QA', 'SA', 'SD', 'SN', 'SO', 'SY', 'TJ', 'TM', //
  'TN', 'TR', 'UZ', 'XK', 'YE',
};

const diwaliCountries = {'IN', 'NP', 'MY', 'SG', 'LK', 'MU', 'FJ', 'TT', 'GY', 'SR'};
const lunarNewYearCountries = {'CN', 'HK', 'MO', 'TW', 'SG', 'MY', 'VN', 'KR'};

/// Main dates (month, day) by year.
const _eidAlFitr = {
  2026: (3, 20), 2027: (3, 10), 2028: (2, 27), 2029: (2, 15), 2030: (2, 5), 2031: (1, 25), 2032: (1, 14), //
};
const _eidAlAdha = {
  2026: (5, 27), 2027: (5, 17), 2028: (5, 5), 2029: (4, 24), 2030: (4, 13), 2031: (4, 2), 2032: (3, 22), //
};
const _diwali = {
  2026: (11, 8), 2027: (10, 29), 2028: (10, 17), 2029: (11, 5), 2030: (10, 26), 2031: (11, 14), 2032: (11, 2), //
};
const _lunarNewYear = {
  2026: (2, 17), 2027: (2, 6), 2028: (1, 26), 2029: (2, 13), 2030: (2, 3), 2031: (1, 23), 2032: (2, 11), //
};

/// True when [day] is within [before] days before and [after] days after the
/// tabled date for its year.
bool _near(DateTime day, Map<int, (int, int)> table, {int before = 1, int after = 2}) {
  for (final y in [day.year - 1, day.year, day.year + 1]) {
    final md = table[y];
    if (md == null) continue;
    final d = DateTime.utc(y, md.$1, md.$2);
    final diff = day.difference(d).inDays;
    if (diff >= -before && diff <= after) return true;
  }
  return false;
}

/// The festival [countryCode] celebrates at [local] (the place's wall-clock
/// time; only the date and hour are used). [admin] is the state or province
/// (Pohela Boishakh in West Bengal).
Festival? festivalAt(DateTime local, String countryCode, {String? admin}) {
  final cc = countryCode.toUpperCase();
  final day = DateTime.utc(local.year, local.month, local.day);
  final m = local.month, d = local.day;

  // New Year's Eve evening and New Year's Day, everywhere.
  if ((m == 12 && d == 31 && local.hour >= 18) || (m == 1 && d == 1)) return Festival.newYear;

  if (cc == 'BD' && m == 4 && d == 14) return Festival.pohelaBoishakh;
  if (cc == 'IN' && admin == 'West Bengal' && m == 4 && (d == 14 || d == 15)) return Festival.pohelaBoishakh;

  final muslim = muslimMajority.contains(cc);
  if (muslim && _near(day, _eidAlFitr)) return Festival.eidAlFitr;
  if (muslim && _near(day, _eidAlAdha)) return Festival.eidAlAdha;
  if (diwaliCountries.contains(cc) && _near(day, _diwali, before: 1, after: 1)) return Festival.diwali;
  if (lunarNewYearCountries.contains(cc) && _near(day, _lunarNewYear, before: 1, after: 3)) {
    return Festival.lunarNewYear;
  }
  if (!muslim && m == 12 && d >= 20 && d <= 26) return Festival.christmas;
  return null;
}
