"""EU trade (Comext DS-045409): imports and exports of the EU with every partner, CN8, annual.

Codes: all CN8 codes the Commission uses in C(2025) 9034 (curated/c9034_codes.csv).
Output: data/processed/comext_eu_trade.csv  (cn8, flow, partner, year, indicator, value)
"""
from __future__ import annotations

import csv
import sys

from common import COMEXT, CURATED, PROCESSED, get_json, jsonstat_rows, read_csv, split_codes, write_meta

SINCE = "2017"
INDICATORS = ["VALUE_IN_EUROS", "QUANTITY_IN_KG"]
FLOWS = {"1": "import", "2": "export"}


def codes() -> list[str]:
    out = set()
    for r in read_csv(CURATED / "c9034_codes.csv"):
        out.update(split_codes(r["cn_codes"]))
    return sorted(out)


def main() -> int:
    rows, failed, updated = [], [], ""
    for cn in codes():
        for flow, flow_name in FLOWS.items():
            params = [("format", "JSON"), ("lang", "en"), ("reporter", "EU"), ("product", cn), ("flow", flow),
                      ("freq", "A"), ("sinceTimePeriod", SINCE)] + [("indicators", i) for i in INDICATORS]
            try:
                js = get_json(f"{COMEXT}/DS-045409", params)
            except RuntimeError as e:
                failed.append(f"{cn}/{flow_name}: {e}")
                continue
            updated = js.get("updated", updated)
            for r in jsonstat_rows(js):
                rows.append(dict(cn8=cn, flow=flow_name, partner=r["partner"], year=r["time"],
                                 indicator=r["indicators"], value=r["value"]))
            print(f"{cn} {flow_name}: ok", flush=True)
    PROCESSED.mkdir(parents=True, exist_ok=True)
    with open(PROCESSED / "comext_eu_trade.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["cn8", "flow", "partner", "year", "indicator", "value"])
        w.writeheader()
        w.writerows(sorted(rows, key=lambda r: (r["cn8"], r["flow"], r["year"], r["partner"], r["indicator"])))
    write_meta("comext_eu_trade", source="Eurostat Comext DS-045409 (reporter EU, annual)", dataset_updated=updated,
               codes=codes(), rows=len(rows), failed=failed)
    print(f"{len(rows)} rows, {len(failed)} failed")
    for f_ in failed:
        print("FAILED", f_)
    return 1 if failed and not rows else 0


if __name__ == "__main__":
    sys.exit(main())
