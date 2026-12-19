"""Build data/kyoto-cherry-blossom.csv from the files in archive/.
    python3 scripts/build.py        (needs xlrd for the .xls)

One row per year, 801-2026:
  historical_*  Full-flowering dates of Japanese cherry (Prunus jamasakura) at Kyoto compiled by
                Yasuyuki Aono and colleagues from court diaries, chronicles and poems and, from the
                1880s, newspaper reports (KyotoFullFlower7.xls, latest version 12 June 2012, at NOAA
                WDS Paleo; 801-2015).
  jma_*         Full-bloom dates of the specimen tree observed by the Japan Meteorological Agency's
                Kyoto Local Meteorological Observatory (JMA tables sakura004_00 to _07; 1953-2026).
The two series come from different trees and places and are kept in separate columns. Day of year
counts 1 January as 1 (leap years included). Codes for source and data type are those of the .xls.
The build stops if a table layout changes or a date does not parse.
"""
import csv, datetime as dt, html, pathlib, re
import xlrd

ROOT = pathlib.Path(__file__).resolve().parent.parent
A = ROOT / "archive"
TYPES = {0: "modern observation (from the 1880s)", 1: "diary: full bloom", 2: "diary: blossom-viewing party", 3: "diary: cherry twigs presented",
         4: "title of a poem", 8: "deduced from wisteria flowering", 9: "deduced from Japanese kerria flowering"}


def fail(msg):
    raise SystemExit(f"build: {msg}")


rows = {y: {"year": y} for y in range(801, 2027)}
s = xlrd.open_workbook(A / "KyotoFullFlower7.xls").sheet_by_index(0)
hdr = [i for i in range(s.nrows) if s.row_values(i)[0] == "AD"]
if len(hdr) != 1 or s.row_values(hdr[0])[:3] != ["AD", "Full-flowering date (DOY)", "Full-flowering date"]:
    fail("xls header changed")
for i in range(hdr[0] + 1, s.nrows):
    v = s.row_values(i)
    y = int(v[0])
    if v[1] == "":
        continue
    doy, mdd = int(v[1]), int(v[2])
    d = dt.date(y, mdd // 100, mdd % 100) if y >= 1583 else None  # Gregorian check only where meaningful
    if d and d.timetuple().tm_yday != doy:
        fail(f"{y}: day of year {doy} does not match {mdd}")
    rows[y].update({"historical_doy": doy, "historical_date": f"{mdd // 100:02d}-{mdd % 100:02d}",
                    "historical_source_code": int(v[3]) if v[3] != "" else "", "historical_data_type": TYPES.get(int(v[4]), "") if v[4] != "" else "",
                    "historical_reference": str(v[5]).strip()})
for n in range(8):
    flat = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", (A / f"jma-sakura004_{n:02d}.html").read_text(encoding="utf-8"))))
    m = re.search(r"さくらの満開日\((\d{4})-(\d{4})年\)", flat)
    if not m:
        fail(f"JMA page {n}: title not found")
    years = list(range(int(m[1]), int(m[2]) + 1))
    k = re.search(r" 京都 \*? ?((?:(?:\d{1,2} \d{1,2}|-) ){%d})" % (len(years) + 1), flat)
    if not k:
        fail(f"JMA page {n}: Kyoto row not found")
    toks, vals, i = k[1].split(), [], 0
    while i < len(toks):
        if toks[i] == "-":
            vals.append(None); i += 1
        else:
            vals.append((int(toks[i]), int(toks[i + 1]))); i += 2
    for y, md in zip(years, vals[:len(years)]):  # the last pair is the 1991-2020 normal
        if md:
            d = dt.date(y, *md)
            rows[y].update({"jma_doy": d.timetuple().tm_yday, "jma_date": d.isoformat()})
fields = ["year", "historical_doy", "historical_date", "historical_source_code", "historical_data_type", "historical_reference", "jma_doy", "jma_date"]
with open(ROOT / "data" / "kyoto-cherry-blossom.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n", restval="")
    w.writeheader()
    w.writerows(rows[y] for y in sorted(rows))
print(f"data/kyoto-cherry-blossom.csv: {len(rows)} rows; historical dates {sum('historical_doy' in r for r in rows.values())}, JMA dates {sum('jma_doy' in r for r in rows.values())}")
