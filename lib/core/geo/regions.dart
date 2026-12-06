/// The broad part of the world a country is in, for browsing landmarks.
///
/// Pure Dart (no Flutter): a plain lookup from ISO 3166 alpha-2 codes.
/// The Caucasus and Cyprus count as Europe, Türkiye as the Middle East.
enum WorldRegion {
  europe('Europe'),
  middleEast('Middle East'),
  africa('Africa'),
  asia('Asia'),
  americas('Americas'),
  oceania('Oceania');

  const WorldRegion(this.label);

  final String label;
}

const _codes = <WorldRegion, String>{
  WorldRegion.europe:
      'AD AL AM AT AZ BA BE BG BY CH CY CZ DE DK EE ES FI FR GB GE GG GI GR HR HU IE IM IS IT JE LT LU LV MC MD '
      'ME MK MT NL NO PL PT RO RS RU SE SI SK UA XK',
  WorldRegion.middleEast: 'AE BH IL IQ IR JO KW LB OM PS QA SA SY TR YE',
  WorldRegion.africa:
      'AO BF BI BJ BW CD CF CG CI CM CV DJ DZ EG EH ER ET GA GH GM GN GQ GW KE KM LR LS LY MA MG ML MR MU MW MZ '
      'NA NE NG RE RW SC SD SL SN SO SS ST SZ TD TG TN TZ UG YT ZA ZM ZW',
  WorldRegion.asia:
      'AF BD BN BT CN HK ID IN JP KG KH KP KR KZ LA LK MM MN MO MV MY NP PH PK SG TH TJ TL TM TW UZ VN',
  WorldRegion.americas:
      'AG AR AW BB BO BR BS BZ CA CL CO CR CU CW DM DO EC GF GP GT GY HN HT JM KY LC MQ MX NI PA PE PR PY SR SV '
      'TC TT US UY VC VE VI',
  WorldRegion.oceania: 'AU FJ GU KI MH MP NC NZ PF PG SB TO VU WS',
};

final Map<String, WorldRegion> _byCode = {
  for (final e in _codes.entries)
    for (final cc in e.value.split(' '))
      if (cc.isNotEmpty) cc: e.key,
};

/// The region of country [cc] (any case), or null for a code not listed.
WorldRegion? regionOf(String cc) => _byCode[cc.toUpperCase()];
