import 'dart:convert';
import 'dart:io';

import 'package:flutter_test/flutter_test.dart';
import 'package:hourscape/data/cities/catalog_format.dart';
import 'package:hourscape/engine/scene_catalog.dart';

/// A place without its own landmark shows its country's (usually the
/// capital's monument); generic archetypes are never resolved.
void main() {
  final catalog = SceneCatalog.fromJson(
    jsonDecode(File('assets/catalog/scenes.json').readAsStringSync()) as Map<String, dynamic>,
  );
  final places = {for (final c in parseCatalog(File('assets/catalog/cities.json').readAsStringSync())) c.id: c};

  test('Bangladesh: cities with their own monument keep it; the rest show Dhaka', () {
    expect(catalog.resolve(places['sylhet-bd']!)!.id, 'sylhet');
    expect(catalog.resolve(places['narayanganj-bd']!)!.id, 'narayanganj');
    expect(catalog.resolve(places['chattogram-bd']!)!.id, 'chattogram');
    final gazipur = places['gazipur-bd']!;
    expect(catalog.resolve(gazipur)!.id, 'dhaka');
    expect(catalog.ownLandmark(gazipur), isNull);
  });

  test('other countries fall back to their national scene', () {
    expect(catalog.resolve(places['lyon-fr']!)!.id, 'paris');
    expect(catalog.resolve(places['madurai-in']!)!.id, 'new_delhi');
    expect(catalog.resolve(places['houston-us']!)!.id, 'washington');
  });

  test('capital scenes stand in for the rest of their country', () {
    for (final (place, scene) in [
      ('kumasi-gh', 'accra'),
      ('basrah-iq', 'baghdad'),
      ('kandahar-af', 'kabul'),
      ('lubumbashi-cd', 'kinshasa'),
      ('samarkand-uz', 'tashkent'),
      ('dire-dawa-et', 'addis_ababa'),
      ('oran-dz', 'algiers'),
      ('lviv-ua', 'kyiv'),
      ('krakow-pl', 'warsaw'),
      ('medellin-co', 'bogota'),
      ('siem-reap-kh', 'phnom_penh'),
      ('valparaiso-cl', 'santiago'),
      ('huambo-ao', 'luanda'),
      ('abidjan-ci', 'yamoussoukro'),
      ('almaty-kz', 'astana'),
      ('guayaquil-ec', 'quito'),
      ('aleppo-sy', 'damascus'),
      ('gulu-ug', 'kampala'),
      ('santiago-de-cuba-cu', 'havana'),
      ('touba-sn', 'dakar'),
      ('cluj-napoca-ro', 'bucharest'),
      ('homyel-by', 'minsk'),
      ('sfax-tn', 'tunis'),
      ('maracaibo-ve', 'caracas'),
      ('omdurman-sd', 'khartoum'),
      ('beira-mz', 'maputo'),
      ('kitwe-zm', 'lusaka'),
      ('douala-cm', 'yaounde'),
      ('sikasso-ml', 'bamako'),
      ('quetzaltenango-gt', 'guatemala_city'),
      ('santiago-de-los-caballeros-do', 'santo_domingo'),
      ('aden-ye', 'sanaa'),
      ('toamasina-mg', 'antananarivo'),
      ('ganja-az', 'baku'),
      ('zarqa-jo', 'amman'),
      ('espoo-fi', 'helsinki'),
      ('luang-prabang-la', 'vientiane'),
      ('bergen-no', 'oslo'),
      ('zurich-ch', 'bern'),
      ('plovdiv-bg', 'sofia'),
      ('split-hr', 'zagreb'),
      ('cork-ie', 'dublin'),
      ('nis-rs', 'belgrade'),
      ('batumi-ge', 'tbilisi'),
      ('gyumri-am', 'yerevan'),
      ('tripoli-lb', 'beirut'),
      ('seeb-om', 'muscat'),
      ('benghazi-ly', 'tripoli'),
      ('erdenet-mn', 'ulaanbaatar'),
      ('isfara-tj', 'dushanbe'),
      ('bulawayo-zw', 'harare'),
      ('gisenyi-rw', 'kigali'),
      ('maradi-ne', 'niamey'),
      ('moundou-td', 'ndjamena'),
      ('bobo-dioulasso-bf', 'ouagadougou'),
      ('borama-so', 'mogadishu'),
      ('carrefour-ht', 'port_au_prince'),
      ('san-pedro-sula-hn', 'tegucigalpa'),
      ('ciudad-del-este-py', 'asuncion'),
      ('leon-ni', 'managua'),
      ('kaunas-lt', 'vilnius'),
      ('daugavpils-lv', 'riga'),
      ('tartu-ee', 'tallinn'),
      ('kosice-sk', 'bratislava'),
      ('maribor-si', 'ljubljana'),
      ('durres-al', 'tirana'),
      ('kumanovo-mk', 'skopje'),
      ('tiraspol-md', 'chisinau'),
      ('banja-luka-ba', 'sarajevo'),
      ('osh-kg', 'bishkek'),
      ('turkmenabat-tm', 'ashgabat'),
      ('salto-uy', 'montevideo'),
      ('esch-sur-alzette-lu', 'luxembourg'),
      ('niksic-me', 'podgorica'),
      ('prizren-xk', 'pristina'),
      ('limassol-cy', 'nicosia'),
      ('al-muharraq-bh', 'manama'),
      ('sengkurong-bn', 'bandar_seri_begawan'),
      ('phuntsholing-bt', 'thimphu'),
      ('san-miguelito-pa', 'panama_city'),
      ('limon-cr', 'san_jose'),
      ('soyapango-sv', 'san_salvador'),
      ('spanish-town-jm', 'kingston'),
      ('keren-er', 'asmara'),
      ('rundu-na', 'windhoek'),
      ('francistown-bw', 'gaborone'),
      ('sokode-tg', 'lome'),
      ('cotonou-bj', 'porto_novo'),
      ('nouadhibou-mr', 'nouakchott'),
      ('lelydorp-sr', 'paramaribo'),
      ('linden-gy', 'georgetown'),
      ('vacoas-mu', 'port_louis'),
      ('balbala-dj', 'djibouti'),
      ('chaguanas-tt', 'port_of_spain'),
      ('hamhung-kp', 'pyongyang'),
      ('gaza-ps', 'al_aqsa'),
      ('yangon-mm', 'bagan'),
      ('sucre-bo', 'la_paz'),
      ('dar-es-salaam-tz', 'stone_town'),
      ('taipa-mo', 'macau'),
      ('bayamon-pr', 'san_juan'),
      ('bandariba-cw', 'willemstad'),
      ('noord-aw', 'oranjestad'),
      ('lucaya-bs', 'nassau'),
      ('les-escaldes-ad', 'andorra_la_vella'),
      ('le-lamentin-mq', 'fort_de_france'),
      ('lae-pg', 'port_moresby'),
      ('maputsoe-ls', 'maseru'),
      ('serekunda-gm', 'banjul'),
      ('maliana-tl', 'dili'),
      ('mont-dore-nc', 'noumea'),
      ('pointe-noire-cg', 'brazzaville'),
      ('bujumbura-bi', 'gitega'),
      ('san-ignacio-bz', 'xunantunich'),
      ('bimbo-cf', 'bangui'),
      ('mindelo-cv', 'praia'),
      ('nasinu-fj', 'suva'),
      ('matoury-gf', 'kourou'),
      ('nzerekore-gn', 'conakry'),
      ('baie-mahault-gp', 'memorial_acte'),
      ('bata-gq', 'malabo'),
      ('yigo-village-gu', 'hagatna'),
      ('gabu-gw', 'bissau'),
      ('moutsamoudou-km', 'moroni'),
      ('west-bay-ky', 'pedro_st_james'),
      ('gros-islet-lc', 'pitons'),
      ('gbarnga-lr', 'monrovia'),
      ('dalap-uliga-dorrit-mh', 'majuro'),
      ('mosta-mt', 'valletta'),
      ('blantyre-mw', 'lilongwe'),
      ('faaa-pf', 'papeete'),
      ('saint-pierre-re', 'piton_fournaise'),
      ('panatina-sb', 'honiara'),
      ('kenema-sl', 'freetown'),
      ('yei-ss', 'juba'),
      ('manzini-sz', 'sibebe'),
      ('calliaqua-vc', 'kingstown'),
      ('saint-croix-vi', 'charlotte_amalie'),
      ('koungou-yt', 'mamoudzou'),
      ('port-gentil-ga', 'libreville'),
      ('tel-aviv-il', 'bahai_gardens'),
      ('dakhla-eh', 'laayoune'),
    ]) {
      final p = places[place];
      if (p == null || catalog.ownLandmark(p) != null) continue;
      expect(catalog.resolve(p)!.id, scene, reason: place);
    }
  });

  test('every country in the catalogue has a national scene', () {
    final missing = {for (final p in places.values) p.countryCode.toUpperCase()}
        .where((cc) => !catalog.landmarks.any((l) => l.nationalOf == cc))
        .toList();
    expect(missing, isEmpty);
  });

  test('at most one national scene per country, and it is in that country', () {
    final seen = <String, String>{};
    for (final l in catalog.landmarks.where((l) => l.nationalOf != null)) {
      final cc = l.nationalOf!;
      expect(seen[cc], isNull, reason: '$cc has ${seen[cc]} and ${l.id}');
      seen[cc] = l.id;
      final own = l.cityIds.map((id) => places[id]?.countryCode.toUpperCase()).toSet();
      expect(own, contains(cc), reason: '${l.id} stands in for $cc but lists no place there');
    }
  });
}
