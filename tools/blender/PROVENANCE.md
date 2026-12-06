# Landmark scenes: provenance and rights

Every scene is **modelled from code** in `tools/blender/cities/<id>.py`, using
the shared kit's primitives and flat palette materials. That means:

- no photographs, scans, photogrammetry, purchased models, textures or
  AI-generated meshes;
- proportions for Paris, New York, London, Berlin, Mumbai, Tokyo and Sydney were checked against published figures, cited in their docstrings; the twelve scenes added last (Sylhet, Chattogram, Bengaluru, Colombo, Riyadh, Doha, Lagos, Nairobi, Johannesburg, Vancouver, São Paulo, Manila), the Rijksmuseum, and the twelve added on 5 Dec 2026 (Narayanganj's from the owner's own photos) had their shapes and colours checked against Wikipedia photos, not their dimensions; of the 36 capitals added on 6 Dec 2026, those whose docstrings cite Wikipedia were checked against its article summary (and, for about half, its lead photo), the rest were drawn from memory of published photos and say so; the other scenes were modelled from memory of published figures and say so in their docstrings;
- the layers are rendered on GitHub Actions (`.github/workflows/render.yml`,
  `bpy` 4.x, Cycles CPU);
- they are checked with `check_assets.py` and installed with `register_scene.py`.

