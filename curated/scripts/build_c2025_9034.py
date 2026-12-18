"""Transcription of Commission Communication C(2025) 9034 / OJ C/2025/3236 (18.6.2025), reference year 2023.

Tables 1+2 -> c9034_supply_shares.csv (shares of EU available supply; top-3 third countries and all third countries)
Tables 3+4 -> c9034_codes.csv        (CN, PRODCOM and TARIC codes used)
Tables 5-9 -> c9034_value_shares.csv (JRC value shares of main components in final product value)
Transcribed by hand from the German OJ version; product names given in English as in Impl. Reg. (EU) 2025/1178.
"""
import csv
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]
SRC = "Communication C/2025/3236 (C(2025) 9034), OJ C 18.6.2025"

# sub_category, item (final product / main component), top1, top2, top3 (country, %), share_all_third_countries %, method, table pages
SHARES = [
 ("PV technologies", "Solar PV systems", ("CN", 79), ("JP", 1), None, 85, "combination of CN codes"),
 ("PV technologies", "PV modules + PV cells or equivalent", ("CN", 94), None, None, 96, "CN codes"),
 ("PV technologies", "PV inverters", ("CN", 50), ("JP", 3), ("GB", 2), 62, "CN codes"),
 ("PV technologies", "PV wafers or equivalent", ("CN", 79), ("US", 6), ("TW", 6), 100, "TARIC codes"),
 ("Solar thermal technologies", "Solar thermal systems", ("CN", 2), None, None, 2, "CN codes"),
 ("Onshore/offshore wind technologies", "Onshore wind turbines; Offshore wind turbines", ("IN", 2), None, None, 3, "CN codes"),
 ("Onshore/offshore wind technologies", "Towers", ("TR", 9), None, None, 10, "TARIC codes"),
 ("Onshore/offshore wind technologies", "Permanent magnets of wind turbines", ("CN", 93), ("JP", 6), None, 99, "ERMA"),
 ("Battery technologies", "Battery packs; Battery modules; Battery cells", ("CN", 50), ("KR", 4), ("JP", 1), 59, "CN codes"),
 ("Battery technologies", "Separators", ("KR", 19), ("CN", 17), ("GB", 10), 46, "CN codes"),
 ("Battery technologies", "Anode active materials", ("CN", 81), ("KR", 18), None, 100, "IEA"),
 ("Gravitational storage technologies", "Pumped hydro storage", ("CN", 1), None, None, 2, "CN codes"),
 ("Heat pump technologies", "Heat pumps", ("CN", 11), ("JP", 2), ("CH", 2), 22, "CN codes"),
 ("Electricity grid technologies", "Onshore substations; Offshore substations", ("CN", 31), ("TR", 3), ("CH", 2), 52, "CN codes"),
 ("Electricity grid technologies", "Cables and lines for transmission/distribution and grid connection + electrical conductors", ("TR", 4), ("CH", 3), ("CN", 2), 16, "CN codes"),
 ("Electricity grid technologies", "Power transformers", ("TR", 9), ("CN", 6), ("CH", 2), 22, "CN codes"),
 ("Electricity grid technologies", "Switchgears; Electric cabinets; Busbar systems", ("NO", 5), ("CN", 5), ("TR", 5), 20, "CN codes"),
 ("Electricity grid technologies", "Circuit breakers", ("CH", 5), ("CN", 5), ("GB", 5), 25, "CN codes"),
 ("Electricity grid technologies", "Insulators", ("CN", 14), ("CH", 3), ("US", 2), 27, "CN codes"),
 ("Electricity grid technologies", "Disconnectors", ("CH", 7), ("KR", 2), None, 12, "CN codes"),
 ("Nuclear fuel cycle technologies", "Centrifuges", ("CH", 2), None, None, 3, "CN codes"),
 ("Hydropower technologies", "Hydro turbine systems", ("CN", 1), None, None, 2, "CN codes"),
 ("Hydropower technologies", "Hydro turbine runners + distributors with guide vanes", ("TR", 4), ("IN", 2), ("CH", 1), 10, "CN codes"),
 ("Transformative industrial technologies for decarbonisation", "Industrial induction heaters/furnaces", ("GB", 4), ("KR", 2), ("TR", 1), 11, "CN codes"),
 ("Transformative industrial technologies for decarbonisation", "Graphite or carbon electrodes for electric furnaces", ("CN", 15), ("IN", 8), ("JP", 2), 29, "CN codes"),
]

