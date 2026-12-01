# Brazil: registered companies and their annual filings (CVM)

The companies in the register of Brazil's securities regulator, and every version of every annual financial statement
filing (DFP) in CVM's yearly filing indexes from 2010.

## Source

- Publisher: Comissão de Valores Mobiliários (CVM), Dados Abertos.
- Datasets: [company register](https://dados.cvm.gov.br/dataset/cia_aberta-cad) and
  [annual financial statements (DFP)](https://dados.cvm.gov.br/dataset/cia_aberta-doc-dfp), yearly files for 2010 to
  2026.
- Licence stated by the publisher: "Licença Aberta para Bases de Dados (ODbL) do Open Data Commons".
- Edition: files read 1 December 2026. Column meanings follow CVM's data dictionaries.

## Notice and licence

Contains information from CVM Dados Abertos (DFP annual financial statements and company register), which is made
available here under the [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/). Source:
Comissão de Valores Mobiliários (CVM).

This adapted database is made available under the ODbL 1.0 ([text](../LICENSE)). The individual contents remain under
the publisher's terms.

## Files

`br_cvm_issuers_companies.csv`: 2,571 companies, one row each.

| Column | Meaning |
|---|---|
| `record_key` | Key of this table: `company-` and the CVM code |
| `cvm_code` | CVM's company code, 6 digits |
| `cnpj` | Company tax registry number, 14 characters |
| `company_name`, `trade_name` | Legal name and trading name |
| `registration_status`, `registration_status_since` | Status of the CVM registration and the date it began |
| `registration_date`, `incorporation_date` | Dates of CVM registration and of incorporation |
| `cancellation_date`, `cancellation_reason` | Filled when the registration was cancelled |
| `registration_category`, `issuer_status`, `ownership_control` | As the register states them |
| `sector` | The register's sector |
| `market_types` | Markets listed in the register, joined with `; ` |
| `state_code`, `ibge_state_code`, `state_name`, `municipality_name`, `head_office_country` | Place of the head office |
| `name_search` | Legal and trading name joined, used for search |
| `country_codes` | `BR` |

`br_cvm_issuers_filings.csv`: 14,018 filings, one row for each version.

| Column | Meaning |
|---|---|
| `record_key` | Key of this table: `filing-` and the document number |
| `filing_id` | CVM's document number |
| `cvm_code`, `cnpj`, `company_name` | The company, as the filing index writes it |
| `reference_date`, `fiscal_year` | Date the statements refer to, and its year |
| `version` | Version number of the filing |
| `latest_version` | `yes` for the latest version for that company and reference date |
| `received_date` | Date CVM received it |
| `document_category` | `DFP` |
| `document_url` | CVM's link to the filed document |
| `statements_in_open_data` | Whether this version's lines are in [`br_cvm_dfp_statements`](../br_cvm_dfp_statements/), and if not, why |
| `consolidated_statements` | `yes` or `no`: whether a latest version holds a consolidated balance sheet in CVM's files. Empty when it has no lines there |
| `statement_line_records` | For a latest version, the number of rows it has in the statements table |
| `name_search`, `country_codes` | As above |

## Changes made

- Register rows of one company (one for each market) are merged into one row.
- Columns on responsible officers, addresses, postcodes, telephones, faxes, e-mails and auditors are not read.
- IBGE state codes and state names are added from the register's state letters (IBGE Localidades).
- `latest_version`, `statements_in_open_data`, `consolidated_statements` and `statement_line_records` are worked out
  from CVM's files. The latest version is the highest version number, then the latest receipt, then the highest
  document number.
- `record_key`, `name_search` and `country_codes` are added.

## Limits

- The register is the register on the day it was read: status, sector and head office are that day's, not an earlier
  year's.
- 3,153 filings are superseded versions: CVM's open files hold the lines of the latest version only.
- 14 filings give one account two different values and have no lines here; 2 have no statement line in CVM's files.
- The head-office state and municipality are not where a company operates or sells.
