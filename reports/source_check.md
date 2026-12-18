# Source check – test case Li-ion cells (HS 850760 / CN 85076000 / PRODCOM 27202300)

Run: 2026-12-18 11:13 UTC

| | Source | Level | HTTP | Returned | Note |
|---|---|---|---|---|---|
| ✅ | [Eurostat Comext/Prodcom – dataset list](https://ec.europa.eu/eurostat/api/comext/dissemination/sdmx/2.1/dataflow/ESTAT/all) | EU primary | 200 | 11 datasets | found: DS-045409, DS-059358 |
| ✅ | [Eurostat Comext DS-045409 – EU imports CN 85076000 from China](https://ec.europa.eu/eurostat/api/comext/dissemination/statistics/1.0/data/DS-045409?format=JSON&lang=en&reporter=EU&partner=CN&product=85076000&flow=1&indicators=VALUE_IN_EUROS&freq=A&sinceTimePeriod=2019) | EU primary | 200 | 7 years (2019–2025) | reporter=EU; 2025: 25.6 bn EUR |
| ✅ | [Eurostat Prodcom DS-059358 – EU sold production PRODCOM 27202300](https://ec.europa.eu/eurostat/api/comext/dissemination/statistics/1.0/data/DS-059358?format=JSON&lang=en&reporter=EU27_2020&product=27202300&freq=A&indicators=PRODVAL) | EU primary | 200 | 16 years with data | latest year with a value: 2018 (1.7 bn EUR); later years empty (confidential) – gap to fill from capacity data |
| ✅ | [Eurostat main API – electricity capacity (nrg_inf_epcrw)](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_inf_epcrw?format=JSON&lang=en&geo=EU27_2020&sinceTimePeriod=2019) | EU primary | 200 | 195 values |  |
| ✅ | [Eurostat files API – inventory incl. codelist mappings](https://ec.europa.eu/eurostat/api/dissemination/files/inventory?type=data) | EU primary | 200 | 4,617,379 bytes | bulk files and code lists retrievable machine-to-machine |
| ❌ | [EUR-Lex – Implementing Regulation (EU) 2025/1178 (NZIA components)](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32025R1178) | EU primary (curated) | 202 | 0 bytes | EUR-Lex answers scripts with a bot challenge (HTTP 202, empty) – treat as curated input: download annex once, store in curated/ |
| ✅ | [UN Comtrade – China exports HS 850760 by partner (public preview)](https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=156&period=2023&cmdCode=850760&flowCode=X) | gap filler | 200 | 203 rows | preview endpoint (no key, max 500 rows); full API needs free key |
| ✅ | [CEPII BACI – global trade HS6 (bulk zip)](https://www.cepii.fr/CEPII/en/bdd_modele/bdd_modele_item.asp?id=37) | gap filler | 200 | 7 download links | latest: BACI_HS96_V202601.zip (HTTP 200, 2.38 GB) |
| ❌ | [US Census – US imports HS 850760 by country (HTS detail)](https://api.census.gov/data/timeseries/intltrade/imports/hs?get=CTY_CODE,CTY_NAME,GEN_VAL_MO&COMM_LVL=HS6&I_COMMODITY=850760&time=2023-12) | gap filler | 302 |  | API reachable, but requires a free API key (secret CENSUS_API_KEY) |
| ✅ | [OECD SDMX – dataflows (ICIO/TiVA, export restrictions)](https://sdmx.oecd.org/public/rest/dataflow/all) | gap filler | 200 | 1576 dataflows | DSD_ICIO_GHG_EXPD@DF_ICIO_GHG_EXPD_2023, DSD_ICIO_GHG_EXPD_2025, DSD_ICIO_GHG_EXPD_2025@DF_ICIO_GHG_EXPD_2025, DSD_ICIO_GHG_MAIN@DF_ICIO_GHG_MAIN_2023, DSD_ICIO_GHG_MAIN_2025, DSD_ICIO_GHG_MAIN_2025@DF_ICIO_GHG_MAIN_2025, DSD_ICIO_GHG_ORGN@DF_ICIO_GHG_ORGN_2023, DSD_ICIO_GHG_ORGN_2025 |
| ✅ | [USGS Mineral Commodity Summaries – data release (ScienceBase)](https://www.sciencebase.gov/catalog/items?q=%22Mineral+Commodity+Summaries%22+data+release&format=json&max=5&fields=title,dates) | gap filler | 200 | 5 items | Mineral Commodity Summaries 2026 Data Release; Mineral Commodity Summaries 2025 - NICKEL Data Release; Mineral Commodity Summaries 2023 - WOLLASTONITE Data Release |
| ✅ | [IRENA IRENASTAT – capacity statistics (PxWeb API)](https://pxweb.irena.org/api/v1/en/IRENASTAT) | gap filler | 200 | 3 folders/tables | Finance, Heat Generation, Power Capacity and Generation |
| ✅ | [Ember – electricity data API](https://api.ember-energy.org/) | gap filler | 200 |  | reachable; data calls need free API key (no key set) |
| ✅ | [EXIOBASE (MRIO) via Zenodo API](https://zenodo.org/api/records?q=title%3AEXIOBASE&size=5&sort=mostrecent) | gap filler | 200 | 5 records | EXIOBASE 3; A concordance matrix between EXIOBASE (v3.9.6; v3.10.2, v3.1… |

**12 of 14 sources returned data.**
