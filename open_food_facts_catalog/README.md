# Open Food Facts: products by country, Nutri-Score and NOVA group

How many food and drink products Open Food Facts lists for each of 39 countries, in total, by Nutri-Score grade (A to
E) and by NOVA processing group (1 to 4), from the November 2026 export.

## Source

- Publisher: [Open Food Facts](https://world.openfoodfacts.org/data), made by its contributors.
- File: the nightly [product export](https://openfoodfacts-ds.s3.eu-west-3.amazonaws.com/en.openfoodfacts.org.products.csv.gz)
  (`en.openfoodfacts.org.products.csv.gz`).
- Licence stated by the publisher: the database is under the Open Database License (ODbL) 1.0 and its contents under the
  Database Contents License (DbCL) 1.0. Product images are under another licence and are not used here.
  ([Terms](https://world.openfoodfacts.org/terms-of-use))
- Edition: the export of 16 November 2026 (4,916,182 products), read on 17 November 2026.

## Notice and licence

Contains information from Open Food Facts, which is made available here under the
[Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/). Individual contents of the database are
under the [Database Contents License (DbCL)](https://opendatacommons.org/licenses/dbcl/1-0/). Source: Open Food Facts
contributors.

This derived database is made available under the ODbL 1.0 ([text](../LICENSE)).

## File

`open_food_facts_catalog.csv`: 390 rows, 39 countries with 10 rows each.

| Column | Meaning |
|---|---|
| `dataset_id` | `openfoodfacts_products_2026` |
| `geo_level` | `country` |
| `geo_code`, `geo_label` | ISO 3166-1 country code. The label is the same code |
| `time_period`, `release_period` | `2026`, the year of the export |
| `metric_id`, `metric_label` | Products in total, products by Nutri-Score, or products by NOVA group |
| `value_numeric` | Number of products |
| `unit` | `COUNT` |
| `dimension_codes`, `dimension_labels` | JSON. `measure` is `total`, `nutriscore` or `nova_group`, with the grade (`A` to `E`) or the group (`1` to `4`) |
| `retrieved_at` | When the export was read, in UTC |
| `source_url` | The publisher's data page |

Countries: AR, AT, AU, BE, BR, CA, CH, CL, CN, CO, DE, DK, ES, FI, FR, GB, ID, IE, IN, IT, JP, KR, MA, MX, MY, NL, NO,
NZ, PH, PL, PT, RO, SE, SG, TH, TN, TR, US, ZA.

## Changes made

- Each product in the export lists the countries it is sold in. A product counts once for each country it lists, in the
  total and in its own Nutri-Score grade and NOVA group.
- A product with no Nutri-Score grade, or with no NOVA group, is not counted in that breakdown. It is still in the total.
- A count of zero has no row.
- The table holds counts only: no row about one product, no barcode, name, brand, label text or image, and no
  contributor.

## Limits

- A product sold in several countries is counted in each one, so the countries' counts add up to more than the number of
  products. Do not add them.
- Open Food Facts is a catalogue that contributors fill in, not a census of what is sold. Coverage differs a lot by
  country, and counts grow as contributors add products.
- The counts say how many products have a grade or group, not how many are sold or bought.
- Whiteboxx reads 40 countries. Viet Nam has no row: Open Food Facts names the country `en:vietnam`, and Whiteboxx searched
  for `en:viet-nam`, so no products matched. Whiteboxx is correcting this, and the row will come with a later edition.
- The publisher's export changes every night. Its page is the authoritative record.
