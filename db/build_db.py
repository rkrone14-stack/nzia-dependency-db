"""Build the DuckDB database and recompute the shares of EU available supply (C(2025) 9034 method).

available supply = EU production + extra-EU imports - extra-EU exports         (Eq. 1)
share all third countries = extra-EU imports / available supply                 (Eq. 2a)
share of n-th largest third-country supplier = imports from it / available supply (Eq. 2b)
For items mapped to several CN / PRODCOM codes the values are summed (Eq. 5-7).

Outputs: db/nzia.duckdb (not committed), data/processed/supply_shares.csv, reports/validation_c9034.md
"""
from __future__ import annotations

from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / "data" / "processed"
C = ROOT / "curated"
EU27 = ("AT BE BG CY CZ DE DK EE ES FI FR GR HR HU IE IT LT LU LV MT NL PL PT RO SE SI SK").split()


def main() -> None:
    con = duckdb.connect(str(ROOT / "db" / "nzia.duckdb"))
    for name, path in {
        "trade": P / "comext_eu_trade.csv", "prodcom": P / "prodcom_eu.csv",
        "nzia_components": C / "nzia_components.csv", "nzia_final_products": C / "nzia_final_products.csv",
        "c9034_shares": C / "c9034_supply_shares.csv", "c9034_codes": C / "c9034_codes.csv",
        "c9034_value_shares": C / "c9034_value_shares.csv",
    }.items():
        con.execute(f"CREATE OR REPLACE TABLE {name} AS SELECT * FROM read_csv_auto('{path}', all_varchar=false)")
    con.execute("CREATE OR REPLACE TABLE eu27(code VARCHAR)")
    con.executemany("INSERT INTO eu27 VALUES (?)", [(c,) for c in EU27])

    con.execute("""
    CREATE OR REPLACE VIEW item_cn AS
      SELECT item_key, trim(unnest(string_split(cn_codes, ';'))) AS cn FROM c9034_codes WHERE cn_codes IS NOT NULL;
    CREATE OR REPLACE VIEW item_pc AS
      SELECT item_key, trim(unnest(string_split(prodcom_codes, ';'))) AS pc FROM c9034_codes WHERE prodcom_codes IS NOT NULL;

    CREATE OR REPLACE VIEW trade_eur AS
      SELECT ic.item_key, t.flow, t.partner, CAST(t.year AS INT) AS year, SUM(TRY_CAST(t.value AS DOUBLE)) AS eur
      FROM trade t JOIN item_cn ic ON replace(ic.cn, ' ', '') = CAST(t.cn8 AS VARCHAR)
      WHERE t.indicator = 'VALUE_IN_EUROS'
      GROUP BY ALL;

    CREATE OR REPLACE VIEW extra AS
      SELECT item_key, year,
        SUM(eur) FILTER (WHERE flow = 'import' AND partner = 'EXT_EU') AS imp_extra,
        SUM(eur) FILTER (WHERE flow = 'export' AND partner = 'EXT_EU') AS exp_extra
      FROM trade_eur GROUP BY ALL;

    CREATE OR REPLACE VIEW production AS
      SELECT ip.item_key, CAST(p.year AS INT) AS year, SUM(TRY_CAST(p.value AS DOUBLE)) AS prod_eur,
             COUNT(TRY_CAST(p.value AS DOUBLE)) AS n_codes_with_value,
             bool_or(TRY_CAST(p.value AS DOUBLE) % 10000000 = 0) AS est_rounded
      FROM prodcom p JOIN item_pc ip ON CAST(ip.pc AS VARCHAR) = CAST(p.prodcom AS VARCHAR)
      WHERE p.indicator = 'PRODVAL' GROUP BY ALL;

    CREATE OR REPLACE VIEW n_pc AS SELECT item_key, COUNT(*) AS n_codes FROM item_pc GROUP BY ALL;

    CREATE OR REPLACE VIEW suppliers AS
      SELECT item_key, year, partner, eur,
             row_number() OVER (PARTITION BY item_key, year ORDER BY eur DESC) AS rnk
      FROM trade_eur
      WHERE flow = 'import' AND length(partner) = 2 AND partner NOT IN (SELECT code FROM eu27);

    CREATE OR REPLACE TABLE supply_shares AS
      SELECT e.item_key, e.year, p.prod_eur, e.imp_extra, e.exp_extra,
             p.n_codes_with_value || '/' || n.n_codes AS prodcom_coverage,
             p.prod_eur + e.imp_extra - e.exp_extra AS available_supply,
             100 * e.imp_extra / NULLIF(p.prod_eur + e.imp_extra - e.exp_extra, 0) AS share_all_third_pct,
             s1.partner AS top1, 100 * s1.eur / NULLIF(p.prod_eur + e.imp_extra - e.exp_extra, 0) AS top1_pct,
             s2.partner AS top2, 100 * s2.eur / NULLIF(p.prod_eur + e.imp_extra - e.exp_extra, 0) AS top2_pct,
             s3.partner AS top3, 100 * s3.eur / NULLIF(p.prod_eur + e.imp_extra - e.exp_extra, 0) AS top3_pct,
             CASE WHEN p.prod_eur IS NULL THEN 'no production value'
                  WHEN p.prod_eur + e.imp_extra - e.exp_extra <= 0
                    OR e.imp_extra / NULLIF(p.prod_eur + e.imp_extra - e.exp_extra, 0) > 1
                    THEN 'implausible: exports exceed production (re-exports?)'
                  WHEN p.est_rounded THEN 'production partly estimated by Eurostat (rounded values)'
                  ELSE '' END AS quality_flag
      FROM extra e
      LEFT JOIN production p USING (item_key, year)
      LEFT JOIN n_pc n USING (item_key)
      LEFT JOIN suppliers s1 ON s1.item_key = e.item_key AND s1.year = e.year AND s1.rnk = 1
      LEFT JOIN suppliers s2 ON s2.item_key = e.item_key AND s2.year = e.year AND s2.rnk = 2
      LEFT JOIN suppliers s3 ON s3.item_key = e.item_key AND s3.year = e.year AND s3.rnk = 3
      ORDER BY e.item_key, e.year;
    """)
    con.execute(f"COPY supply_shares TO '{P / 'supply_shares.csv'}' (HEADER)")

    val = con.execute("""
      SELECT c.item_key, c.item, c.method,
             c.share_all_third_countries_pct AS official_all, round(s.share_all_third_pct, 0) AS ours_all,
             c.top1_country AS off_top1, c.top1_share_pct AS off_top1_pct,
             s.top1 AS our_top1, round(s.top1_pct, 0) AS our_top1_pct, s.prodcom_coverage
      FROM c9034_shares c
      LEFT JOIN supply_shares s ON s.item_key = c.item_key AND s.year = 2023
      ORDER BY c.method, c.item_key
    """).fetchall()
    lines = ["# Validation: recomputed shares of EU available supply vs. C(2025) 9034 (year 2023)", "",
             "Recomputed with Comext DS-045409 (reporter EU, partner EXT_EU; all statistical procedures) and "
             "Prodcom DS-059358 (PRODVAL, EU27). Items with method TARIC, IEA, ERMA or a combination of codes are not "
             "recomputable from Comext/Prodcom alone.", "",
             "| Item | Method | Official all 3rd | Ours | Δ pp | Official top 1 | Ours top 1 | Prodcom codes with value |",
             "|---|---|---|---|---|---|---|---|"]
    within = n_cmp = 0
    for key, item, method, off_all, ours_all, ot1, ot1p, ut1, ut1p, cov in val:
        delta = "" if ours_all is None or method != "CN codes" else f"{ours_all - off_all:+.0f}"
        if delta:
            n_cmp += 1
            within += abs(ours_all - off_all) <= 5
        ours = "–" if ours_all is None else f"{ours_all:.0f} %"
        ut = "–" if ut1 is None else (f"{ut1} {ut1p:.0f} %" if ut1p is not None else f"{ut1} (no production value)")
        lines.append(f"| {item} | {method} | {off_all} % | {ours} | {delta} | {ot1} {ot1p} % | {ut} | {cov or '–'} |")
    lines += ["", f"**{within} of {n_cmp} CN-code items within ±5 percentage points of the official value.**", "",
              "Known differences in method: the Commission uses only the 'normal' statistical procedure (excluding "
              "inward/outward processing), which the Comext API does not separate; Prodcom values can be confidential "
              "or estimated; the reference data may have been revised since publication."]
    (ROOT / "reports" / "validation_c9034.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