CODES = [
 ("PV technologies", "PV modules; PV cells", "8541 42 00; 8541 43 00", "26112240", ""),
 ("PV technologies", "PV inverters", "8504 40 85; 8504 40 86", "27904153; 27904155", ""),
 ("Solar thermal technologies", "Solar thermal systems", "8419 12 00", "27521400", ""),
 ("Onshore/offshore wind technologies", "Onshore wind turbines; Offshore wind turbines", "8502 31 00", "28112400", ""),
 ("Battery technologies", "Battery packs; Battery modules; Battery cells", "8507 60 00", "27202350", ""),
 ("Battery technologies", "Separators", "8507 90 30", "27202410", ""),
 ("Gravitational storage; Hydropower", "Pumped hydro storage; Hydro turbine systems", "8410 11 00; 8410 12 00; 8410 13 00", "28112200", ""),
 ("Heat pump technologies", "Heat pumps", "8418 61 00", "28251380", ""),
 ("Electricity grid technologies", "Onshore substations; Offshore substations",
  "8504 21 00; 8504 22 10; 8504 22 90; 8504 23 00; 8504 32 00; 8504 33 00; 8504 34 00; 8504 40 85; 8504 40 86; 8504 40 95; 8535 10 00; 8535 21 00; 8535 29 00; 8535 30 10; 8535 30 90; 8537 20 91; 8537 20 99; 8544 60 10; 8544 60 90",
  "27114120; 27114150; 27114180; 27114260; 27114330; 27114380; 27904153; 27904155; 27904170; 27121010; 27121020; 27121030; 27123203; 27123205; 27321400", ""),
 ("Electricity grid technologies", "Cables and lines; electrical conductors", "8544 60 10; 8544 60 90", "27321400", ""),
 ("Electricity grid technologies", "Power transformers", "8504 21 00; 8504 22 10; 8504 22 90; 8504 23 00; 8504 32 00; 8504 33 00; 8504 34 00",
  "27114120; 27114150; 27114180; 27114260; 27114330; 27114380", ""),
 ("Electricity grid technologies", "Switchgears; Electric cabinets; Busbar systems", "8537 20 91; 8537 20 99", "27123203; 27123205", ""),
 ("Electricity grid technologies", "Circuit breakers", "8535 10 00; 8535 21 00; 8535 29 00", "27121010; 27121020", ""),
 ("Electricity grid technologies", "Disconnectors", "8535 30 10; 8535 30 90", "27121030", ""),
 ("Electricity grid technologies", "Insulators", "8546 10 00; 8546 20 00; 8546 90 10; 8546 90 90", "23192500; 23431030; 27901230", ""),
 ("Nuclear fuel cycle technologies", "Centrifuges", "8401 20 00", "28993910", ""),
 ("Hydropower technologies", "Hydro turbine runners; Distributors with guide vanes", "8410 90 00", "28113200", ""),
 ("Transformative industrial technologies", "Industrial induction heaters/furnaces", "8514 20 10", "28211353", ""),
 ("Transformative industrial technologies", "Graphite or carbon electrodes for electric furnaces", "8545 11 00", "27901330", ""),
 ("PV technologies", "PV wafers or equivalent", "", "", "3818 00 10 11; 3818 00 10 19"),
 ("Onshore/offshore wind technologies", "Towers", "", "", "7308 20 00 11"),
]

