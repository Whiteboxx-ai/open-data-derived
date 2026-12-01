# Brazil: companies filing annual financial statements (CVM)

How many companies filed annual financial statements (DFP) with Brazil's securities regulator, and how many of those
filings include consolidated statements, by sector, for Brazil and by state, 2010 to 2025.

## Source

- Publisher: Comissão de Valores Mobiliários (CVM), Dados Abertos.
- Datasets: [annual financial statements (DFP)](https://dados.cvm.gov.br/dataset/cia_aberta-doc-dfp), yearly files for
  2010 to 2025, and [company register](https://dados.cvm.gov.br/dataset/cia_aberta-cad).
- Licence stated by the publisher: "Licença Aberta para Bases de Dados (ODbL) do Open Data Commons".
- Edition: files read 1 December 2026. The register used here is an earlier copy of that day than the one in
  [`br_cvm_issuers`](../br_cvm_issuers/), which holds one more company.

## Notice and licence

Contains information from CVM Dados Abertos (DFP annual financial statements and company register), which is made
available here under the [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/). Source:
Comissão de Valores Mobiliários (CVM).

This derived database is made available under the ODbL 1.0 ([text](../LICENSE)). The individual contents remain under
the publisher's terms.

## File

`br_cvm_dfp_filer_counts.csv`: 8,184 rows, Brazil and 24 states.

| Column | Meaning |
|---|---|
| `dataset_id` | `br_cvm_dfp_filers` |
| `geo_level` | `country` or `state` |
| `geo_code` | `BR`, or `BR-` and the 2-digit IBGE state code |
| `geo_label` | Name of the place |
| `time_period` | Year of the filing's reference date |
| `metric_id`, `metric_label` | Companies that filed, or companies whose filing includes consolidated statements |
| `value_numeric` | Number of companies |
| `unit` | `companies` |
| `sector` | The register's sector, in Portuguese, `Sector not stated`, or the total `All sectors` |
| `release_period` | The year counted |
| `retrieved_at` | Date the data was read |
| `source_url` | The dataset page |

## Changes made

- A company counts once for a year when the year's filing index holds a filing with a reference date in that year,
  whatever its version.
- A company counts as consolidated when its latest filing for a reference date of the year holds a consolidated balance
  sheet.
- Sector and head-office state are the register's values on the day it was read, applied to every year. State letters are
  turned into IBGE state codes.

## Limits

- Parent companies and subsidiaries each file, so these are filers, not corporate groups.
- A company with no state, an address abroad or no register entry counts for Brazil only.
- A year is shown from 1 May of the following year, so 2026 is not counted.
- No filer's head office was in Acre, Amapá or Rondônia in any year, so they have no row.
- The head-office state is not where a company operates or sells.
