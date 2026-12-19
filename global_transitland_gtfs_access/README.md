# Transitland GTFS: routes, stops and route types of ODbL-licensed transit feeds, by country

The number of routes, stops and route types of each public transport feed in the Transitland Atlas, as a series for each feed. 1,603 rows from 3 editions, kept only where the feed's licence is the Open Database License (ODbL) 1.0.

## Source

- Publisher: each feed's own publisher, listed in the [Transitland Atlas](https://github.com/transitland/transitland-atlas)
  (Interline Technologies). The Atlas records one licence for each GTFS feed in the feed's DMFR record.
- Licence stated by the publisher: the Atlas has "no single terms page: per-feed licence in each feed's DMFR record". Each
  row keeps its feed's licence, link and the publisher to credit in `license_ref`, for example "ODbL-1.0 | share-alike |
  licence: ... | attribution required: ... | Transitland Atlas feeds/...dmfr.json".
- Editions (each the month it is named for):
  - `transitland_gtfs_2026_08`: 406 rows kept of 17,654; read 23 August 2026
  - `transitland_gtfs_2026_10`: 619 rows kept of 18,920; read 22 October 2026
  - `transitland_gtfs_2026_11`: 578 rows kept of 18,472; read 22 November 2026
- Feeds licensed under the ODbL 1.0: 83 distinct feed records across 3 countries.

## Notice and licence

Contains information from the feeds named in each row's `license_ref` and `dimension_labels.attribution`, listed in the
[Transitland Atlas](https://github.com/transitland/transitland-atlas), which is made available here under the
[Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/). Credit each feed's publisher as given in the row's `license_ref`; Transitland
Atlas.

This derived database is made available under the ODbL 1.0 ([text](../LICENSE)).

## File

`global_transitland_gtfs_access.csv`: 1,603 rows, 21 columns, country level only. Measures: `transit.access.mode_mix_index`, `transit.routes.102.count`, `transit.routes.106.count`, `transit.routes.1100.count`, `transit.routes.200.count`, `transit.routes.204.count`, `transit.routes.712.count`, `transit.routes.713.count`, `transit.routes.715.count`, `transit.routes.aerial_lift.count`, `transit.routes.bus.count`, `transit.routes.cable_tram.count`, `transit.routes.ferry.count`, `transit.routes.funicular.count`, `transit.routes.metro.count`, `transit.routes.rail.count`, `transit.routes.total`, `transit.routes.tram.count`, `transit.routes.trolleybus.count`, `transit.service.weekday_route_count`, `transit.service.weekend_route_share`, `transit.stops.total`, `transit.stops.unknown.count`.
Units: `modes`, `routes`, `share`, `stops`.

| Column | Meaning |
|---|---|
| `provider`, `source_id`, `dataset_id` | Source and series identifiers as Whiteboxx stores them |
| `geo_code`, `geo_level`, `geo_label` | The place, its level and its label |
| `time_period`, `release_period` | The period or edition of the row |
| `metric_id`, `metric_label`, `value_numeric`, `value_text`, `unit` | The measure and its value |
| `dimension_codes`, `dimension_labels` | JSON: the groups the value is for |
| `quality_flags`, `suppression_flags` | JSON: notes on how the value was made, and what is withheld. `{}` means none |
| `source_url`, `retrieved_at` | The publisher's page, and when Whiteboxx read it (UTC) |
| `license_ref`, `raw_row_hash` | The licence text stored with the row, and the row's checksum |

Whiteboxx's internal columns (`tenant_id`, `gateway_id`, `table_id`, `query_hash`, the partition number) are not in the file; they hold no data about the subject.

## Changes made

- Each GTFS feed is read once and counted: its routes, its stops and the route types it uses, by country. A feed is its
  own series, named in `dimension_codes.feed_id`; no rows from different feeds are added together here.
- Only rows whose `license_ref` begins `ODbL-1.0` are published. Feeds under any other licence, and the rows that
  roll up feeds of mixed licences, are left out: 2026-08 17,248, 2026-10 18,301, 2026-11 17,894 rows.
- The table holds counts of routes, stops and route types only: no timetable, no trip, no vehicle position and no
  passenger.

## Limits

- A feed is what its publisher releases. Counts of routes and stops say what a feed lists, not how often service runs.
- Feeds come and go between editions, so the rows of one edition are not a continuation of the last.
- This is a part of Whiteboxx's table: the feeds under other licences are not offered here.
- The publishers' feeds are the authoritative record.