# table, sub_category, final product, component, value share %
VALUE = [
 (5, "PV technologies", "Solar PV systems (with trackers)", "PV grade polysilicon", 5),
 (5, "PV technologies", "Solar PV systems (with trackers)", "PV grade silicon ingots or equivalent", 9),
 (5, "PV technologies", "Solar PV systems (with trackers)", "PV wafers or equivalent", 15),
 (5, "PV technologies", "Solar PV systems (with trackers)", "PV cells or equivalent", 28),
 (5, "PV technologies", "Solar PV systems (with trackers)", "Solar glass", 6),
 (5, "PV technologies", "Solar PV systems (with trackers)", "PV modules", 58),
 (5, "PV technologies", "Solar PV systems (with trackers)", "PV inverters", 13),
 (5, "PV technologies", "Solar PV systems (with trackers)", "PV trackers and their mounting structures", 19),
 (5, "PV technologies", "Solar PV systems (without trackers)", "PV grade polysilicon", 5),
 (5, "PV technologies", "Solar PV systems (without trackers)", "PV grade silicon ingots or equivalent", 10),
 (5, "PV technologies", "Solar PV systems (without trackers)", "PV wafers or equivalent", 17),
 (5, "PV technologies", "Solar PV systems (without trackers)", "PV cells or equivalent", 32),
 (5, "PV technologies", "Solar PV systems (without trackers)", "Solar glass", 7),
 (5, "PV technologies", "Solar PV systems (without trackers)", "PV modules", 67),
 (5, "PV technologies", "Solar PV systems (without trackers)", "PV inverters", 15),
 (5, "Solar thermal technologies", "Solar thermal systems", "Solar thermal collectors", 35),
 (5, "Solar thermal technologies", "Solar thermal systems", "Solar thermal absorbers", 20),
 (5, "Solar thermal technologies", "Solar thermal systems", "Solar glass", 10),
]
for comp, on, off in [("Nacelles (assembly)", 44, 40), ("Rotor hubs", 5, 6), ("Main, yaw and pitch bearings", 5, 5),
                      ("Direct drive and/or gearbox drivetrains (including generator)", 25, 24),
                      ("Permanent magnets of wind turbines", 1, 6), ("Gearboxes of wind turbines", 7, 0),
                      ("Blades", 26, 13), ("Towers", 25, 7)]:
    VALUE.append((6, "Onshore wind technologies", "Onshore wind turbines (geared)", comp, on))
    VALUE.append((6, "Offshore wind technologies", "Offshore wind turbines (direct drive)", comp, off))
VALUE.append((6, "Offshore wind technologies", "Offshore wind turbines (direct drive)", "Foundations / floaters", 34))
for comp, v in [("Battery packs", 100), ("Battery modules", 80), ("Battery cells", 70), ("Cathode active materials", 25),
                ("Anode active materials", 15), ("Electrolytes", 10), ("Separators", 10), ("Current collectors", 7),
                ("Battery management systems (BMS)", 5), ("Battery thermal management systems (BTMS)", 5)]:
    VALUE.append((7, "Battery technologies", "Batteries (value shares relative to battery pack)", comp, v))
for comp, v in [("Electrolytes", 60), ("Separators", 15), ("Collectors", 15), ("Electrode plates", 10)]:
    VALUE.append((7, "Electrochemical storage technologies", "Ultracapacitors / redox flow", comp, v))
for comp, v in [("Heat pumps", 100), ("Four-way valves", 3), ("Scroll compressors / heat pump rotary compressors", 25)]:
    VALUE.append((8, "Heat pump technologies", "Heat pumps", comp, v))
for fp, items in [("Alkaline electrolysers (AEL)", [("Stacks", 43), ("Separators", 4), ("Bipolar plates and end plates", 9), ("Electrodes", 18)]),
                  ("PEM electrolysers (PEMEL)", [("Stacks", 40), ("Membrane electrode assemblies / CCM", 14), ("Porous transport layers / GDL", 10), ("Bipolar plates and end plates", 9)]),
                  ("Solid-oxide electrolysers (SOEL)", [("Stacks", 14), ("Electrolytes and electrodes", 4), ("Interconnectors / meshes and end plates", 9)]),
                  ("PEM fuel cells (PEMFC)", [("Stacks", 62), ("Membrane electrode assemblies / CCM", 40), ("Porous transport layers / GDL", 6), ("Bipolar plates and end plates", 6)]),
                  ("Solid-oxide fuel cells (SOFC)", [("Stacks", 21), ("Electrolytes and electrodes", 4), ("Interconnectors / meshes and end plates", 8)])]:
    for comp, v in items:
        VALUE.append((9, "Hydrogen technologies", fp, comp, v))


