# nzia-dependency-db

Quantitative data framework for supply-chain dependency risks of the 19 net-zero technologies of the EU Net-Zero Industry Act (NZIA), across all value-chain stages (raw materials → processed materials → components → assemblies). Master's thesis, TUM (Chair of Public Policy for the Green Transition).

## Principle

- **EU data first.** Eurostat Comext (trade, CN8), Prodcom (production), Eurostat energy statistics, NZIA implementing acts.
- **Gap filling with retrievable sources.** BACI/UN Comtrade (global trade), US Census (finer codes), USGS (raw materials), IRENA (deployment), OECD, EXIOBASE.
- **Two kinds of data.**
  - *Retrieved time series* — fetched by script, with retrieval date and version (`fetch/`, `data/`).
  - *Curated parameters* — bill-of-materials coefficients, component lists, values from JRC/CETO reports; extracted once, stored as CSV with source, page and quality grade (`curated/`).
- Every node carries a **data route** and a **quality grade**, so coverage is explicit.

## Layout

| Folder | Content |
|---|---|
| `fetch/` | One retrieval script per source (`comext.py`, `prodcom.py`, …); `check_sources.py` tests all sources |
| `curated/` | Hand-curated parameters with provenance |
| `db/` | Database build (DuckDB) and indicators |
| `data/raw`, `data/processed` | Filtered extracts (small); large bulk files are not committed |
| `reports/` | Source check and build reports |

## Automation

GitHub Actions:
- `Fetch data and build database` (monthly, 4th day, and on demand): fetches Comext and Prodcom for all codes in `curated/c9034_codes.csv`, writes `data/processed/`, builds `db/nzia.duckdb` (downloadable as run artifact) and recomputes the Commission's supply shares (`reports/validation_c9034.md`).
- `Check data sources` (monthly, 3rd day, and on demand): tests every planned source; report in `reports/source_check.md`.

Run locally: `pip install -r requirements.txt && python fetch/prodcom.py && python fetch/comext.py && python db/build_db.py`

Optional secrets: `EMBER_API_KEY`, later `COMTRADE_API_KEY`, `CENSUS_API_KEY`.
