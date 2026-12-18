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
| `fetch/` | One retrieval script per source; `check_sources.py` tests all sources |
| `curated/` | Hand-curated parameters with provenance |
| `db/` | Database build (DuckDB) and indicators |
| `data/raw`, `data/processed` | Filtered extracts (small); large bulk files are not committed |
| `reports/` | Source check and build reports |

## Automation

GitHub Actions: `Check data sources` runs on demand and monthly; the report lands in `reports/source_check.md`.

Optional secrets: `EMBER_API_KEY`, later `COMTRADE_API_KEY`, `CENSUS_API_KEY`.
