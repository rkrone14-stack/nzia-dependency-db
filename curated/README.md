# Curated inputs

Hand-transcribed official lists that form the skeleton of the database. Scripts in `scripts/` hold the transcription and regenerate the CSVs.

| File | Content | Source |
|---|---|---|
| `nzia_components.csv` | 19 NZIA categories → 46 sub-categories → final products → components ("primarily used"), flag `main_component_1178` | Delegated Reg. (EU) 2025/1463, Annex (replaces Annex of Reg. (EU) 2024/1735), OJ L 28.7.2025; Implementing Reg. (EU) 2025/1178, Annex, OJ L 18.6.2025 |
| `nzia_final_products.csv` | One row per final product | as above |
| `c9034_supply_shares.csv` | Shares of EU available supply 2023: top-3 third countries and all third countries, with method (CN, TARIC, IEA, ERMA) | Communication C(2025) 9034 / OJ C/2025/3236, Tables 1–2 |
| `c9034_codes.csv` | CN, PRODCOM and TARIC codes the Commission uses per item | same, Tables 3–4 |
| `c9034_value_shares.csv` | JRC value shares of main components in final product value (2023) | same, Tables 5–9 |

Notes
- The 19 categories follow Art. 4(1) of Reg. (EU) 2024/1735 (letters a–s).
- Component names are shortened in a few places; the `source` column points to the page.
- The Commission states that supply shares exist for only 25 items, out of about 230 final products and main components in Reg. 2025/1178 (C/2025/3236, pp. 2 and 11).
- EUR-Lex blocks scripted downloads; these lists change rarely and are therefore curated, not fetched.
