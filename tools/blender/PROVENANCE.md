# Landmark scenes: provenance and rights

Every scene is **modelled from code** in `tools/blender/cities/<id>.py`, using
the shared kit's primitives and flat palette materials. That means:

- no photographs, scans, photogrammetry, purchased models, textures or
  AI-generated meshes;
- proportions for Paris, New York, London, Berlin, Mumbai, Tokyo and Sydney were checked against published figures, cited in their docstrings; the other scenes were modelled from memory of published figures and say so in their docstrings;
- the layers are rendered on GitHub Actions (`.github/workflows/render.yml`,
  `bpy` 4.x, Cycles CPU);
- they are checked with `check_assets.py` and installed with `register_scene.py`.

The scenes are stylised. Heights are compressed to fit the 52 m tile, small
features are enlarged so they read at widget size, and no logos, signage,
flags or people appear.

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
| amsterdam | Canal houses (generic) | None: no specific building | OK |
| bangkok | Wat Arun (19th c.) | Public domain; religious site | OK |
| beijing | Temple of Heaven (1420) | Public domain | OK |
| berlin | Brandenburg Gate (1791); TV tower (1969) | Gate is public domain. TV tower: design by state architects, no known enforcement | OK |
| cairo | Giza pyramids, Sphinx | Egyptian antiquities law restricts commercial *replicas* of antiquities | Review |
| dhaka | Central Shaheed Minar (Hamidur Rahman, d. 1988) | Architect's copyright may still run in Bangladesh (life + 60) | Review |
| dubai | Burj Khalifa (2010) | Name and image are registered trademarks of Emaar | Review |
| hong_kong | Clock Tower (1915), Star Ferry | Public domain. The backdrop towers are generic | OK |
| honolulu | Diamond Head, Waikiki | Natural landmark; the hotels are generic | OK |
| istanbul | Hagia Sophia (537) | Public domain | OK |
| kathmandu | Boudhanath Stupa | Public domain; a religious site. The painted eyes are a sacred motif, so check how they are depicted | Review (sensitivity) |
| kolkata | Victoria Memorial (1921) | Public domain | OK |
| kuala_lumpur | Petronas Twin Towers (1998) | PETRONAS trademarks the towers' image and has enforced it | Review (high) |
| london | Elizabeth Tower (1859) | Public domain. Parliament's portcullis logo isn't used | OK |
| los_angeles | Griffith Observatory (1935) | US buildings from before 1990 have no architectural copyright. The Hollywood sign (trademark) is deliberately absent | OK |
| madrid | Puerta de Alcalá (1778) | Public domain | OK |
| melbourne | Flinders Street Station (1910) | Public domain | OK |
| mexico_city | Angel of Independence (1910) | Public domain | OK |
| moscow | St Basil's (1561), Spasskaya Tower | Public domain | OK |
| mumbai | Gateway of India (1924); Taj Mahal Palace hotel (1903) | Gateway is public domain. The Taj hotel's facade is reportedly a registered trademark of IHCL | Review |
| new_delhi | India Gate (1931), canopy | Public domain (Lutyens d. 1944) | OK |
| new_york | Empire State Building (1931) | Name and image are trademarks of Empire State Realty Trust, which licenses them | Review |
| paris | Eiffel Tower (1889) | Structure is public domain. The *night illumination* is protected, so the night layer uses a generic warm glow with no sparkle | OK (keep night generic) |
| reykjavik | Hallgrímskirkja (1986; architect d. 1950) | Copyright likely expired (life + 70) | OK |
| rome | Colosseum | Italy's Cultural Heritage Code requires authorisation or a fee for commercial reproductions of state cultural assets | Review |
| san_francisco | Golden Gate Bridge (1937) | Golden Gate Bridge District holds trademarks on its name and image | Review |
| seoul | N Seoul Tower (1971), Sungnyemun | Tower name and image are trademarked by its operator. Sungnyemun is public domain | Review |
| shanghai | Oriental Pearl Tower (1994) | Recent architecture; the operator trademarks the image | Review |
| singapore | Marina Bay Sands (2010) | The building's silhouette is a registered trademark of Las Vegas Sands | Review (high) |
| stockholm | Stockholm City Hall (1923; architect d. 1945) | Copyright likely expired (life + 70) | OK |
| sydney | Sydney Opera House (1973) | The SOH Trust registers the building's image as a trademark and asks for permission for commercial use | Review (high) |
| tokyo | Tokyo Tower (1958), Zojoji gate | The tower's image is trademarked by its operator | Review |
| toronto | CN Tower (1976) | Canada Lands Company trademarks the name and image | Review |

The scene *titles* in `assets/catalog/scenes.json` are used only as descriptive
labels inside the app.
