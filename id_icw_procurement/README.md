# Indonesia: public procurement by month (Indonesia Corruption Watch)

How many tenders and awards Indonesian public bodies recorded each month from January 2014 to July 2025, and what the
awards were worth, by main category and procurement method, for Indonesia, each province and each regency or city.
Whiteboxx counted, summed and grouped the publisher's contracting records; the table holds counts, sums and medians, and no
row about one tender, one award or one supplier.

## Source

- Publisher: Indonesia Corruption Watch (ICW), from the LPSE procurement portals, through the Open Contracting Partnership
  data registry ([publication 101](https://data.open-contracting.org/en/publication/101); the publisher's page is
  <https://v3.opentender.net/#/ocds>). OCDS files, one per year, from 2014.
- Licence stated by the registry for this publication, read 5 December 2026: "Publisher's license: Open Data Commons Open
  Database License (ODbL)".
- Edition: files read 5 December 2026. The data end in 2024, and the 2025 file holds one release.

## Notice and licence

Contains information from the Indonesia Corruption Watch (ICW) OCDS dataset, made available under the Open Database License
(ODbL 1.0), via the Open Contracting Partnership data registry. Provinces and regencies: OCHA Common Operational Dataset
administrative boundaries for Indonesia (CC BY-IGO). Counted, summed and grouped by Whiteboxx.

This derived database is made available under the ODbL 1.0 ([text](../LICENSE)). The individual contents remain under the
publisher's terms.

## File

`id_icw_procurement.csv.gz`: 244,552 rows: Indonesia (3,810), 34 provinces (105,138) and 479 regencies and cities (135,604).
The file is the table Whiteboxx stores, unchanged. Its row count equals the stored table's; the values were not compared.

| Column | Meaning |
|---|---|
| `provider`, `source_id`, `dataset_id` | `id_icw`, `id_icw_procurement`, `id_icw_by_kind` |
| `geo_code`, `geo_level`, `geo_label` | Place code, `country`, `state` (province) or `county` (regency or city), and its name |
| `time_period` | Month, `YYYY-MM` |
| `metric_id`, `metric_label` | Tenders published, awards made, value of awards, median value of an award |
| `value_numeric`, `unit` | The number; `tenders`, `awards` or `IDR` |
| `dimension_codes`, `dimension_labels` | JSON with the main category and procurement method (`All ...` is the total) |
| `quality_flags` | JSON: the currency and the codes of the parent places (`parents`) |
| `source_url`, `retrieved_at`, `release_period` | The registry page; the day the files were read |
| `license_ref` | The notice above |
| `tenant_id`, `gateway_id`, `table_id`, `value_text`, `suppression_flags`, `raw_row_hash`, `query_hash` | Whiteboxx's own storage fields; empty or internal |

## Changes made

- A tender or award counts in the month of its date, at the buyer's province and regency or city, matched by name to the
  OCHA administrative boundaries. A buyer with no usable name, or whose name does not match one unit, counts at the
  coarser place.
- Values are summed in Indonesian rupiah (IDR); a median row is the middle value of the same awards.

## Limits

- Tenders state no amount in the files read, so tenders have counts and no value.
- 210,925 processes had a buyer with no name and 203,635 a buyer name that says no province, regency or city; they count at
  the country or the province. 14,116 regency names matched no unit.
- Items carry a free-text description and no code, so there is no category cut.
- Medians and sums are not additive across rows; do not add them over months, places or categories.