The scenes are stylised. Heights are compressed to fit the 52 m tile, small
features are enlarged so they read at widget size, and no logos, signage or
people appear (Ponte City's advertising crown is a plain band). National
flags appear only where they belong to the landmark (Chattogram, Nairobi,
Manila); statues are reduced to simple massing.

## Rights status (unverified flags, not legal advice — check before the public launch)

Every status below, including the "OK" and "public domain" ones, was written from
general knowledge and has not been checked against a source.

A building being in a public place doesn't make every use of its image free.
Some owners register the **building's image as a trademark**, or claim rights
in its **night lighting**. Several countries also restrict commercial
reproductions of cultural heritage. Items marked **Review** should be checked,
for example by asking the owner or a lawyer, before HourScape is sold with that
scene bundled. If a check fails, ship that city with an archetype scene instead.

| Scene | Landmark | Concern | Status |
|---|---|---|---|
| agra | Taj Mahal (1653) | Public domain; ASI rules govern commercial filming at the site, not illustrations | OK |
| amsterdam | Rijksmuseum (1885, Cuypers d. 1921) | Public domain; the museum's name and logo are trademarks (none shown) | OK |
| athens | Parthenon, Erechtheion | Public domain; Greek law restricts commercial use of images of antiquities | Review |
| auckland | Sky Tower (1997) | Operator trademarks the tower's image | Review |
| bangkok | Wat Arun (19th c.) | Public domain; religious site | OK |
| barcelona | Sagrada Família | Gaudí's work is public domain; later towers follow newer designs, and the basilica foundation licenses its image | Review |
| beijing | Temple of Heaven (1420) | Public domain | OK |
| bengaluru | Vidhana Soudha (1956) | Government building; architect's copyright may still run in India (life + 60) | Review |
| berlin | Brandenburg Gate (1791); TV tower (1969) | Gate is public domain. TV tower: design by state architects, no known enforcement | OK |
| budapest | Hungarian Parliament (1904) | Public domain | OK |
| buenos_aires | Obelisco (1936; architect d. 1970) | Architect's copyright may still run in Argentina (life + 70) | Review |
| cairo | Giza pyramids, Sphinx | Egyptian antiquities law restricts commercial *replicas* of antiquities | Review |
| cape_town | Table Mountain, Bo-Kaap | Natural landmark; generic houses | OK |
| chattogram | Court Building (1898) | Public domain | OK |
| chicago | Willis Tower (1973) | Name and image are trademarked | Review |
| colombo | Lotus Tower (2019) | Recent architecture; operator may control its image | Review |
| dhaka | Central Shaheed Minar (Hamidur Rahman, d. 1988) | Architect's copyright may still run in Bangladesh (life + 60) | Review |
| doha | Museum of Islamic Art (2008, I. M. Pei d. 2019) | Architect's copyright and Qatar Museums' image rights | Review |
| dubai | Burj Khalifa (2010) | Name and image are registered trademarks of Emaar | Review |
| edinburgh | Edinburgh Castle, Scott Monument | Public domain | OK |
| florence | Florence Cathedral, Giotto's Campanile | Public domain; Italy's Cultural Heritage Code may require authorisation for commercial reproduction | Review |
| hong_kong | Clock Tower (1915), Star Ferry | Public domain. The backdrop towers are generic | OK |
| honolulu | Diamond Head, Waikiki | Natural landmark; the hotels are generic | OK |
| istanbul | Hagia Sophia (537) | Public domain | OK |
| jakarta | Monas (1975; architect d. 1984) | Architect's copyright may still run in Indonesia | Review |
| johannesburg | Ponte City (1975), Hillbrow Tower (1971) | Recent architecture; Ponte's crown carries third-party advertising (not shown) | Review |
| karachi | Mazar-e-Quaid (1970; architect d. 1990) | Architect's copyright may still run in Pakistan | Review |
| kathmandu | Boudhanath Stupa | Public domain; a religious site. The painted eyes are a sacred motif, so check how they are depicted | Review (sensitivity) |
| kolkata | Victoria Memorial (1921) | Public domain | OK |
| kuala_lumpur | Petronas Twin Towers (1998) | PETRONAS trademarks the towers' image and has enforced it | Review (high) |
| kyoto | Kinkaku-ji (rebuilt 1955) | Temple asks for permission for commercial use of its image | Review |
| lagos | National Arts Theatre (1976) | Government building; recent architecture | Review |
| lahore | Badshahi Mosque (1673) | Public domain; religious site | OK |
| lisbon | Belém Tower (1519) | Public domain | OK |
| london | Elizabeth Tower (1859) | Public domain. Parliament's portcullis logo isn't used | OK |
| los_angeles | Griffith Observatory (1935) | US buildings from before 1990 have no architectural copyright. The Hollywood sign (trademark) is deliberately absent | OK |
| madrid | Puerta de Alcalá (1778) | Public domain | OK |
| manila | Rizal Monument (1913, Kissling d. 1919) | Public domain; national shrine | OK |
| marrakesh | Koutoubia Mosque (12th c.) | Public domain; religious site | OK |
| melbourne | Flinders Street Station (1910) | Public domain | OK |
| mexico_city | Angel of Independence (1910) | Public domain | OK |
| moscow | St Basil's (1561), Spasskaya Tower | Public domain | OK |
| mumbai | Gateway of India (1924); Taj Mahal Palace hotel (1903) | Gateway is public domain. The Taj hotel's facade is reportedly a registered trademark of IHCL | Review |
| nairobi | KICC (1973, Nostvik d. 1992, Mutiso) | Architects' copyright may still run | Review |
| new_delhi | India Gate (1931), canopy | Public domain (Lutyens d. 1944) | OK |
| new_york | Empire State Building (1931) | Name and image are trademarks of Empire State Realty Trust, which licenses them | Review |
| osaka | Osaka Castle (keep rebuilt 1931) | Public domain | OK |
| paris | Eiffel Tower (1889) | Structure is public domain. The *night illumination* is protected, so the night layer uses a generic warm glow with no sparkle | OK (keep night generic) |
| pisa | Leaning Tower, Duomo | Public domain; Italy's Cultural Heritage Code may require authorisation | Review |
| prague | Týn Church, Old Town Hall | Public domain | OK |
| reykjavik | Hallgrímskirkja (1986; architect d. 1950) | Copyright likely expired (life + 70) | OK |
| rio_de_janeiro | Christ the Redeemer (1931) | The Archdiocese of Rio claims rights over the statue's image | Review (high) |
| riyadh | Kingdom Centre (2002) | Owner likely trademarks the tower's image | Review |
| rome | Colosseum | Italy's Cultural Heritage Code requires authorisation or a fee for commercial reproductions of state cultural assets | Review |
| san_francisco | Golden Gate Bridge (1937) | Golden Gate Bridge District holds trademarks on its name and image | Review |
| sao_paulo | MASP (1968, Lina Bo Bardi d. 1992) | Architect's copyright runs in Brazil (life + 70); the museum guards its image | Review |
| seattle | Space Needle (1962) | The Space Needle's shape is a registered trademark and actively licensed | Review (high) |
| seoul | N Seoul Tower (1971), Sungnyemun | Tower name and image are trademarked by its operator. Sungnyemun is public domain | Review |
| shanghai | Oriental Pearl Tower (1994) | Recent architecture; the operator trademarks the image | Review |
| singapore | Marina Bay Sands (2010) | The building's silhouette is a registered trademark of Las Vegas Sands | Review (high) |
| st_petersburg | Church of the Savior on Spilled Blood (1907) | Public domain | OK |
| stockholm | Stockholm City Hall (1923; architect d. 1945) | Copyright likely expired (life + 70) | OK |
| sydney | Sydney Opera House (1973) | The SOH Trust registers the building's image as a trademark and asks for permission for commercial use | Review (high) |
| sylhet | Ali Amjad's Clock (1874), Keane Bridge (1936) | Public domain | OK |
| tokyo | Tokyo Tower (1958), Zojoji gate | The tower's image is trademarked by its operator | Review |
| toronto | CN Tower (1976) | Canada Lands Company trademarks the name and image | Review |
| vancouver | Canada Place (1986) | Canada Place Corporation trademarks the sails | Review |
| venice | St Mark's Campanile, Basilica, Doge's Palace | Public domain; Italy's Cultural Heritage Code may require authorisation | Review |
| vienna | St. Stephen's Cathedral | Public domain | OK |
| washington | United States Capitol | US federal government work, public domain | OK |
| khulna | Sixty Dome Mosque, Bagerhat (15th c.) | Public domain; UNESCO World Heritage site | OK |
| barishal | Barishal launch terminal and river launches | Generic port scene, no single protected design | OK |
| coxs_bazar | Cox's Bazar sea beach | Natural site | OK |
| srimangal | Srimangal tea gardens | Generic landscape | OK |
| rangpur | Tajhat Palace (early 20th c.) | Public domain (built ~1917) | OK |
| narayanganj | Chashara roundabout monument (late 20th c.) | Modern public monument; sculptor's copyright may still run in Bangladesh (life + 60); shapes checked against the owner's photos | Review |
| dinajpur | Kantajew Temple (1704-1752) | Public domain; protected heritage site | OK |
| islamabad | Faisal Mosque (1986, Vedat Dalokay d. 1991) | Architect's copyright may run in Pakistan (life + 50) | Review |
| abu_dhabi | Sheikh Zayed Grand Mosque (2007) | Recent; the mosque centre publishes rules for commercial imagery | Review |
| casablanca | Hassan II Mosque (1993, Michel Pinseau d. 1999) | Recent; architect's copyright likely still runs | Review |
| milan | Milan Cathedral (1386-1965) | Public domain; the Veneranda Fabbrica licenses commercial images | Review |
| brussels | Atomium (1958, André Waterkeyn d. 2005) | The Atomium's image is protected and licensed by asbl Atomium / SABAM | Review |
| munich | Frauenkirche (1488) | Public domain | OK |
| chennai | Kapaleeshwarar Temple (gopuram 1906) | Public domain; religious site | OK |
| copenhagen | Nyhavn (17th-18th c. houses) | Public domain; generic ships | OK |
| montreal | Biosphère (1967, Buckminster Fuller d. 1983) | Fuller's estate may hold rights in the design | Review |
| kuwait_city | Kuwait Towers (1979, Malene Bjørn d. 2011) | Recent; architect's copyright likely runs | Review |
| mymensingh | Shashi Lodge (1905-11) | Public domain | OK |
| cumilla | Shalban Vihara (7th-8th c.) | Public domain archaeological site | OK |
| rajshahi | Varendra Research Museum courtyard (1910) | Public domain | OK |
| guangzhou | Canton Tower (2010) | Modern building; check image rights in China | Review |
| ho_chi_minh_city | Notre-Dame Cathedral Basilica of Saigon (1880) | Public domain | OK |
| hyderabad | Charminar (1591) | Public domain | OK |
| taipei | Taipei 101 (2004) | Taipei Financial Center Corp. trademarks the name and shape | Review |
| hanoi | One Pillar Pagoda (1049, rebuilt 1955) | Public domain | OK |
| lima | Cathedral of Lima (17th c.) | Public domain | OK |
| tehran | Azadi Tower (1971) | Architect Hossein Amanat (living); check | Review |
| xian | Bell Tower of Xi'an (1384) | Public domain | OK |
| wuhan | Yellow Crane Tower (rebuilt 1985) | Traditional design, modern rebuild | OK |
| alexandria | Citadel of Qaitbay (1477) | Public domain | OK |
| arch_coastal_town | Generic harbour town (archetype, invented) | Original design, imitates no real place | OK |
| accra | Black Star Gate, Black Star Square (1961) | Designer not clearly recorded; Ghana copyright life + 70 | Review |
| baghdad | Al-Shaheed Monument (1983, Saman Kamal, Ismail Fatah Al Turk d. 2004) | Artists' copyright still runs | Review |
| kabul | Darul Aman Palace (1920s) | Public domain | OK |
| kinshasa | Limete Tower (1974, Olivier-Clément Cacoub d. 2008) | Architect's copyright still runs | Review |
| tashkent | Amir Timur statue (1993), Tashkent Chimes (1947), Hotel Uzbekistan (1974) | Statue and hotel still in copyright | Review |
| addis_ababa | Lion of Judah monument (1930, Georges Gardet d. 1939), La Gare (1929) | Public domain | OK |
| algiers | Maqam Echahid (1982, Bashir Yellès d. 2022, Marian Konieczny d. 2017) | Artists' copyright still runs | Review |
| kyiv | Saint Sophia Cathedral and bell tower (11th–18th c.) | Public domain | OK |
| warsaw | Palace of Culture and Science (1955, Lev Rudnev d. 1956) | Poland life + 70: public domain from 1 Jan 2027 | Review |
| bogota | Monserrate sanctuary (17th c., rebuilt 1920s) and La Candelaria | Public domain | OK |
| phnom_penh | Independence Monument (1958, Vann Molyvann d. 2017) | Architect's copyright still runs | Review |
| santiago | Cerro San Cristóbal, Virgin statue (1908) | Public domain | OK |
| luanda | Mausoleum of António Agostinho Neto (1982–2012) | Recent work, designers' copyright still runs | Review |
| yamoussoukro | Basilica of Our Lady of Peace (1989, Pierre Fakhoury) | Architect living | Review |
| astana | Bayterek (2002, Akmurza Rustembekov) | Architect's copyright still runs | Review |
| quito | Basílica del Voto Nacional (1892–1988, Emilio Tarlier) | Public domain | OK |
| damascus | Umayyad Mosque (715) | Public domain | OK |
| kampala | Kasubi Tombs, Muzibu Azaala Mpanga (1882; rebuilt after 2010) | Traditional architecture, public domain; a royal burial site, shown with care | OK |
| havana | Morro Castle (1589) and lighthouse (1845) | Public domain | OK |
| dakar | African Renaissance Monument (2010, Pierre Goudiaby, Ousmane Sow d. 2016) | Artists' copyright still runs | Review |
| bucharest | Palace of the Parliament (1984–1997, Anca Petrescu d. 2013) | Architect's copyright still runs | Review |
| minsk | National Library of Belarus (2006, Viktor Kramarenko, Mikhail Vinogradov) | Architects' copyright still runs | Review |
| tunis | Al-Zaytuna Mosque (9th c., minaret 1894) | Public domain | OK |
| caracas | El Ávila; Hotel Humboldt (1956, Tomás Sanabria d. 2008) | Hotel architect's copyright still runs | Review |
| khartoum | Corinthia Hotel (2008) at Al-Mogran | Recent building, architect's copyright runs | Review |
| maputo | CFM railway station (1916) | Public domain | OK |
| lusaka | National Assembly of Zambia (1967) | Architect's copyright may still run | Review |
| yaounde | Reunification Monument (1974, Armand Salomon; sculpture Gédéon Mpando) | Artists' copyright still runs | Review |
| bamako | BCEAO Tower (1990s) | Recent building, architect's copyright runs | Review |
| guatemala_city | National Palace of Culture (1943, Rafael Pérez de León) | Architect's copyright may still run | Review |
| santo_domingo | Alcázar de Colón (1510–1514) | Public domain | OK |
| sanaa | Old City of Sana'a, Bab al-Yemen | Public domain (traditional architecture) | OK |
| antananarivo | Rova, Manjakamiadana (1867–1873, James Cameron; restored) | Public domain | OK |
| baku | Maiden Tower (12th c.); Flame Towers (2012, HOK) in the background | Tower public domain; Flame Towers still in copyright | Review |
| amman | Temple of Hercules, Amman Citadel (2nd c.) | Public domain | OK |
| helsinki | Helsinki Cathedral (1852, Carl Ludvig Engel) | Public domain | OK |
| vientiane | Patuxai (1957–68, Tham Sayasithsena) | Architect's copyright may still run | Review |
| oslo | Oslo Opera House (2008, Snøhetta); Barcode towers behind | Recent building, architect's copyright runs; Norway allows buildings in public view | Review |
| bern | Zytglogge (13th c.) | Public domain | OK |
| sofia | St Alexander Nevsky Cathedral (1882–1912, Alexander Pomerantsev) | Public domain; religious site | OK |
| zagreb | St Mark's Church (13th c.; roof tiles 1880) | Public domain; religious site | OK |
| dublin | Ha'penny Bridge (1816) | Public domain | OK |
| belgrade | Church of Saint Sava (1935–2004, Aleksandar Deroko, Bogdan Nestorović) | Copyright likely expired (life + 70); religious site | OK |
| tbilisi | Holy Trinity Cathedral (1995–2004, Archil Mindiashvili) | Recent building, architect's copyright runs | Review |
| yerevan | The Cascade (1971–80, Jim Torosyan) | Architect's copyright still runs | Review |
| beirut | Raouché Pigeon Rocks (natural) | Natural landform, no copyright | OK |
| muscat | Sultan Qaboos Grand Mosque (2001, Quad Design) | Recent building, architect's copyright runs; religious site | Review |
| tripoli | Red Castle, Assaraya al-Hamra (7th c. onward) | Public domain | OK |
| ulaanbaatar | Government Palace (1951; Chinggis Khan monument 2006) | Statues' and architects' copyright may still run | Review |
| dushanbe | Ismoil Somoni Monument (1999) | Artists' copyright still runs | Review |
| harare | National Heroes' Acre (1982, built with North Korean designers) | Artists' copyright still runs; a burial ground, shown with care | Review |
| kigali | Kigali Convention Centre (2016, Roswag & Jankowski) | Recent building, architect's copyright runs | Review |
| niamey | Grand Mosque of Niamey (1970s) | Architect's copyright may still run; religious site | Review |
| ndjamena | N'Djamena Grand Mosque (1974–78) | Architect's copyright may still run; religious site | Review |
| ouagadougou | Cathedral of the Immaculate Conception (1936) | Copyright likely expired (life + 70); religious site | OK |
| mogadishu | Mosque of Islamic Solidarity (1987) | Architect's copyright may still run; religious site | Review |
| port_au_prince | Le Marron Inconnu (1967, Albert Mangonès) | Artists' copyright still runs | Review |
| tegucigalpa | Cathedral of St Michael the Archangel (1782) | Public domain; religious site | OK |
| asuncion | National Pantheon of the Heroes (1863–1936) | Public domain | OK |
| managua | Old Cathedral of Managua (1928–38) | Copyright likely expired (life + 70); religious site | OK |
| vilnius | Vilnius Cathedral (1783–1801, Laurynas Gucevičius) and bell tower | Public domain; religious site | OK |
| riga | House of the Blackheads (1334; rebuilt 1995–99) | Historic design, faithful modern rebuild | OK |
| tallinn | Tallinn Town Hall (1404) | Public domain | OK |
| bratislava | Bratislava Castle (rebuilt 1957–68 on the 18th-c. form) | Historic design, public domain | OK |
| ljubljana | Franciscan Church (1660) and Triple Bridge (1842; side bridges 1932, Jože Plečnik) | Plečnik died 1957: public domain | OK |
| tirana | Et'hem Bey Mosque (1793–1821), Clock Tower (1822), Skanderbeg statue (1968, Odhise Paskali) | Buildings public domain; statue's copyright may still run | Review |
| skopje | Warrior on a Horse (2011, Valentina Stefanovska) and Stone Bridge (15th c.) | Statue's copyright still runs | Review |
| chisinau | Triumphal Arch (1840) and Nativity Cathedral (1836, Abram Melnikov) | Public domain; religious site | OK |
| sarajevo | Sebilj (1891, Alexander Wittek) | Public domain | OK |
| bishkek | Ala-Too Square: State Historical Museum (1984), Manas monument (2011) | Statue's and architects' copyright still runs | Review |
| ashgabat | Independence Monument (2001) | Recent work, designers' copyright still runs | Review |
| montevideo | Palacio Salvo (1928, Mario Palanti) | Copyright likely expired (life + 70) | OK |
| luxembourg | Adolphe Bridge (1900–03, Paul Séjourné); Notre-Dame cathedral spires; State Savings Bank | Historic designs, public domain | OK |
| monaco | Monte Carlo Casino (1863–79, Charles Garnier and others) | Historic design, but the casino's image is a registered brand of its owner (SBM) | Review |
| podgorica | Millennium Bridge (2005, Mladen Ulićević) | Recent structure, designer's copyright runs | Review |
| pristina | National Library of Kosovo (1982, Andrija Mutnjaković) | Architect's copyright still runs | Review |
| nicosia | Selimiye Mosque (13th–14th c. cathedral, Ottoman minarets) | Historic design, public domain; a place of worship | OK |
| manama | Bahrain World Trade Center (2008, Atkins) | Recent building, architect's copyright runs | Review |
| bandar_seri_begawan | Omar Ali Saifuddien Mosque (1958, Rudolfo Nolli) | Architect died 1963; a place of worship, shown with care | OK |
| thimphu | Tashichho Dzong (rebuilt 1960s on the traditional form) | Traditional design; a seat of government and monastery | OK |
| panama_city | Biomuseo (2014, Frank Gehry) | Recent building, architect's copyright runs | Review |
| san_jose | National Theatre of Costa Rica (1891–97) | Historic design, public domain | OK |
| san_salvador | Monumento al Divino Salvador del Mundo (1942) | Sculptor's copyright status unclear | Review |
| kingston | Devon House (1881, George Stiebel's mansion) | Historic design, public domain | OK |
| asmara | Fiat Tagliero Building (1938, Giuseppe Pettazzi); no logo, the sign is plain red blocks | Architect's dates unclear; check | Review |
| windhoek | Christuskirche (1907–10, Gottlieb Redecker) | Historic design, public domain; a place of worship | OK |
| gaborone | Three Dikgosi Monument (2005, North Korean Mansudae studio) | Sculptors' copyright still runs; statues reduced to massing | Review |
| lome | Independence Monument (1960, Paul Ahyi) | Sculptor died 2010, copyright runs | Review |
| porto_novo | Great Mosque of Porto-Novo (1912–35, Afro-Brazilian style) | Historic design, public domain; a place of worship | OK |
| nouakchott | Saudi Mosque (1970s) | Designer unknown; check | Review |
| paramaribo | Cathedral Basilica of Saints Peter and Paul (1883–85) | Historic design, public domain; a place of worship | OK |
| georgetown | St. George's Cathedral (1889–92, Arthur Blomfield) | Historic design, public domain; a place of worship | OK |
| male | Islamic Centre, Malé (1984) | Recent building, designer's copyright likely runs | Review |
| port_louis | Government House (1738 onward) and Queen Victoria statue (1904) | Historic designs, public domain | OK |
| djibouti | Hamoudi Mosque (1891) | Historic design, public domain; a place of worship | OK |
| port_of_spain | The Red House (1904–07, Daniel Hahn) | Historic design, public domain | OK |
| pyongyang | Ryugyong Hotel (1987-2011, Baikdoosan Architects) | Recent building, architects' copyright runs; politically sensitive country | Review |
| al_aqsa | Al-Aqsa compound: the Qibli prayer hall and the Dome of the Rock (7th-8th c., rebuilt since) | Historic designs, public domain; a holy site in a contested city, shown with care | Review |
| bagan | Temples and stupas of Bagan (11th-13th c.); generic types, no single monument copied | Historic designs, public domain | OK |
| la_paz | La Paz hillside and Illimani; Mi Teleferico cabins (2014) as generic shapes | City and mountain view, no copyrightable design copied | OK |
| stone_town | Stone Town, Zanzibar: House of Wonders (1883) and the Old Fort (1699) | Historic designs, public domain | OK |
| gibraltar | Rock of Gibraltar; Moorish Castle Tower of Homage (14th c.) | Natural landmark and historic design, public domain | OK |
| macau | Ruins of St. Paul's (1602-40 facade) | Historic design, public domain | OK |
| san_juan | Castillo San Felipe del Morro (16th-18th c.) | Historic design, public domain | OK |
| willemstad | Handelskade merchant houses (18th c.); Queen Emma Bridge (1888) | Historic designs, public domain | OK |
| oranjestad | Fort Zoutman (1798) and Willem III Tower (1868) | Historic designs, public domain | OK |
| bridgetown | Parliament Buildings of Barbados (1870s) | Historic design, public domain | OK |
| nassau | Government House, Nassau (1801); Columbus statue (1830) | Historic designs, public domain | OK |
| saint_peter_port | Castle Cornet (13th c. onward) | Historic design, public domain | OK |
| andorra_la_vella | Casa de la Vall (1580) | Historic design, public domain | OK |
| douglas | Tower of Refuge (1832, John Welch) | Historic design, public domain | OK |
| fort_de_france | Schoelcher Library (1887, Pierre-Henri Picq) | Historic design, public domain | OK |
| port_moresby | National Parliament House (1984) | Recent building, architects' copyright runs; the mosaic is an artwork, shown only as colour bands | Review |
| maseru | Basotho Hat craft centre (1980s), after the mokorotlo | Recent building; the hat form is a national symbol | Review |
| banjul | Arch 22 (1996, Pierre Goudiaby Atepa) | Recent structure, architect's copyright runs | Review |
| dili | Cristo Rei of Dili (1996, Mochamad Syailillah) | Recent statue, sculptor's copyright runs | Review |
| nukualofa | Royal Palace, Nuku'alofa (1867) | Historic design, public domain; a royal residence | OK |
| noumea | Tjibaou Cultural Centre (1998, Renzo Piano) | Recent building, architect's copyright runs | Review |
| victoria_sc | Victoria Clock Tower (1903) | Historic design, public domain | OK |
| brazzaville | Basilica of Sainte-Anne du Congo (1949, Roger Erell) | Architect's dates unclear; check | Review |
| saint_johns | St John's Cathedral, Antigua (1845-48) | Historic building | OK |
| roseau | Roseau Cathedral and Creole houses (1840s) | Historic building | OK |
| pitons | The Pitons, Saint Lucia (natural landmark) | Natural landmark | OK |
| kingstown | St Mary's Cathedral, Kingstown (1823, 1930s rebuild) | Historic building | OK |
| charlotte_amalie | Fort Christian (1671-80) | Historic building | OK |
| pedro_st_james | Pedro St. James great house (1780) | Historic building | OK |
| grand_turk | Grand Turk Lighthouse (1852) | Historic structure | OK |
| memorial_acte | Memorial ACTe (2015; Berthelot, Mocka-Celestine, Marton) | Recent architecture; simplified massing only; check | Review |
| kourou | Generic heavy launcher at the Guiana Space Centre | Generic rocket shape, no Ariane/ESA marks beyond a blue band; check | Review |
| xunantunich | El Castillo, Xunantunich (Maya, c. 800 AD) | Ancient monument | OK |
| gitega | Royal drum sanctuary of Gishora (traditional huts, drummers) | Traditional architecture and practice | OK |
| bangui | Notre-Dame Cathedral of Bangui (1937) | Historic building; tower shape from memory | Review |
| praia | Plateau of Praia, Nossa Senhora da Graca church | Historic town | OK |
| conakry | Grand Mosque of Conakry (1982) | Recent architecture; simplified; check | Review |
| malabo | Cathedral of Santa Isabel (1897-1916) | Historic building | OK |
| bissau | Bissau Cathedral (1950) and Bissau Velho | Mid-century building; simplified; check | Review |
| moroni | Old Friday Mosque of Moroni (1427, rebuilt) | Historic building | OK |
| monrovia | Capitol Building, Monrovia (1950s) | Mid-century building; massing from memory; check | Review |
| lilongwe | Kamuzu Mausoleum (2006) | Recent architecture; simplified; check | Review |
| freetown | St John's Maroon Church (1820s) and Krio board houses | Historic building | OK |
| juba | Cattle camp on the White Nile (generic, traditional) | Traditional scene, no single building | OK |
| pico_cao_grande | Pico Cao Grande (natural landmark) | Natural landmark | OK |
| sibebe | Sibebe Rock and a Swazi homestead | Natural landmark, traditional huts | OK |
| piton_fournaise | Piton de la Fournaise (natural landmark) | Natural landmark | OK |
| mamoudzou | Mamoudzou lagoon, barge ferry, baobabs (generic mosque) | Generic waterfront scene | OK |
| suva | Government Buildings, Suva (1939) | Historic building | OK |
| tarawa | Maneaba meeting house (traditional, generic) | Traditional architecture | OK |
| majuro | Nitijela (Capitol Building), Majuro | Modern building; roof form from memory; check | Review |
| managaha | Managaha Island, Saipan (natural, WWII relics) | Natural landmark | OK |
| hagatna | Dulce Nombre de Maria Cathedral-Basilica (1959), latte stones | Mid-century building; simplified | Review |
| honiara | National Parliament of Solomon Islands (1993) | Recent architecture; simplified; check | Review |
| papeete | Overwater bungalows and a volcanic peak (generic) | Generic resort scene, no single hotel | OK |
| port_vila | Land-diving tower of Pentecost (traditional) | Traditional structure and practice | OK |
| apia | Immaculate Conception Cathedral, Apia (rebuilt 2014) | Recent rebuild; simplified; check | Review |
| elizabeth_castle | Elizabeth Castle, Jersey (1590s on) | Historic building | OK |
| valletta | Valletta: Carmelite dome and St Paul's spire, bastions | Historic townscape | OK |
| libreville | St Michael's Church of Nkembo, Libreville (1930s; carvings by Zephyrin Lendogno) | Carved columns and mosaic simplified, not copied; check | Review |
| bahai_gardens | Baha'i Gardens and Shrine of the Bab, Haifa (1953, 2001; Fariborz Sahba terraces) | Recent garden design; simplified; check | Review |
| laayoune | Saharan dunes and a Sahrawi camp near Laayoune (generic) | Natural and traditional scene, generic town | OK |
| arch_desert_town | Generic desert market quarter (archetype, invented) | Original design, imitates no real place | OK |
| arch_mountain_town | Generic mountain village (archetype, invented) | Original design, imitates no real place | OK |
| arch_nordic_town | Generic Nordic harbour town (archetype, invented) | Original design, imitates no real place | OK |
| arch_old_town | Generic old town square (archetype, invented) | Original design, imitates no real place | OK |
| arch_tropical_city | Generic tropical city centre (archetype, invented) | Original design, imitates no real place | OK |

The scene *titles* in `assets/catalog/scenes.json` are used only as descriptive
labels inside the app.
