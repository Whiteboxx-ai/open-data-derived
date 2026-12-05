# Dominican Republic: public procurement by month (DGCP)

How many tenders, awards and contracts Dominican public bodies recorded each month from March 2015 to November 2026, and
what they were worth, by UNSPSC segment, main procurement category and procurement method. Whiteboxx counted, summed and
grouped the publisher's contracting records; the table holds counts, sums and medians, and no row about one tender, one
contract or one supplier.

## Source

- Publisher: Dirección General de Contrataciones Públicas (DGCP), Dominican Republic, through the Open Contracting
  Partnership data registry ([publication 22](https://data.open-contracting.org/en/publication/22); the publisher's page is
  <https://www.dgcp.gob.do/datos-abiertos/api/>). OCDS files, one per year, from 2015.
- Licence stated by the registry for this publication, read 5 December 2026: "Publisher's license: Open Data Commons Open
  Database License (ODbL)".
- Edition: files read 5 December 2026. The latest month is November 2026.

## Notice and licence

Contains information from the Dirección General de Contrataciones Públicas (DGCP), Dominican Republic, OCDS dataset, made
available under the Open Database License (ODbL 1.0), via the Open Contracting Partnership data registry. UNSPSC segment
names: AusTender customised UNSPSC codeset (CC BY 3.0 AU). Counted, summed and grouped by Whiteboxx.

This derived database is made available under the ODbL 1.0 ([text](../LICENSE)). The individual contents remain under the
publisher's terms.

## File

`do_dgcp_procurement.csv.gz`: 48,015 rows, all for the Dominican Republic as a whole (`geo_level` is `country`). The file is the
table Whiteboxx stores, unchanged. Its row count equals the stored table's; the values were not compared.

| Column | Meaning |
|---|---|
| `provider`, `source_id`, `dataset_id` | `do_dgcp`, `do_dgcp_procurement`, and `do_dgcp_by_class` (by UNSPSC segment) or `do_dgcp_by_kind` (by main category and method) |
| `geo_code`, `geo_level`, `geo_label` | `DO`, `country`, Dominican Republic |
| `time_period` | Month, `YYYY-MM` |
| `metric_id`, `metric_label` | Tenders published, estimated value of tenders, median estimated value of a tender, awards made, contracts signed, value of contracts, median value of a contract |
| `value_numeric`, `unit` | The number; `tenders`, `awards`, `contracts` or `DOP` |
| `dimension_codes`, `dimension_labels` | JSON with the UNSPSC segment, or the main category and procurement method (`All ...` is the total) |
| `quality_flags` | JSON: the currency, and for a value the number of notices that carry an amount |
| `source_url`, `retrieved_at`, `release_period` | The registry page; the day the files were read |
| `license_ref` | The notice above |
| `tenant_id`, `gateway_id`, `table_id`, `value_text`, `suppression_flags`, `raw_row_hash`, `query_hash` | Whiteboxx's own storage fields; empty or internal |

## Changes made

- A tender, award or contract counts in the month of its own date; a contract with no signing date counts in the month its
  contract period starts.
- Values are summed in Dominican pesos (DOP); a medians row is the middle value of the same notices. A notice in another
  currency is counted without a value.
- Segments are the first two digits of the UNSPSC code, named with the AusTender UNSPSC code set.

## Limits

- An award carries no value in the data read, so values are those of contracts.
- 533,202 awards had no amount above zero, 49,983 cancelled contracts, 32,949 cancelled or unsuccessful awards and 32,510
  contracts with no usable date were not counted.
- Medians and sums are not additive across rows; do not add them over months, segments or methods.
- The publisher's buyer records name no region or locality, so there is no finer place than the country.
