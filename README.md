# Open data derived

These are the tables that [Whiteboxx](https://whiteboxx.ai) derives from publishers' open databases for its
product. Each publisher releases its database under the Open Database License (ODbL), which asks that a database derived
from it and used publicly be offered under the same licence. This repository provides the derived tables and reproduction offers.

Whiteboxx is not affiliated with these publishers, and they do not endorse these tables. The publishers' own files remain
the authoritative record.

## Tables

| Folder | What it holds | Rows | Publisher | Edition |
|---|---|---:|---|---|
| [`br_aneel_distributed_generation`](br_aneel_distributed_generation/) | Brazil: installations and installed capacity of distributed generation, mostly rooftop solar, by municipality, state and country, by technology and consumer class | 927,862 | ANEEL | file generated 30 November 2026 |
| [`br_cvm_dfp_filer_counts`](br_cvm_dfp_filer_counts/) | Brazil: companies that filed annual financial statements, by state and sector, 2010 to 2025 | 8,184 | CVM | read 1 December 2026 |
| [`br_cvm_issuers`](br_cvm_issuers/) | Brazil: companies in the securities regulator's register, and every version of their annual filings from 2010 | 2,571 companies and 14,018 filings | CVM | read 1 December 2026 |
| [`br_cvm_dfp_statements`](br_cvm_dfp_statements/) | Brazil: balance sheet, income statement and cash flow lines of the latest version of each annual filing, 2010 to 2026 | 4,302,745 | CVM | read 1 December 2026 |
| [`openholidays_calendar`](openholidays_calendar/) | Public and school holidays of 36 countries and their areas, 2019 to 2027 | 16,603 | OpenHolidays API | read 28 November 2026 |
| [`do_dgcp_procurement`](do_dgcp_procurement/) | Dominican Republic: tenders, awards and contracts recorded by public bodies each month, 2015 to 2026, and their values, by UNSPSC segment, main category and procurement method | 48,015 | DGCP, via the Open Contracting Partnership | files read 5 December 2026 |
| [`id_icw_procurement`](id_icw_procurement/) | Indonesia: tenders and awards recorded by public bodies each month, 2014 to 2025, and the awards' values, by main category and procurement method, for the country, provinces and regencies | 244,552 | Indonesia Corruption Watch, via the Open Contracting Partnership | files read 5 December 2026 |
| [`stack_overflow_developer_survey`](stack_overflow_developer_survey/) | Reported AI tool use among surveyed respondents by country and role, and the worldwide results | 1,350 | Stack Exchange, Inc. | 2026 Developer Survey |
| [`open_food_facts_catalog`](open_food_facts_catalog/) | Products listed for 40 countries, in total and by Nutri-Score grade and NOVA processing group | 400 | Open Food Facts | export of 18 December 2026 |
| [`open_food_facts_non_us_product_label_context`](open_food_facts_non_us_product_label_context/) | Germany, Spain, France, the United Kingdom, Italy and the United States: products listed and the shares that are Nutri-Score A, Nutri-Score E, NOVA group 4 and organic, September to November 2026 | 90 | Open Food Facts | exports of September, October and November 2026 |
| [`jrc_river_flood_exposure`](jrc_river_flood_exposure/) | Share of residents and of built-up surface in 2,524 regions and districts where a modelled river flood reaches a depth, for floods expected once in 10, 100 and 500 years | 30,288 | European Commission, Joint Research Centre | flood hazard maps v2.1.2 with GHSL R2023A 2020, read 27 November 2026 |
| [`global_transitland_gtfs_access`](global_transitland_gtfs_access/) | Routes, stops and route types of public transport feeds licensed under the ODbL, by country, one series for each feed | 1,603 | Feed publishers, via the Transitland Atlas | editions of August, October and November 2026 |
| [`fr_mobility_access`](fr_mobility_access/) | France: routes, stops and service of public transport feeds licensed under the ODbL, one series for each feed | 1,026 | Feed publishers, via the Transitland Atlas | editions of August, October and December 2026 |

Each folder has a note that gives the table's source, columns, changes made and limits.

## Machine-readable reproduction offers

- [Overture Transportation base projection, 2026-11-18.0](overture_transportation/2026-11-18.0/).
  The [offer](overture_transportation/2026-11-18.0/offer.json) includes the pinned worldwide inputs
  and the method to reproduce Whiteboxx's segments and connectors.
- [Overture Transportation market assignment, 2026-11-18.0](overture_transportation/2026-11-18.0/market_assignment/).
  The [offer](overture_transportation/2026-11-18.0/market_assignment/offer.json) includes the additional boundaries,
  reproduction code and reconciliation for the worldwide geographic projection.

## Licence

Each table in this repository is made available under the **Open Database License (ODbL) 1.0**. The full text is in
[`LICENSE`](LICENSE) and at <https://opendatacommons.org/licenses/odbl/1-0/>.

The ODbL covers the database. The individual contents of each table remain under the terms of their publisher, linked in
the table's note.

In short, and the licence text governs: you may copy, use and adapt these tables, commercially too. Keep the notice of
each table you use. If you publicly use a database you adapted from one of them, offer it under the ODbL. The tables come
without warranty (section 7 of the licence).

## Notices to keep

- ANEEL: Contains information from [ANEEL, Relação de empreendimentos de Mini e Micro Geração
  Distribuída](https://dadosabertos.aneel.gov.br/dataset/relacao-de-empreendimentos-de-geracao-distribuida), which is
  made available here under the [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/).
- CVM: Contains information from [CVM Dados Abertos](https://dados.cvm.gov.br/) (DFP annual financial statements and
  company register), which is made available here under the
  [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/). Source: Comissão de Valores
  Mobiliários (CVM).
- OpenHolidays: Contains information from the [OpenHolidays API](https://www.openholidaysapi.org/en/)
  (openholidaysapi.org), which is made available here under the
  [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/).
- DGCP: Contains information from the Dirección General de Contrataciones Públicas (DGCP), Dominican Republic, OCDS dataset,
  which is made available here under the [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/),
  via the Open Contracting Partnership data registry. UNSPSC segment names: AusTender customised UNSPSC codeset (CC BY 3.0 AU).
- Indonesia Corruption Watch: Contains information from the Indonesia Corruption Watch (ICW) OCDS dataset, which is made
  available here under the [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/), via the Open
  Contracting Partnership data registry. Provinces and regencies: OCHA Common Operational Dataset administrative boundaries
  for Indonesia (CC BY-IGO).
- Stack Exchange, Inc. (2026): Contains information from the [Stack Overflow Developer Survey](https://survey.stackoverflow.co/2026/), made available under the [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/). Publisher cell contents are under the [Database Contents License (DbCL) 1.0](https://opendatacommons.org/licenses/dbcl/1-0/).
- Open Food Facts: Contains information from [Open Food Facts](https://world.openfoodfacts.org/data), which is made available here under the [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/). Individual contents of the database are under the [Database Contents License (DbCL)](https://opendatacommons.org/licenses/dbcl/1-0/). Source: Open Food Facts contributors.
- Joint Research Centre: Source: (c) European Union, 1995-2026, JRC global river flood hazard maps v2.1.2; GHSL R2023A, ODbL 1.0 (share-alike); weights CC BY 4.0. Contains information from the [JRC global river flood hazard maps](https://jeodpp.jrc.ec.europa.eu/ftp/jrc-opendata/CEMS-GLOFAS/flood_hazard/), which is made available here under the [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/).
- Transitland Atlas feeds: Contains information from the feeds named in each row's `license_ref`, listed in the [Transitland Atlas](https://github.com/transitland/transitland-atlas), which is made available here under the [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/). Credit each feed's publisher as given in the row's `license_ref`; Transitland Atlas.
- Overture Maps: © OpenStreetMap contributors, Overture Maps Foundation. Contains information from the [Overture Maps Foundation places data](https://docs.overturemaps.org/attribution/), which is made available here under the [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/). Keep the per-source attribution listed on Overture's page.

## Changes made, in brief

- **ANEEL:** installations are counted and their installed capacity summed by place, technology and consumer class. The
  table holds counts and sums: no row about one installation and nothing about holders.
- **CVM:** statement values are converted into reais, register rows of one company are merged, officer, contact,
  address and auditor columns are dropped, and counts of filing companies are computed.
- **OpenHolidays:** each holiday becomes one row for each area it applies to, areas are coded in ISO 3166, and the
  holiday's length in days is computed.
- **DGCP and Indonesia Corruption Watch:** contracting records are counted, and their values summed and medianed, by month,
  category, method and place. The tables hold counts, sums and medians: no row about one tender, award, contract or supplier.
- **Stack Overflow Developer Survey:** answers to one multi-select question are tabulated by country and reported role. The table contains group counts, sample sizes and percentages for cohorts with at least 20 answers.
- **Open Food Facts:** products are counted for each country they list, in total and by Nutri-Score grade and NOVA group, and, for six countries each month, the shares of products that are Nutri-Score A, Nutri-Score E, NOVA group 4 or organic are computed. The tables hold counts and shares only: no row about one product, no image and no contributor.
- **JRC river floods:** each modelled river flood map is combined with GHSL residents and built-up surface, and the share of each area's residents and built-up surface where a flood reaches a depth is computed. The table holds shares by area, return period and depth: no raster cell and no building.
- **Transitland feeds and France mobility access:** each public transport feed's routes, stops and route types are counted by country, one series for each feed, and only feeds licensed under the ODbL are published. The tables hold counts only: no timetable, trip or passenger.
- **Overture Maps places:** places are put in 14 categories by a crosswalk of Overture's taxonomy and counted at the country, with each category's share, the total and the entropy of the mix. The four country tables hold counts and shares only: no place name, address or location. The offer for the aggregate uploads no row.

## Files

CSV in UTF-8 with a header row, comma-separated, with fields quoted where needed. Files ending in `.gz` are compressed
with gzip. An empty cell means the value is not published or does not apply. Several columns are codes with leading zeros:
import them as text. `SHA256SUMS` holds a checksum of each data file.

## Editions and corrections

Each table is the edition named above. A publisher may have changed its data since. To report an error, open an issue in
this repository.
