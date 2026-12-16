# Overture Transportation market assignments

Whiteboxx offers its worldwide market-assignment derivative of Overture Transportation edition 2026-11-18.0 under the [Open Database License 1.0](../../../LICENSE). The [machine-readable offer](offer.json) provides the ODbL §4.6(b) method and additional inputs.

**© OpenStreetMap contributors, Overture Maps Foundation.** Transportation includes data from TomTom. Retain the publisher’s [attribution and source notices](https://docs.overturemaps.org/attribution/).

Start with the [base projection](../README.md). This derivative adds geographic selectors and scope outcomes from the same-edition Overture Divisions boundaries. It retains every base record, including features outside land, partly covered, crossing multiple areas, or touching retained dispute lines. The projection preserves Overture’s synthetic geographic codes as supplied.

The [reconciliation](market-reconciliation.json) records counts for every status and assigned publisher code. The base includes 354,631,439 segments and 425,897,510 connectors.

## Reproduction and release checks

1. Obtain the exact publisher parts listed in `../transportation-inputs.json`.
   The publisher's worldwide archive is approximately 97.8 GB compressed.
2. Run `python ../recipe/publisher_projection.py ../transportation-inputs.json MEMBER PART INPUT OUTPUT`
   once per Parquet file. Use Python 3.12 or later, DuckDB 1.5.0 and HTTPX.
   The converter rejects an input whose size or SHA-256 differs from the offer.
   The public projection uses publisher URLs as archive locators. Its
   `artifact_generation` value is a public-recipe sentinel. Whiteboxx's internal
   generation pointers and table names are storage controls.
3. On a machine with room for the publisher data, run
   `python recipe/boundary_reference.py boundary-inputs.json boundaries`.
   It extracts the same-edition country and dependency areas and the disputed
   or political-perspective lines. It rejects any mismatch in an input's URL,
   size, checksum, or retained row count.
4. Load the two projected Transportation members and the two extracted
   Divisions members to BigQuery tables. Partition Transportation by the integer
   range 0 through 1023 of `selector_id_bucket`, with interval 1.
5. Run `python recipe/split_russia_boundary.py boundaries/division_area.parquet
   russian_components.ndjson`. Verify the output checksum and ordered geometry
   checksum in `boundary-preparation.json`. Load the NDJSON as a
   separate boundary table. Set the `geometry` column type to BYTES.
6. Generate and run the reference preparation SQL.

   ```sh
   python recipe/reproduce_market.py prepare boundary-preparation.json \
     YOUR_PROJECT.YOUR_DATASET.division_area \
     YOUR_PROJECT.YOUR_DATASET.division_boundary \
     YOUR_PROJECT.YOUR_DATASET.russian_components \
     YOUR_PROJECT.YOUR_DATASET.prepared_land \
     YOUR_PROJECT.YOUR_DATASET.prepared_disputes \
     YOUR_PROJECT.YOUR_DATASET.country_geography > prepare.sql
   ```

7. Generate a query for each disjoint slice of both members. The example
   selects buckets 0 through 7. Repeat with consecutive bounds through 1024
   and store the union of the results for each member.

   ```sh
   python recipe/reproduce_market.py project YOUR_PROJECT.YOUR_DATASET.segments \
     YOUR_PROJECT.YOUR_DATASET.country_geography \
     YOUR_PROJECT.YOUR_DATASET.prepared_disputes 0 8 > segments-0000.sql
   ```

8. Reconcile the row counts against the input manifests. Verify that each
   assigned feature has one market and that each unassigned feature remains
   accounted for in the output.
