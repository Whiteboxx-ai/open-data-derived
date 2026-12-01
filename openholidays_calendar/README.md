# Public and school holidays (OpenHolidays)

Public, bank and optional holidays, school holidays, first days back at school and ends of lessons for 36 countries,
mostly in Europe, and their states, regions and provinces.

## Source

- Publisher: [OpenHolidays API](https://www.openholidaysapi.org/en/), with its data in
  [openpotato/openholidaysapi.data](https://github.com/openpotato/openholidaysapi.data).
- Licence stated by the publisher: "The processed data is licensed under the ODC Open Database Licence (ODbL)."
  ([FAQ](https://www.openholidaysapi.org/en/faq/))
- Edition: the API read on 28 November 2026.

## Notice and licence

Contains information from the [OpenHolidays API](https://www.openholidaysapi.org/en/) (openholidaysapi.org), which is
made available here under the [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/).

This derived database is made available under the ODbL 1.0 ([text](../LICENSE)). The individual contents remain under
the publisher's terms.

## File

`openholidays_calendar.csv`: 16,603 rows, one for each holiday and area.

| Column | Meaning |
|---|---|
| `dataset_id` | `openholidays_public_holidays` or `openholidays_school_holidays` |
| `geo_level` | `country`, `state` (first-level area) or `county` (second-level area) |
| `geo_code` | ISO 3166-1 country code or ISO 3166-2 area code |
| `geo_label` | Name of the place |
| `time_period` | Year the holiday starts |
| `metric_id`, `metric_label` | Public, bank or optional holiday; school holiday; or school first day back or end of lessons |
| `value_numeric` | Calendar days from the first date to the last, both included |
| `unit` | `days` |
| `holiday_name` | English name where published, else the publisher's name in another language |
| `holiday_dates` | First date, or first and last date |
| `holiday_kind` | Public, bank, optional or school holiday, first day back, or end of lessons |
| `holiday_applies_to` | `Whole area`, the part of the area, or the school group |
| `holiday_day_part` | Full or half day, with the publisher's comment |
| `iso_parent` | ISO code of the area above a second-level area |
| `openholidays_id` | The publisher's identifier of the holiday |
| `tags` | The publisher's tags, joined with `; ` |
| `release_period` | Year the holiday starts |
| `retrieved_at` | Date the data was read |
| `source_url` | The publisher's page |

## Changes made

- A nationwide holiday is one row of the country. Any other is one row for each ISO 3166-2 area it applies to: the
  area's own ISO code, else the nearest area above it that has one, with the part named in `holiday_applies_to`. A
  school zone with no ISO area above it is a row of the country that names the zone.
- The length in days is computed from the published dates. It should not be added up: holidays overlap.

## Limits

- Holidays that ended before 2020 are left out, and so are 860 that start after 2027.
- 14 holidays published twice under two identifiers appear once.
- Dates change when authorities confirm them; the publisher's current answer is the authoritative one.
