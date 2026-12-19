# JRC: residents and built-up area exposed to river floods

The share of residents and of built-up surface of each region and district that lies where a modelled river flood
reaches a depth, for floods expected once in 10, 100 and 500 years. Modelled; river floods only. 30,288 rows for 2,524
areas in 136 countries.

## Source

- Publisher: European Commission, Joint Research Centre (JRC), Copernicus Emergency Management Service (GloFAS).
- Files: [global river flood hazard maps v2.1.2](https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/CEMS-GLOFAS/flood_hazard/)
  and, for the weights, GHSL R2023A population (GHS-POP) and built-up surface (GHS-BUILT-S), epoch 2020, European
  Commission, Joint Research Centre.
- Licence stated by the publisher, in its [README](https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/CEMS-GLOFAS/flood_hazard/README.txt)
  (A02): "License information, restrictions on use: Open Data Commons Open Database License v1.0". Its
  [copyright notice](https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/CEMS-GLOFAS/flood_hazard/copyright.txt) adds that
  "any copyright and/or sui generis right on the dataset is licensed under the Creative Commons Attribution 4.0
  International (CC BY 4.0) licence" and asks for credit and for changes to be indicated. The GHSL weights are CC BY 4.0.
- Recommended citation: Baugh, Calum; Colonese, Juan; D'Angelo, Claudia; Francesco, Dottori; Neal, Jeffrey; Prudhomme;
  Christe; Salamon, Peter (2024): Modelled flood inundation for different return period scenarios at the global scale.
  European Commission, Joint Research Centre (JRC).
- Area boundaries: Natural Earth 1:10m admin-1 5.1.1 (public domain) or geoBoundaries gbOpen, whose licence differs by
  country and is named in each row's `quality_flags`.
- Read on 27 November 2026.

## Notice and licence

Source: (c) European Union, 1995-2026, JRC global river flood hazard maps v2.1.2; GHSL R2023A, ODbL 1.0 (share-alike);
weights CC BY 4.0. Contains information from the JRC global river flood hazard maps v2.1.2, which is made available here
under the [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/). Changes: shares of residents and built-up surface in modelled flood
areas, by administrative area.

This derived database is made available under the ODbL 1.0 ([text](../LICENSE)).

## File

`jrc_river_flood_exposure.csv`: 30,288 rows, 21 columns. 25,860 rows are for first-level areas (`state`) and
4,428 for second-level districts (`county`) in BE, BF, DO, ES, GN, GW, ID, IE, IQ, IT, LK, MW and RS.
Two measures, `jrc_flood_resident_share` and `jrc_flood_built_share`, each for three return periods (1 in 10, 100 and 500
years) and two depths (any depth, 1 metre or more). Values are percent (`PERCENT`), 0 to 100.

| Column | Meaning |
|---|---|
| `provider`, `source_id`, `dataset_id` | Source and series identifiers as Whiteboxx stores them |
| `geo_code`, `geo_level`, `geo_label` | The place, its level and its label |
| `time_period`, `release_period` | The period or edition of the row |
| `metric_id`, `metric_label`, `value_numeric`, `value_text`, `unit` | The measure and its value |
| `dimension_codes`, `dimension_labels` | JSON: the groups the value is for |
| `quality_flags`, `suppression_flags` | JSON: notes on how the value was made, and what is withheld. `{}` means none |
| `source_url`, `retrieved_at` | The publisher's page, and when Whiteboxx read it (UTC) |
| `license_ref`, `raw_row_hash` | The licence text stored with the row, and the row's checksum |

Whiteboxx's internal columns (`tenant_id`, `gateway_id`, `table_id`, `query_hash`, the partition number) are not in the file; they hold no data about the subject.

## Changes made

- Each 3 arc-second flood map is read with its permanent water bodies and the maps' spurious depths left out. A cell
  counts as exposed where the modelled flood reaches the depth.
- GHSL 2020 residents and built-up surface of the exposed cells are summed for each administrative area and divided by
  the area's total. The result is a share, in percent.
- The table holds one value for each area, measure, return period and depth: no raster cell and no building.

## Limits

- These are modelled estimates, not observed floods. Coastal and surface-water (rain) floods are not included.
- Boundaries come from two sources, matched by ISO 3166-2 code or by name; the match used is in `quality_flags`.
- A value is exposure at epoch 2020, not today's or tomorrow's.
- The publisher's files are the authoritative record.
