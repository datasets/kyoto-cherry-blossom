# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv, statistics
r=list(csv.DictReader(open('data/kyoto-cherry-blossom.csv')))
h=[(int(x['historical_doy']), int(x['year'])) for x in r if x['historical_doy']]
j=[(int(x['jma_doy']), int(x['year'])) for x in r if x['jma_doy']]
print(statistics.mean(d for d, y in h if y <= 1850), statistics.mean(d for d, y in j if y >= 2021))
print(sorted(h)[:2], sorted(j)[:2], len(h), min(y for d, y in h))
print(statistics.mean(int(x['historical_doy'])-int(x['jma_doy']) for x in r if x['historical_doy'] and x['jma_doy']))
PY
```

Expected: historical 812-1850 mean DOY 105.2 (15 April); JMA 2021-2026 mean 89.5 (about 30 March): about 16 days earlier ("two weeks"). Earliest historical 86 (27 March 1409); earliest JMA 83 (24 March 2023), then 85 (26 March 2021). 827 dated years, first 812. Mean historical minus JMA on overlap (1953-2015, 63 years): +1.4 days.
