# Brazil: annual financial statement lines (CVM)

One row for each account of the latest version of each annual financial statement filing (DFP): balance sheet, income
statement and cash flow, consolidated and individual, with the year's value and the comparative value the same filing
presents. 2010 to 2026.

## Source

- Publisher: Comissão de Valores Mobiliários (CVM), Dados Abertos.
- Dataset: [annual financial statements (DFP)](https://dados.cvm.gov.br/dataset/cia_aberta-doc-dfp), yearly files for
  2010 to 2026.
- Licence stated by the publisher: "Licença Aberta para Bases de Dados (ODbL) do Open Data Commons".
- Edition: files read 1 December 2026. Column meanings follow CVM's data dictionary.

## Notice and licence

Contains information from CVM Dados Abertos (DFP annual financial statements and company register), which is made
available here under the [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/). Source:
Comissão de Valores Mobiliários (CVM).

This adapted database is made available under the ODbL 1.0 ([text](../LICENSE)). The individual contents remain under
the publisher's terms.

## Files

One file for each fiscal year, 4,302,745 rows in all.

| File | Rows |
|---|---:|
| `br_cvm_dfp_statements_2010.csv.gz` | 242,516 |
| `br_cvm_dfp_statements_2011.csv.gz` | 249,420 |
| `br_cvm_dfp_statements_2012.csv.gz` | 245,324 |
| `br_cvm_dfp_statements_2013.csv.gz` | 243,341 |
| `br_cvm_dfp_statements_2014.csv.gz` | 244,254 |
| `br_cvm_dfp_statements_2015.csv.gz` | 240,973 |
| `br_cvm_dfp_statements_2016.csv.gz` | 241,332 |
| `br_cvm_dfp_statements_2017.csv.gz` | 243,541 |
| `br_cvm_dfp_statements_2018.csv.gz` | 242,173 |
| `br_cvm_dfp_statements_2019.csv.gz` | 265,044 |
| `br_cvm_dfp_statements_2020.csv.gz` | 297,598 |
| `br_cvm_dfp_statements_2021.csv.gz` | 313,623 |
| `br_cvm_dfp_statements_2022.csv.gz` | 310,783 |
| `br_cvm_dfp_statements_2023.csv.gz` | 312,333 |
| `br_cvm_dfp_statements_2024.csv.gz` | 309,706 |
| `br_cvm_dfp_statements_2025.csv.gz` | 295,856 |
| `br_cvm_dfp_statements_2026.csv.gz` | 4,928 |

2026 holds the few filings received so far.

## Columns

| Column | Meaning |
|---|---|
| `record_key` | Key of this table: CVM code, reference date, scope, statement file and account code, with a number added when one code carries a second description |
| `cnpj` | Company tax registry number, 14 characters |
| `cvm_code` | CVM's company code |
| `company_name` | Company name, as the statement file writes it |
| `fiscal_year`, `reference_date` | Year and date the filing refers to |
| `filing_id`, `filing_version` | CVM's document number and version |
| `statement` | `balance_sheet_assets`, `balance_sheet_liabilities_and_equity`, `income_statement` or `cash_flow` |
| `statement_title` | CVM's title of the statement group, in Portuguese |
| `statement_scope` | `consolidated` or `individual` |
| `cash_flow_method` | `direct` or `indirect`, for cash flow rows |
| `account_code`, `account_name` | Account code and description, as filed. A code means something only with its description |
| `fixed_account` | `yes` or `no`: whether CVM marks the account as fixed |
| `period_start`, `period_end` | Period of the year's value |
| `value`, `value_as_filed` | The year's value in reais (reais per share for earnings per share), and the number as filed |
| `prior_period_start`, `prior_period_end` | Period of the comparative value |
| `prior_value`, `prior_value_as_filed` | The year before as this filing presents it, in reais and as filed |
| `unit` | `BRL` or `BRL per share` |
| `filed_scale` | `thousands` or `units`: the scale of the filed number |
| `document_url` | CVM's link to the filed document |
| `country_codes` | `BR` |

## Changes made

- Values are multiplied by the filed scale into reais. Earnings per share (account 3.99 and below) are left per share,
  whatever the file's scale says.
- The year's value and the comparative of the same filing are one row for each account. The filed number is kept beside
  each value.
- Only the latest version of a filing is included: the highest version number, then the latest receipt, then the highest
  document number.
- A filing that gives one account two different values is left out whole (14 filings). An exact repeat is read once.
- `record_key` and `country_codes` are added.

## Limits

- Earlier versions' values are not in CVM's open files, so they are not here.
- A comparative value may differ from what the earlier year's filing said.
- Banks and insurers use some account codes under other descriptions: read the code with its description.
- Not included: quarterly statements, changes in equity, comprehensive income, value added, share capital, auditor
  opinions and directors' statements.
- Parent companies and subsidiaries each file: adding companies up counts some amounts twice.
