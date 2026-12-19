The date Kyoto's cherry trees reached full bloom in each year with a record since 812, from court diaries and, recently, observations. For a thousand years full bloom came in mid-April; now it comes around the end of March. The historical series compiled by Yasuyuki Aono and colleagues (812-2015, distributed by NOAA), alongside the Japan Meteorological Agency's observations at Kyoto (1953-2026).

This is a frozen snapshot, retrieved on 19 December 2026 (see Upkeep).

## What stands out

- **Two weeks earlier.** In the historical records from 812 to 1850, full bloom came on average around 15 April. At the JMA observatory in 2021-2026 it came on average around 30 March.
- **Record early blooms are recent.** The JMA tree was in full bloom on 24 March 2023 and 26 March 2021. The earliest date in the historical records is 27 March 1409. The modern and historical dates come from different trees, so the comparison is close rather than exact.
- **A thousand years of court diaries.** 827 of the 1,215 years from 801 to 2015 have a date, from records such as diaries of blossom-viewing parties and poems; the first is 812.

## Data

### data/kyoto-cherry-blossom.csv

One row per year, 801-2026 (1,226 rows), with two series side by side:

- `historical_doy`, `historical_date`: full-flowering day of year (1 January = 1) and date in the historical series, 812-2015. The series uses diaries, chronicles and poems up to the 19th century and mainly newspaper and railway reports of the trees at Arashiyama from the 1880s.
- `historical_source_code`: the study that added the date (1 Taguchi 1939; 2 Sekiguchi 1969; 3 Aono and Omoto 1994; 4 Aono and Kazui 2008; 5 Aono and Saito 2010; 6 Aono 2011; 7 Aono 2012; 8 found after the last publication).
- `historical_data_type`: the kind of record, e.g. "diary: blossom-viewing party", "title of a poem" or "modern observation (from the 1880s)"; a few dates are deduced from wisteria or kerria flowering.
- `historical_reference`: the document the date comes from (e.g. NIHON-KOKI).
- `jma_doy`, `jma_date`: full bloom of the specimen tree at the JMA Kyoto Local Meteorological Observatory, 1953-2026.

Where both series have a date (1953-2015), the historical (Arashiyama) date is on average 1.4 days later than the JMA tree. Values are copied from the sources; JMA's month and day are converted to a date and day of year.

## Caveats

- **Different trees.** The historical series and the JMA observatory are different trees in different places, and different species too (mountain cherry, Prunus jamasakura, against Somei-yoshino); keep them as separate series.
- **Not all global warming.** Kyoto's urban heat also contributes to the earlier blooming.
- **Gaps and uncertainty.** Many early years have no record, and early dates are inferred from events such as parties; Aono and colleagues estimate dates from these with stated methods.
- **Old calendar.** Dates before 1873 were recorded in the Japanese lunisolar calendar; the compilers converted them to the Gregorian calendar (see the publications for the method).

## Source and licence

Sources: Aono, Y. and colleagues, "Full-flowering dates of Japanese cherry (Prunus jamasakura) at Kyoto, Japan" (latest version, 12 June 2012, data to 2015), file KyotoFullFlower7.xls at NOAA's World Data Service for Paleoclimatology, study 26430 (https://www.ncei.noaa.gov/access/paleo-search/study/26430); publications: Aono and Kazui (2008), International Journal of Climatology 28, 905-914; Aono and Saito (2010), International Journal of Biometeorology 54, 211-219. Japan Meteorological Agency, full-bloom dates of cherry trees (さくらの満開日), tables for 1953-2026 (https://www.data.jma.go.jp/sakura/data/sakura004_07.html). Retrieved 19 December 2026; `archive/` holds the files as downloaded and `SHA256SUMS`.

Terms: NOAA's file asks users to "cite Publication, and Online_Resource and date accessed when using these data". JMA's website Terms of Use "are compatible with the Creative Commons Attribution License 4.0" (https://www.jma.go.jp/jma/en/copyright.html). Please credit: Aono et al., via NOAA WDS Paleo (accessed 19 December 2026); and Source: Japan Meteorological Agency website (https://www.data.jma.go.jp/sakura/data/sakura004_07.html), edited (converted to ISO date and day of year). The spreadsheet (latest version, 2012, data to 2015) replaces NOAA's older text file (to 2010), which has fewer years and some different dates.

## Upkeep

Frozen snapshot. JMA records each spring's full bloom on its current table (sakura004_07); to update, run `scripts/fetch.sh` and `python3 scripts/build.py` (needs `xlrd`) and update the figures quoted here. The historical series has not been extended since 2015.
