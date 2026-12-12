Place-name databases tag each name with a code for the kind of place it is: PPLC for a capital city, ADM1 for a state or province, MT for a mountain, MNAU for a gold mine. The codes come from the US National Geospatial-Intelligence Agency (NGA), whose list is used by the IATI aid transparency standard for project locations; GeoNames, the open gazetteer, uses a closely matching list. This dataset joins the two: 711 codes in nine feature classes, with a column saying which list each code is on.

## What stands out

- **Spot features take over a third of the codes.** 271 of the 711 codes are spot features (buildings, farms, mines, airports and the like), 137 are water features and 98 terrain. Populated places need only 19 codes, from PPL (a populated place) to PPLC (a capital).
- **There are 11 codes for kinds of mine**, from gold, coal and tin to diatomite, plus separate codes for a mine of any kind, an abandoned mine, a quarry and a mining area.
- **72 codes are for the sea floor**, such as seamounts, trenches and canyons, including one for undersea features later shown not to exist.
- **The two lists differ.** 29 codes are on GeoNames' list but not on the NGA list as IATI publishes it, among them university, restaurant, bus stop, opera house and fifth-order administrative divisions. Going the other way, 27 NGA codes are not used by GeoNames, among them 10 undersea features, five kinds of mine, subway stations and banana plantations.

## Data

- `data/feature-codes.csv`: one row per code with its feature class, name and definition, whether it is on the NGA list as IATI publishes it, and GeoNames' own name and definition.
- `data/feature-classes.csv`: the nine feature classes and how many codes each has.

The feature classes are A (administrative regions), H (water), L (areas such as parks and regions), P (populated places), R (roads and railroads), S (spot features), T (terrain: mountains, hills, valleys), U (undersea) and V (vegetation: forests, grassland).

## Method

- **Two copies of one list.** The NGA's own GEOnet Names Server could not be reached from our servers, so the NGA codes come from IATI's LocationType codelist, which IATI marks as a replicated copy of the NGA feature designation codes (682 codes). GeoNames' feature code list (684 codes, plus a placeholder `null` that is left out) is merged in by class and code.
- **Names and definitions** are IATI's where the code is on its list, otherwise GeoNames'. GeoNames' own wording is kept in separate columns. Its names drop the word "undersea" from the undersea class (U), and otherwise differ only for ANS ("archaeological/prehistoric site" against IATI's "ancient site"), GHAT (no accent) and capitalisation of three codes. 58 GeoNames codes have no definition; where both lists define a code, the definitions differ for seven (ADMD, DIP, LTER, PPLC, RGNH, SILL, SILU: GeoNames gives SILL the undersea definition and SILU the general one). PPLA5 and PPLG have no definition in either list.
- **Codes are unique across classes**, so `code` alone identifies a row.

## Source and licence

- IATI Standard 2.03, [LocationType codelist](https://iatistandard.org/en/iati-standard/203/codelists/locationtype/) and its feature class codelist (JSON downloads), retrieved 12 December 2026. IATI releases its codelists under CC BY 4.0, "IATI Standard (http://iatistandard.org/)", but its [licence](https://github.com/IATI/IATI-Guidance/blob/master/en/license.rst) does not cover descriptions on externally sourced codelists such as this one: those are the NGA's.
- GeoNames, [featureCodes_en.txt](https://download.geonames.org/export/dump/featureCodes_en.txt), retrieved 12 December 2026. Licence: CC BY 4.0, GeoNames ([geonames.org](https://www.geonames.org/)).
- The codes and their definitions come from the US National Geospatial-Intelligence Agency's GEOnet Names Server (GNS). The NGA states: "There are no licensing requirements or restrictions in place for the use of the GNS data" ([NGA](https://www.nga.mil/resources/US_Board_on_Geographic_Names_.html)).

This compilation is published under CC BY 4.0, which GeoNames requires for its material. Please credit: NGA GEOnet Names Server; IATI Standard (http://iatistandard.org/); GeoNames (geonames.org), CC BY 4.0.

This is a frozen snapshot taken on 12 December 2026, with checksums of the source files in `archive/PROVENANCE.md`.
