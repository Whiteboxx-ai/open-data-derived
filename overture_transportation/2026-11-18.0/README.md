# Overture Transportation base projection

Whiteboxx offers its worldwide base projection of Overture Maps Foundation Transportation edition
2026-11-18.0, schema 2.0.0, under the [Open Database License 1.0](../../LICENSE).
It contains 354,631,439 segments and 425,897,510 connectors.

**© OpenStreetMap contributors, Overture Maps Foundation.** Transportation includes data from TomTom.
Keep the [publisher's notices](https://docs.overturemaps.org/attribution/#transportation) and the feature-level source and licence fields.

The [machine-readable offer](offer.json) uses ODbL §4.6(b). It gives the method for
reproducing the base projection and the complete list of inputs. The offer and upstream files
are freely downloadable. This edition covers the base projection. Market assignment and cross-source links
are outside this edition's scope.

## Reproduce the base projection

1. Install Python 3.12 or later and the packages in [requirements.txt](requirements.txt).
2. For each of the 160 files in [transportation-inputs.json](transportation-inputs.json), download the
   publisher Parquet from its exact URL. The files total about 97.8 GB compressed.
3. Run `python recipe/publisher_projection.py transportation-inputs.json MEMBER PART INPUT OUTPUT`
   once per file. Use the manifest's member name and file ID for `MEMBER` and `PART`. The converter
   checks the input byte size, SHA-256 and row count before writing a Parquet file to `OUTPUT`.
4. Compare member row counts and ID uniqueness with [base-projection-reconciliation.json](base-projection-reconciliation.json).

The projection retains native IDs, versions, source fields, original WKB as hexadecimal,
file URLs and zero-based row positions. It adds edition, source and licence metadata, record hashes,
ID buckets and a segment connector-position check. The public recipe records the publisher URL as
the archive locator and `1` as the generation in its output. Those columns point to archived
objects in Whiteboxx's internal copy.
