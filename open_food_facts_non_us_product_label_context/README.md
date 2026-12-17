# Open Food Facts: product label shares for six countries, monthly

For Germany, Spain, France, the United Kingdom, Italy and the United States: the number of products Open Food Facts lists
and the share of them that are Nutri-Score A, Nutri-Score E, NOVA group 4 (ultra-processed) and organic, for September,
October and November 2026.

## Source

- Publisher: [Open Food Facts](https://world.openfoodfacts.org/data), made by its contributors.
- File: the nightly [product export](https://openfoodfacts-ds.s3.eu-west-3.amazonaws.com/en.openfoodfacts.org.products.csv.gz)
  (`en.openfoodfacts.org.products.csv.gz`).
- Licence stated by the publisher: the database is under the Open Database License (ODbL) 1.0 and its contents under the
  Database Contents License (DbCL) 1.0. Product images are under another licence and are not used here.
  ([Terms](https://world.openfoodfacts.org/terms-of-use))
- Editions, each the export of its month:
  - September 2026: read 20 September 2026. The export's own date was not recorded.
  - October 2026: export of 17 October 2026 (4,535,553 products), read 17 October 2026.
  - November 2026: export of 16 November 2026 (4,916,182 products), read 17 November 2026.

## Notice and licence

Contains information from Open Food Facts, which is made available here under the
[Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/). Individual contents of the database are
under the [Database Contents License (DbCL)](https://opendatacommons.org/licenses/dbcl/1-0/). Source: Open Food Facts
contributors.

This derived database is made available under the ODbL 1.0 ([text](../LICENSE)).

## File

`open_food_facts_non_us_product_label_context.csv`: 90 rows, 6 countries, 5 measures and 3 months.

| Column | Meaning |
|---|---|
| `dataset_id` | `off_global_products` |
| `geo_level` | `country` |
| `geo_code`, `geo_label` | ISO 3166-1 country code and the country's name |
| `time_period`, `release_period` | Month of the export, `YYYY-MM` |
| `metric_id`, `metric_label` | The measure: products listed, or the share that is Nutri-Score A, Nutri-Score E, NOVA group 4 or organic |
| `value_numeric` | A number of products, or a percentage |
| `unit` | `COUNT` or `PERCENT` |
| `dimension_codes`, `dimension_labels` | JSON. The product category, always all food and beverages |
| `retrieved_at` | When the export was read, in UTC |
| `source_url` | The publisher's export file |

## Changes made

- A product counts once for each country it lists. Its count is the number of products that list the country.
- The Nutri-Score A and E shares are taken over the products that have a Nutri-Score grade. The NOVA group 4 share is
  taken over the products that have a NOVA group.
- The organic share is taken over all products listed, and counts a product when its labels include `en:organic`.
- A share has no row when no product in the country has a grade or group.
- The table holds counts and shares only: no row about one product, no barcode, name, brand, label text or image, and no
  contributor.

## Limits

- A product sold in several countries is counted in each one.
- Open Food Facts is a catalogue that contributors fill in, not a census of what is sold. Coverage differs a lot by
  country, and a share describes the listed products, not what people buy.
- Shares are stored with many decimals, as computed. Round them when you show them.
- A month's rows are the export read that month. A later export of the same month is not added.
- The publisher's export changes every night. Its page is the authoritative record.
