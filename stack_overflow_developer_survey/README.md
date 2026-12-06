# Stack Overflow Developer Survey, 2026

Contains information from Stack Exchange, Inc., [Stack Overflow Developer Survey 2026](https://survey.stackoverflow.co/2026/).
This derived database is available under the [Open Database License (ODbL) 1.0](https://opendatacommons.org/licenses/odbl/1-0/).
The publisher's individual cell contents are available under the [Database Contents License (DbCL) 1.0](https://opendatacommons.org/licenses/dbcl/1-0/).
[Publisher licence and attribution notice](https://github.com/StackExchange/Survey#license-and-data-attribution).

The [2026 public CSV](https://github.com/StackExchange/Survey/blob/9dd5c163b7ec09ce5503f711c37a99dbd80ff3c7/packages/archive/2026/survey_results_public.csv)
was read on 6 December 2026. Its SHA-256 is `ad520b4d5d71f240141e63f0d6f81a3b1898cbdc69efe9ea985496533b15fc2c`.

The gzip CSV contains 1,350 aggregate observations. The published columns were read from Whiteboxx's stored rows and compared against the corresponding normalized file. Its only geography is country and worldwide.

| Column | Meaning |
|---|---|
| `provider`, `source_id`, `dataset_id` | Source and series identifiers |
| `geo_code`, `geo_level`, `geo_label` | ISO country and its label, or `WLD` for all survey respondents |
| `time_period`, `release_period` | Survey year |
| `metric_id`, `metric_label`, `value_numeric`, `unit` | Share of respondents who selected the named option, in percent |
| `dimension_codes`, `dimension_labels` | JSON fields for reported role and the answer to the AI tools question |
| `quality_flags` | JSON with the number who answered the question, the number who selected the option and whether multiple answers were permitted |
| `source_url`, `license_ref`, `raw_row_hash` | Publisher file, licence notice and aggregate observation checksum |

## Changes made and limits

- Tabulates only answers to [the AI tools question](https://survey.stackoverflow.co/2026/ai/data/ai-select), using the number of respondents who answered that question in each group as the denominator.
- Multiple options can be selected. Percentages across choices can sum to more than 100%.
- Country and role come from the public response file. The worldwide results include respondents whose country could not be classified.
- Groups with fewer than 20 respondents who answered the question are omitted. The CSV contains only group observations.
- Respondents chose to take part. The shares describe survey respondents. [Methodology](https://survey.stackoverflow.co/2026/methodology)
