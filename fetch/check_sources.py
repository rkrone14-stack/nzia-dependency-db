"""Source availability check for the NZIA dependency database.

Queries every planned data source once, using lithium-ion cells as the test case
(HS 8507 60 / CN 8507 60 00 / PRODCOM 27.20.23.00), and reports per source:
reachable?, HTTP status, rows/bytes returned, and a short note.

Run:  python fetch/check_sources.py
Output: reports/source_check.md (+ GitHub step summary when run in Actions)
"""
from __future__ import annotations

import json
import os
import re
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
REPORT = ROOT / "reports" / "source_check.md"
TIMEOUT = 60
HEADERS = {"User-Agent": "nzia-dependency-db source check (academic, TUM)"}

HS6 = "850760"
CN8 = "85076000"
PRODCOM = "27202300"
YEAR = 2023


@dataclass
class Result:
    source: str
    level: str
    ok: bool = False
    status: str = ""
    size: str = ""
    note: str = ""
    url: str = ""
    extra: list[str] = field(default_factory=list)


def get(url: str, **kw) -> requests.Response:
    last = None
    for attempt in range(3):
        try:
            r = requests.get(url, headers=HEADERS, timeout=TIMEOUT, **kw)
            if r.status_code in (429, 502, 503, 504):
                time.sleep(5 * (attempt + 1))
                last = r
                continue
            return r
        except requests.RequestException as e:  # noqa: PERF203
            last = e
            time.sleep(5 * (attempt + 1))
    if isinstance(last, requests.Response):
        return last
    raise last  # type: ignore[misc]


def short(text: str, n: int = 180) -> str:
    text = re.sub(r"\s+", " ", text or "").strip()
    return text[:n] + ("…" if len(text) > n else "")


# ---------------------------------------------------------------- EU primary

COMEXT = "https://ec.europa.eu/eurostat/api/comext/dissemination"


def eurostat_comext_dataflows() -> Result:
    res = Result("Eurostat Comext/Prodcom – dataset list", "EU primary")
    res.url = f"{COMEXT}/sdmx/2.1/dataflow/ESTAT/all"
    r = get(res.url)
    res.status = str(r.status_code)
    if r.ok:
        ids = sorted(set(re.findall(r'id="(DS-\d+)"', r.text)))
        res.ok = bool(ids)
        res.size = f"{len(ids)} datasets"
        wanted = ["DS-045409", "DS-059358"]
        res.note = "found: " + ", ".join(w for w in wanted if w in ids)
    else:
        res.note = short(r.text)
    return res


def eurostat_comext_trade() -> Result:
    res = Result(f"Eurostat Comext DS-045409 – EU imports CN {CN8} from China", "EU primary")
    # Statistics API takes named dimension filters in any order. Dimension codes are
    # tried in variants because the EU aggregate code differs between releases.
    base = f"{COMEXT}/statistics/1.0/data/DS-045409"
    variants = []
    for reporter in ("EU", "EU27_2020"):
        for indicators in ("VALUE_IN_EUROS", "VALUE_EUR"):
            variants.append(
                dict(format="JSON", lang="en", reporter=reporter, partner="CN",
                     product=CN8, flow="1", indicators=indicators, freq="A",
                     sinceTimePeriod=str(YEAR - 4))
            )
    errors = []
    for p in variants:
        r = get(base, params=p)
        res.status = str(r.status_code)
        if r.ok:
            try:
                js = r.json()
                vals = js.get("value", {})
                if vals:
                    res.ok = True
                    res.url = r.url
                    idx = {v: k for k, v in js["dimension"]["time"]["category"]["index"].items()}
                    years = sorted(idx[int(k)] for k in vals)
                    res.size = f"{len(vals)} years ({years[0]}–{years[-1]})"
                    last = max(vals, key=int)
                    res.note = f"reporter={p['reporter']}; {idx[int(last)]}: {vals[last]/1e9:.1f} bn EUR"
                    return res
                errors.append(f"{p['reporter']}/{p['indicators']}: empty")
            except (ValueError, KeyError) as e:
                errors.append(f"{p['reporter']}/{p['indicators']}: {e}")
        else:
            errors.append(f"{p['reporter']}/{p['indicators']}: {short(r.text, 90)}")
    res.url = base
    res.note = " | ".join(errors)
    # Fall back to the constraint artefact to learn the valid codes for the next run.
    c = get(f"{COMEXT}/sdmx/2.1/contentconstraint/estat/DS-045409")
    if c.ok:
        dims = re.findall(r'<common:KeyValue id="([A-Z_]+)"', c.text)
        res.extra.append("dimensions: " + ", ".join(dict.fromkeys(dims)))
        rep = re.search(r'KeyValue id="reporter">(.*?)</common:KeyValue>', c.text, re.S)
        if rep:
            codes = re.findall(r"<common:Value>([^<]+)</common:Value>", rep.group(1))
            res.extra.append("reporter codes (sample): " + ", ".join([x for x in codes if x.startswith("EU")][:8]))
    return res


