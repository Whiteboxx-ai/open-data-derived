# Brazil: distributed generation by municipality (ANEEL)

Installations and installed capacity of micro and mini distributed generation (consumers' own generation connected to a
distributor's network, mostly rooftop solar), by municipality, state and Brazil. Large power plants are not included.

## Source

- Publisher: Agência Nacional de Energia Elétrica (ANEEL).
- Dataset: [Relação de empreendimentos de Mini e Micro Geração
  Distribuída](https://dadosabertos.aneel.gov.br/dataset/relacao-de-empreendimentos-de-geracao-distribuida), the main
  file and the four technical files by technology.
- Licence stated by the publisher: "Open Data Commons Open Database License (ODbL)".
- Edition: files generated 30 November 2026 (month of reference November 2026), read 1 December 2026. Column meanings
  follow ANEEL's data dictionary, version 2.3 of 17 November 2025, and its technical dictionaries.

## Notice and licence

Contains information from [ANEEL, Relação de empreendimentos de Mini e Micro Geração
Distribuída](https://dadosabertos.aneel.gov.br/dataset/relacao-de-empreendimentos-de-geracao-distribuida), which is
made available here under the [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/).

These counts and sums are a derivative database, made available under the ODbL 1.0 ([text](../LICENSE)). The individual
contents remain under the publisher's terms.

## File

`br_aneel_distributed_generation.csv.gz`: 927,862 rows, 5,567 municipalities, 27 states and Brazil.

| Column | Meaning |
|---|---|
| `dataset_id` | `aneel_gd_registered`: installations in the file, by month of reference. `aneel_gd_connected`: those installations by the year they were connected |
| `geo_level` | `country`, `state` or `municipality` |
| `geo_code` | `BR`, `BR-` and the 2-digit IBGE state code, or `BR-` and the 7-digit IBGE municipality code |
| `geo_label` | Name of the place |
| `time_period` | Month of reference (`2026-11`), or year of connection (2010 to 2026) |
| `metric_id`, `metric_label` | What is measured: a number of installations or installed capacity |
| `value_numeric` | The count or the sum |
| `unit` | `installations` or `kW` (installed power, not energy produced) |
| `gd_technology` | Technology, or `All technologies` |
| `gd_consumer_class` | Consumer class, or `All consumer classes` |
| `year_not_complete` | Filled for the year of connection that is not over: connections to 30 November 2026 |
| `release_period` | Date ANEEL generated the files |
| `retrieved_at` | Date the data was read |
| `source_url` | The dataset page |

Rows for `All technologies` and `All consumer classes` are totals. Do not add them to the rows they total, and do not add
municipalities to their state or states to Brazil.

## Changes made

- Installations are counted and `MdaPotenciaInstaladaKW` summed, for each place, technology and consumer class, with
  totals. Every row is counted or summed from ANEEL's rows.
- The place is the municipality of the consumer unit, by ANEEL's IBGE code. Its credits can be used elsewhere.
- The year of connection is the earliest `DatConexao` of the installation's units in the technical files.
- Technology and consumer class names are given in English with ANEEL's Portuguese or code beside them. `REBR` is shown as
  ANEEL writes it, as no longer name is published.
- Not read into the table: holders' names and tax numbers, postcodes, coordinates, substations, distributor, modality and
  fuel.

## Limits

- Brazil's registered total in this edition is 4,795,072 installations and 55,662,574.16 kW.
- 178 installations with no technical row and 99 connected before 2010 are in the registered totals only.
- An installation that has since been disconnected is not in the file, so connection years are not a complete history.
- ANEEL's data were not updated from 23 September to 13 November 2025 while distributors moved to a new system, and
  entry was slower in the months after.
- Small figures are not suppressed: ANEEL publishes each installation as its own row, and a municipality figure can rest
  on one installation. An installation is not a household.
