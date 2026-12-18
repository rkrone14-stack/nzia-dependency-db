"""EU production (Prodcom DS-059358): sold production, exports, imports by PRODCOM code, EU27, annual.

Codes: all PRODCOM codes the Commission uses in C(2025) 9034 (curated/c9034_codes.csv).
Output: data/processed/prodcom_eu.csv  (prodcom, indicator, year, value, status)
Note: the API returns no data when sinceTimePeriod is set on this dataset, so all years are fetched.
"""
from __future__ import annotations

import csv
import sys

from common import COMEXT, CURATED, PROCESSED, get_json, jsonstat_rows, read_csv, split_codes, write_meta

KEEP = {"PRODVAL", "PRODQNT", "QNTUNIT", "EXPVAL", "IMPVAL", "EXPQNT", "IMPQNT", "PVALFLAG", "PQNTFLAG"}


def codes() -> list[str]:
    out = set()
    for r in read_csv(CURATED / "c9034_codes.csv"):
        out.update(split_codes(r["prodcom_codes"]))
    return sorted(out)


def main() -> int:
    rows, failed, updated = [], [], ""
    for pc in codes():
        try:
            js = get_json(f"{COMEXT}/DS-059358", {"format": "JSON", "lang": "en", "reporter": "EU27_2020",
                                                  "product": pc, "freq": "A"})
        except RuntimeError as e:
            failed.append(f"{pc}: {e}")
            continue
        updated = js.get("updated", updated)
        n = 0
        for r in jsonstat_rows(js):
            if r["indicators"] in KEEP and int(r["time"]) >= 2010:
                rows.append(dict(prodcom=pc, indicator=r["indicators"], year=r["time"], value=r["value"],
                                 status=r["status"]))
                n += 1
        print(f"{pc}: {n} values", flush=True)
    PROCESSED.mkdir(parents=True, exist_ok=True)
    with open(PROCESSED / "prodcom_eu.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["prodcom", "indicator", "year", "value", "status"])
        w.writeheader()
        w.writerows(sorted(rows, key=lambda r: (r["prodcom"], r["indicator"], r["year"])))
    write_meta("prodcom_eu", source="Eurostat Prodcom DS-059358 (reporter EU27_2020, annual)", dataset_updated=updated,
               codes=codes(), rows=len(rows), failed=failed)
    print(f"{len(rows)} rows, {len(failed)} failed")
    return 1 if failed and not rows else 0


if __name__ == "__main__":
    sys.exit(main())