def eurostat_prodcom() -> Result:
    res = Result(f"Eurostat Prodcom DS-059358 – EU sold production PRODCOM {PRODCOM}", "EU primary")
    base = f"{COMEXT}/statistics/1.0/data/DS-059358"
    # note: sinceTimePeriod returns no data on this dataset – filter years afterwards
    p = {"format": "JSON", "lang": "en", "reporter": "EU27_2020", "product": PRODCOM,
         "freq": "A", "indicators": "PRODVAL"}
    r = get(base, params=p)
    res.status, res.url = str(r.status_code), r.url
    if r.ok:
        js = r.json()
        vals = js.get("value", {})
        if vals:
            idx = {v: k for k, v in js["dimension"]["time"]["category"]["index"].items()}
            last = max(vals, key=int)
            res.ok = True
            res.size = f"{len(vals)} years with data"
            res.note = (f"latest year with a value: {idx[int(last)]} ({vals[last]/1e9:.1f} bn EUR); "
                        "later years empty (confidential) – gap to fill from capacity data")
        else:
            res.note = "no values returned"
    else:
        res.note = short(r.text)
    return res


def eurostat_main_api() -> Result:
    res = Result("Eurostat main API – electricity capacity (nrg_inf_epcrw)", "EU primary")
    res.url = ("https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_inf_epcrw"
               "?format=JSON&lang=en&geo=EU27_2020&sinceTimePeriod=2019")
    r = get(res.url)
    res.status = str(r.status_code)
    if r.ok:
        vals = r.json().get("value", {})
        res.ok, res.size = bool(vals), f"{len(vals)} values"
    else:
        res.note = short(r.text)
    return res


def eurostat_files_inventory() -> Result:
    res = Result("Eurostat files API – inventory incl. codelist mappings", "EU primary")
    res.url = "https://ec.europa.eu/eurostat/api/dissemination/files/inventory?type=data"
    r = get(res.url)
    res.status = str(r.status_code)
    res.ok = r.ok and len(r.text) > 1000
    res.size = f"{len(r.text):,} bytes"
    res.note = "bulk files and code lists retrievable machine-to-machine"
    return res


def eurlex_dvo() -> Result:
    res = Result("EUR-Lex – Implementing Regulation (EU) 2025/1178 (NZIA components)", "EU primary (curated)")
    res.url = "https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32025R1178"
    r = get(res.url)
    res.status = str(r.status_code)
    res.ok = r.status_code == 200 and "1178" in r.text
    res.size = f"{len(r.text):,} bytes"
    if r.status_code == 202 and not r.text:
        res.note = "EUR-Lex answers scripts with a bot challenge (HTTP 202, empty) – treat as curated input: download annex once, store in curated/"
    else:
        res.note = "annex tables parseable" if "<table" in r.text else short(r.text, 120)
    return res


# ---------------------------------------------------------------- gap fillers

def comtrade() -> Result:
    res = Result(f"UN Comtrade – China exports HS {HS6} by partner (public preview)", "gap filler")
    res.url = (f"https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=156&period={YEAR}"
               f"&cmdCode={HS6}&flowCode=X")
    r = get(res.url)
    res.status = str(r.status_code)
    if r.ok:
        data = r.json().get("data", [])
        res.ok, res.size = bool(data), f"{len(data)} rows"
        res.note = "preview endpoint (no key, max 500 rows); full API needs free key"
    else:
        res.note = short(r.text)
    return res


def baci() -> Result:
    res = Result("CEPII BACI – global trade HS6 (bulk zip)", "gap filler")
    res.url = "https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37"
    r = get(res.url)
    res.status = str(r.status_code)
    if r.ok:
        links = sorted(set(re.findall(r'href="([^"]*BACI_HS\d+_V\d+[^"]*\.zip)"', r.text)))
        res.ok = bool(links)
        res.size = f"{len(links)} download links"
        if links:
            link = links[-1] if links[-1].startswith("http") else "https://www.cepii.fr/" + links[-1].lstrip("/")
            h = requests.head(link, headers=HEADERS, timeout=TIMEOUT, allow_redirects=True)
            res.note = f"latest: {link.rsplit('/', 1)[-1]} (HTTP {h.status_code}, {int(h.headers.get('content-length', 0))/1e9:.2f} GB)"
        else:
            res.note = "page reachable, no zip links found (may need registration)"
    else:
        res.note = short(r.text)
    return res


def us_census() -> Result:
    res = Result(f"US Census – US imports HS {HS6} by country (HTS detail)", "gap filler")
    res.url = ("https://api.census.gov/data/timeseries/intltrade/imports/hs"
               f"?get=CTY_CODE,CTY_NAME,GEN_VAL_MO&COMM_LVL=HS6&I_COMMODITY={HS6}&time={YEAR}-12")
    key = os.environ.get("CENSUS_API_KEY")
    if key:
        res_url = res.url + f"&key={key}"
    else:
        res_url = res.url
    r = requests.get(res_url, headers=HEADERS, timeout=TIMEOUT, allow_redirects=False)
    res.status = str(r.status_code)
    if r.status_code == 302 and "missing_key" in r.headers.get("location", ""):
        res.note = "API reachable, but requires a free API key (secret CENSUS_API_KEY)"
    elif r.ok and r.text.strip():
        rows = r.json()
        res.ok, res.size = len(rows) > 1, f"{len(rows) - 1} rows"
    else:
        res.note = short(r.text) or "empty response"
    return res