SHARE_KEYS = {
 "Solar PV systems": "pv_systems", "PV modules + PV cells or equivalent": "pv_modules_cells", "PV inverters": "pv_inverters",
 "PV wafers or equivalent": "pv_wafers", "Solar thermal systems": "solar_thermal",
 "Onshore wind turbines; Offshore wind turbines": "wind_turbines", "Towers": "wind_towers",
 "Permanent magnets of wind turbines": "wind_magnets", "Battery packs; Battery modules; Battery cells": "li_ion_batteries",
 "Separators": "battery_separators", "Anode active materials": "anode_active_materials", "Pumped hydro storage": "hydro_turbines",
 "Heat pumps": "heat_pumps", "Onshore substations; Offshore substations": "substations",
 "Cables and lines for transmission/distribution and grid connection + electrical conductors": "hv_cables",
 "Power transformers": "power_transformers", "Switchgears; Electric cabinets; Busbar systems": "switchgear",
 "Circuit breakers": "circuit_breakers", "Insulators": "insulators", "Disconnectors": "disconnectors",
 "Centrifuges": "centrifuges", "Hydro turbine systems": "hydro_turbines",
 "Hydro turbine runners + distributors with guide vanes": "hydro_turbine_parts",
 "Industrial induction heaters/furnaces": "induction_furnaces",
 "Graphite or carbon electrodes for electric furnaces": "graphite_electrodes",
}
CODE_KEYS = {
 "PV modules; PV cells": "pv_modules_cells", "PV inverters": "pv_inverters", "Solar thermal systems": "solar_thermal",
 "Onshore wind turbines; Offshore wind turbines": "wind_turbines", "Battery packs; Battery modules; Battery cells": "li_ion_batteries",
 "Separators": "battery_separators", "Pumped hydro storage; Hydro turbine systems": "hydro_turbines", "Heat pumps": "heat_pumps",
 "Onshore substations; Offshore substations": "substations", "Cables and lines; electrical conductors": "hv_cables",
 "Power transformers": "power_transformers", "Switchgears; Electric cabinets; Busbar systems": "switchgear",
 "Circuit breakers": "circuit_breakers", "Disconnectors": "disconnectors", "Insulators": "insulators",
 "Centrifuges": "centrifuges", "Hydro turbine runners; Distributors with guide vanes": "hydro_turbine_parts",
 "Industrial induction heaters/furnaces": "induction_furnaces",
 "Graphite or carbon electrodes for electric furnaces": "graphite_electrodes",
 "PV wafers or equivalent": "pv_wafers", "Towers": "wind_towers",
}


def cc(x):
    return ("", "") if x is None else x


def main():
    rows = []
    for sub, item, t1, t2, t3, allp, method in SHARES:
        (c1, s1), (c2, s2), (c3, s3) = cc(t1), cc(t2), cc(t3)
        rows.append(dict(item_key=SHARE_KEYS[item], year=2023, sub_category=sub, item=item, top1_country=c1, top1_share_pct=s1,
                         top2_country=c2, top2_share_pct=s2, top3_country=c3, top3_share_pct=s3,
                         share_all_third_countries_pct=allp, method=method, source=SRC + ", Tables 1-2, pp. 3-8"))
    write("c9034_supply_shares.csv", rows)
    write("c9034_codes.csv", [dict(item_key=CODE_KEYS[i], sub_category=s, item=i, cn_codes=cn, prodcom_codes=pc, taric_codes=ta,
                                   source=SRC + (", Table 4, p. 20" if ta else ", Table 3, pp. 17-19"))
                              for s, i, cn, pc, ta in CODES])
    write("c9034_value_shares.csv", [dict(table=t, sub_category=s, final_product=f, component=c, value_share_pct=v,
                                          note="JRC reference values 2023; cumulative (shares can sum > 100%)",
                                          source=SRC + f", Table {t}, pp. 21-24") for t, s, f, c, v in VALUE])
    print(len(rows), "share rows;", len(CODES), "code rows;", len(VALUE), "value-share rows")


def write(name, rows):
    with open(OUT / name, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)


if __name__ == "__main__":
    main()