def oecd() -> Result:
    res = Result("OECD SDMX – dataflows (ICIO/TiVA, export restrictions)", "gap filler")
    res.url = "https://sdmx.oecd.org/public/rest/dataflow/all"
    r = get(res.url)
    res.status = str(r.status_code)
    if r.ok:
        n = len(re.findall(r"<structure:Dataflow ", r.text))
        res.ok, res.size = n > 0, f"{n} dataflows"
        hits = sorted(set(re.findall(r'id="([^"]*(?:TIVA|ICIO|EXP_RESTR|RAW_MAT)[^"]*)"', r.text)))
        res.note = ", ".join(hits[:8])
    else:
        res.note = short(r.text)
    return res


def usgs() -> Result:
    res = Result("USGS Mineral Commodity Summaries – data release (ScienceBase)", "gap filler")
    res.url = ("https://www.sciencebase.gov/catalog/items?q=%22Mineral+Commodity+Summaries%22+data+release"
               "&format=json&max=5&fields=title,dates")
    r = get(res.url)
    res.status = str(r.status_code)
    if r.ok:
        items = r.json().get("items", [])
        res.ok, res.size = bool(items), f"{len(items)} items"
        res.note = "; ".join(short(i.get("title", ""), 60) for i in items[:3])
    else:
        res.note = short(r.text)
    return res


def irena() -> Result:
    res = Result("IRENA IRENASTAT – capacity statistics (PxWeb API)", "gap filler")
    res.url = "https://pxweb.irena.org/api/v1/en/IRENASTAT"
    r = get(res.url)
    res.status = str(r.status_code)
    if r.ok:
        try:
            items = r.json()
            res.ok, res.size = bool(items), f"{len(items)} folders/tables"
            res.note = ", ".join(i.get("text", "") for i in items[:5])
        except ValueError:
            res.note = short(r.text)
    else:
        res.note = short(r.text)
    return res


def ember() -> Result:
    res = Result("Ember – electricity data API", "gap filler")
    res.url = "https://api.ember-energy.org/"
    key = os.environ.get("EMBER_API_KEY")
    r = get(res.url)
    res.status = str(r.status_code)
    res.ok = r.status_code < 500
    res.note = "reachable; data calls need free API key" + (" (key present)" if key else " (no key set)")
    return res


def exiobase() -> Result:
    res = Result("EXIOBASE (MRIO) via Zenodo API", "gap filler")
    res.url = "https://zenodo.org/api/records?q=title%3AEXIOBASE&size=5&sort=mostrecent"
    r = get(res.url)
    res.status = str(r.status_code)
    if r.ok:
        hits = r.json().get("hits", {}).get("hits", [])
        res.ok, res.size = bool(hits), f"{len(hits)} records"
        res.note = "; ".join(short(h["metadata"]["title"], 60) for h in hits[:2])
    else:
        res.note = short(r.text)
    return res


CHECKS = [
    eurostat_comext_dataflows, eurostat_comext_trade, eurostat_prodcom, eurostat_main_api,
    eurostat_files_inventory, eurlex_dvo,
    comtrade, baci, us_census, oecd, usgs, irena, ember, exiobase,
]


def main() -> int:
    results: list[Result] = []
    for fn in CHECKS:
        try:
            res = fn()
        except Exception as e:  # noqa: BLE001
            res = Result(fn.__name__, "?", note=f"{type(e).__name__}: {short(str(e))}")
        results.append(res)
        print(f"[{'OK ' if res.ok else 'FAIL'}] {res.source}: {res.status} {res.size} {res.note}", flush=True)

    lines = [
        f"# Source check – test case Li-ion cells (HS {HS6} / CN {CN8} / PRODCOM {PRODCOM})",
        "",
        f"Run: {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())}",
        "",
        "| | Source | Level | HTTP | Returned | Note |",
        "|---|---|---|---|---|---|",
    ]
    for r in results:
        note = r.note.replace("|", "/")
        if r.extra:
            note += "<br>" + "<br>".join(x.replace("|", "/") for x in r.extra)
        lines.append(f"| {'✅' if r.ok else '❌'} | [{r.source}]({r.url}) | {r.level} | {r.status} | {r.size} | {note} |")
    ok = sum(r.ok for r in results)
    lines += ["", f"**{ok} of {len(results)} sources returned data.**"]
    md = "\n".join(lines) + "\n"

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text(md, encoding="utf-8")
    (REPORT.with_suffix(".json")).write_text(
        json.dumps([r.__dict__ for r in results], indent=2, ensure_ascii=False), encoding="utf-8")
    if os.environ.get("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
            f.write(md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
