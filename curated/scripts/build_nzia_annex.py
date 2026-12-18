"""Transcription of the NZIA component lists into machine-readable CSVs.

Sources (transcribed by hand from the Official Journal PDFs, 18.12.2026):
- Delegated Regulation (EU) 2025/1463, Annex (replaces Annex of Reg. (EU) 2024/1735) – OJ L 28.7.2025
- Implementing Regulation (EU) 2025/1178, Annex (main specific components) – OJ L 18.6.2025
- Reg. (EU) 2024/1735 Art. 4(1) (the 19 categories)
"""
import csv
from pathlib import Path

OUT = Path(__file__).resolve().parents[1]

# (letter, category, annex pages 1463, [ (sub_category, [final products], [ (component, main_1178) ]) ])
Y, N = True, False
ANNEX = [
 ("a", "Solar technologies", "3", [
  ("Photovoltaic (PV) technologies", ["Solar PV systems"], [
    ("PV grade polysilicon", Y), ("PV grade silicon ingots or equivalent", Y), ("PV wafers or equivalent", Y),
    ("PV cells or equivalent", Y), ("Solar glass", Y), ("PV encapsulants", N), ("PV ribbons", N), ("PV backsheets", N),
    ("PV connectors", N), ("PV junction boxes", N), ("PV modules", Y), ("PV inverters", Y),
    ("PV trackers and their mounting structures", Y)]),
  ("Solar thermal electric technologies", ["Concentrated solar power (CSP) plants"], [
    ("CSP reflectors", Y), ("CSP trackers and their mounting structures", Y), ("CSP receivers (point or line)", Y)]),
  ("Solar thermal technologies", ["Solar thermal systems"], [
    ("Solar thermal collectors (flat-plate, evacuated tube, concentrating, air)", Y), ("Solar thermal absorbers", Y),
    ("Solar glass", Y), ("Solar thermal trackers and their mounting structures", Y)]),
  ("Other solar technologies", ["PV-thermal collectors (PVT)"], []),
 ]),
 ("b", "Onshore wind and offshore renewable technologies", "3-4", [
  ("Onshore wind technologies", ["Onshore wind turbines"], [
    ("Nacelles (assembly)", Y), ("Yaw systems", N), ("Pitch systems", N), ("Rotor hubs", Y),
    ("Main, yaw and pitch bearings", Y), ("Yaw brakes", N), ("Rotor brakes", N),
    ("Direct drive and/or gearbox drivetrains (including generator)", Y), ("Permanent magnets of wind turbines", Y),
    ("Gearboxes of wind turbines", Y), ("Blades", Y), ("Towers", Y)]),
  ("Offshore wind technologies", ["Offshore wind turbines"], [
    ("Nacelles (assembly)", Y), ("Yaw systems", N), ("Pitch systems", N), ("Rotor hubs", Y),
    ("Main, yaw and pitch bearings", Y), ("Yaw brakes", N), ("Rotor brakes", N),
    ("Direct drive and/or gearbox drivetrains (including generator)", Y), ("Permanent magnets of wind turbines", Y),
    ("Gearboxes of wind turbines", Y), ("Blades", Y), ("Towers", Y), ("Foundations / floaters", Y)]),
  ("Other offshore renewable technologies", ["Tidal stream energy technologies", "Wave energy technologies"], []),
 ]),
 ("c", "Battery and energy storage technologies", "4-5", [
  ("Battery technologies", ["Batteries"], [
    ("Battery packs", Y), ("Battery modules", Y), ("Battery cells", Y), ("Cathode active materials", Y),
    ("Anode active materials", Y), ("Electrolytes", Y), ("Separators", Y), ("Binders", N),
    ("Current collectors (thin copper, aluminium, nickel and carbon foils)", Y),
    ("Battery management systems (BMS)", Y), ("Battery thermal management systems (BTMS)", Y)]),
  ("Electrochemical storage technologies", ["Ultracapacitors / supercapacitors", "Redox flow energy storage"], [
    ("Electrolytes", Y), ("Separators", Y), ("Collectors", Y), ("Electrode plates", Y)]),
  ("Gravitational storage technologies", ["Pumped hydro storage"], [
    ("Reversible hydro turbines and pump runners", Y), ("Distributors with guide vanes", Y),
    ("Large hydro butterfly valves", N), ("Large hydro spherical valves", N), ("Large hydro hollow-jet discharge valves", N)]),
  ("Thermal energy storage technologies", ["Thermal energy storage systems"], [
    ("Sensible and latent heat storage mediums (incl. phase-change materials, molten salts)", Y),
    ("Thermochemical storage materials", Y)]),
  ("Compressed / liquefied gas energy storage technologies", ["Compressed air energy storage", "Liquid air energy storage"], []),
  ("Other energy storage technologies", ["Flywheel energy storage"], [("Flywheel rotors", Y)]),
 ]),
 ("d", "Heat pumps and geothermal energy technologies", "5", [
  ("Heat pump technologies", ["Heat pumps"], [
    ("Heat pumps", Y), ("Four-way valves", Y), ("Scroll compressors / heat pump rotary compressors", Y)]),
  ("Geothermal energy technologies", ["Geothermal power plants", "Geothermal direct use systems"], [
    ("Heat exchangers resistant to geothermal corrosive operating conditions", Y),
    ("Submersible pumps resistant to geothermal corrosive operating conditions", Y), ("Brine re-injection pumps", N)]),
 ]),
 ("e", "Hydrogen technologies", "5-7", [
  ("Electrolysers", ["Alkaline electrolysers (AEL)"], [
    ("Stacks", Y), ("Separators (diaphragm or membranes for water electrolysis)", Y), ("Bipolar plates and end plates", Y),
    ("Electrodes", Y), ("Electrocatalysts optimised for electrolysers", N),
    ("Frames and casing for electrolyser stacks assembly", N), ("Gaskets / sealants", N)]),
  ("Electrolysers", ["Proton exchange membrane electrolysers (PEMEL)"], [
    ("Stacks", Y), ("Membrane electrode assemblies (3-layer) / catalyst-coated membranes", Y),
    ("Porous transport layers / gas diffusion layers", Y), ("Bipolar plates and end plates", Y),
    ("Electrocatalysts optimised for electrolysers", N), ("Frames and casing for electrolyser stacks assembly", N),
    ("Gaskets / sealants", N)]),
  ("Electrolysers", ["Anion exchange membrane electrolysers (AEMEL)"], [
    ("Stacks", Y), ("Membrane electrode assemblies (3-layer) / catalyst-coated membranes", Y),
    ("Porous transport layers / gas diffusion layers", Y), ("Bipolar plates and end plates", Y),
    ("Electrocatalysts optimised for electrolysers", N), ("Gaskets / sealants", N),
    ("Frames and casing for electrolyser stacks assembly", N)]),
  ("Electrolysers", ["Solid-oxide electrolysers (SOEL)"], [
    ("Stacks", Y), ("Electrolytes and electrodes", Y), ("High-temperature gaskets / sealings", Y),
    ("Interconnectors / meshes and end plates", Y), ("Electrocatalysts optimised for electrolysers", N),
    ("Contact layers", N), ("Frames and casing for electrolyser stacks assembly", N)]),
  ("Hydrogen fuel cells", ["Proton exchange membrane fuel cells (PEMFC)"], [
    ("Stacks", Y), ("Membrane electrode assemblies (3-layer) / catalyst-coated membranes", Y),
    ("Porous transport layers / gas diffusion layers", Y), ("Bipolar plates and end plates", Y), ("Gaskets / sealants", N),
    ("Electrocatalysts optimised for fuel cells", N), ("Frames and casing for fuel cell stacks assembly", N)]),
  ("Hydrogen fuel cells", ["Solid-oxide fuel cells (SOFC)"], [
    ("Stacks", Y), ("Electrolytes and electrodes", Y), ("High-temperature gaskets / sealants", Y),
    ("Interconnectors / meshes and end plates", Y), ("Contact layers", N),
    ("Electrocatalysts optimised for fuel cells", N), ("Frames and casing for fuel cell stacks assembly", N)]),
  ("Other hydrogen technologies", ["Hydrogen transmission and distribution networks"], [
    ("Hydrogen compressors", Y), ("Hydrogen refuelling stations", Y),
    ("Pipelines for hydrogen transmission and distribution", Y), ("Hydrogen sensors", N), ("Hydrogen valves", N)]),
  ("Other hydrogen technologies", ["Hydrogen storage facilities"], [
    ("Onboard hydrogen storage tanks", Y), ("Hydrogen on-tank valves", N), ("Hydrogen stationary storage tanks", Y)]),
  ("Other hydrogen technologies", ["Plants for conversion and extraction of hydrogen into and from ammonia"], [
    ("Ammonia crackers", Y)]),
 ]),
 ("f", "Sustainable biogas and biomethane technologies", "7", [
  ("Sustainable biogas technologies", ["Sustainable biogas plants"], [
    ("Anaerobic digesters / fermentation tanks", Y), ("Enzymes and microorganisms for sustainable biogas production", N),
    ("Catalysts for sustainable biogas production", N)]),
  ("Sustainable biomethane technologies", ["Sustainable biomethane plants"], [
    ("Anaerobic digesters / fermentation tanks", Y),
    ("Enzymes and microorganisms for sustainable biomethane production", N), ("Biomethane upgrading units", Y),
    ("Catalysts for sustainable biomethane production", N)]),
 ]),
 ("g", "CCS technologies", "8", [
  ("Carbon capture technologies", ["Absorption capture", "Adsorption capture", "Membranes capture",
                                   "Solid cycles capture", "Cryogenics capture", "Direct air capture"], [
    ("Solvents optimised for carbon capture", N), ("Sorbents optimised for carbon capture", N), ("CO2 compressors", Y)]),
  ("Carbon storage technologies", [], []),
 ]),
 ("h", "Electricity grid technologies", "8-9", [
  ("Electricity grid technologies", ["Onshore substations", "Offshore substations"], [
    ("Cables and lines for transmission and distribution and grid connection (overhead, underground, undersea, HVDC/HVAC)", Y),
    ("Switchgears", Y), ("Circuit breakers", Y), ("Protection relays", Y), ("Power transformers", Y),
    ("Disconnectors", Y), ("Insulators", N), ("Surge arrestors", N), ("Capacitors", N), ("Reactors", N),
    ("Busbar systems", Y), ("Electric cabinets", Y), ("Offshore substations", Y), ("Inverters", Y), ("Converters", Y)]),
  ("Electricity grid technologies", ["Electricity transmission and distribution towers"], [
    ("Electricity transmission and distribution towers", Y),
    ("Electrical conductors (incl. advanced conductors and high-temperature superconductors)", Y),
    ("Insulators", Y), ("Surge arrestors", N), ("Busbar systems", N)]),
  ("Electricity grid technologies", ["Cables, lines and associated accessories for transmission, distribution and grid connection"], [
    ("Cables and lines for transmission and distribution and grid connection (overhead, underground, undersea, HVDC/HVAC)", Y),
    ("Cable accessories (joints, terminations, connectors)", N),
    ("Electrical conductors (incl. advanced conductors and high-temperature superconductors)", Y), ("Insulators", Y)]),
  ("Electricity grid technologies", ["Power transformers"], [
    ("Power transformers", Y), ("Transformer cores", Y), ("Transformer windings", Y), ("Transformer tap changers", Y)]),
  ("Electric charging technologies for transport", ["Electric vehicle supply equipment", "Electric road systems",
     "Shore-side electricity supply equipment", "Overhead contact lines", "Electric air transport supply equipment"], [
    ("Electric vehicle supply equipment", Y), ("Electric vehicle charging connectors", N),
    ("Shore-side electricity supply equipment", Y), ("Electric air transport supply equipment", Y),
    ("Electric air transport charging connectors", N)]),
  ("Technologies to digitalise the grid and other electricity grid technologies", [
     "High- and medium-voltage power electronics equipment and components (incl. DC technology)",
     "Flexible alternating current transmission system (FACTS) technologies",
     "Smart meters / advanced metering and control infrastructures"], [
    ("High- and medium-voltage power electronics equipment and components (incl. DC technology)", Y),
    ("FACTS technologies", Y), ("Substation automation systems", N),
    ("Smart meters / advanced metering and control infrastructures", Y)]),
 ]),
 ("i", "Nuclear fission energy technologies", "10", [
  ("Nuclear fission energy technologies", ["Nuclear fission power plants"], [
    ("Control rods and other neutron poison systems", N), ("Core catcher", N), ("Control rod drive mechanisms", N),
    ("Fuel elements", Y), ("Reactor vessels", Y), ("Reactor internals", N),
    ("Coolant/moderator and related purification systems", N), ("Pressurisers", N),
    ("Reactor coolant pumps / gas circulators", N), ("Primary piping and valves", Y), ("Steam turbines", Y),
    ("Steam generators", Y), ("Nuclear heat exchangers", N), ("Secondary system components", N), ("Safety systems", Y),
    ("Monitoring, instrumentation and control systems", Y), ("Refuelling machines", N),
    ("Nuclear measurement and detection systems", N), ("Other components subject to nuclear safety codes and standards", N)]),
  ("Nuclear fuel cycle technologies", ["Nuclear fuel cycles"], [
    ("Centrifuges", Y), ("Gas handling and flow control systems", Y), ("Chemical processing equipment", Y),
    ("Waste vitrification equipment", Y), ("Transportation, storage and disposal cylinders, containers and casks", Y),
    ("Heavy water", Y), ("Safety systems", Y), ("Monitoring, instrumentation and control systems", Y),
    ("Other components subject to nuclear safety codes and standards", N)]),
 ]),
 ("j", "Sustainable alternative fuels technologies", "10-11", [
  ("Sustainable alternative fuels technologies", ["Sustainable alternative fuels plants"], [
    ("Catalysts for sustainable alternative fuels production", N),
    ("Enzymes and microorganisms for sustainable alternative fuels production", N),
    ("Reactors converting biomass / recycled carbon fuels into bio-intermediates and/or syngas", Y),
    ("Reactors and post-treatment units converting bio-intermediates / syngas / recycled carbon fuels into sustainable alternative fuels", Y)]),
 ]),
 ("k", "Hydropower technologies", "11", [
  ("Hydropower technologies", ["Hydro turbine systems"], [
    ("Hydro turbine runners", Y), ("Distributors with guide vanes", Y), ("Large hydro butterfly valves", N),
    ("Large hydro spherical valves", N), ("Large hydro hollow-jet discharge valves", N)]),
 ]),
 ("l", "Other renewable energy technologies", "11", [
  ("Osmotic energy technologies", [], []),
  ("Ambient energy technologies (other than heat pumps)", [], []),
  ("Biomass technologies", ["Pellet mills", "Briquetting presses"], [("Pellet dies", Y), ("Briquetting compaction chambers", Y)]),
  ("Landfill gas technologies", [], []),
  ("Sewage treatment plant gas technologies", [], []),
  ("Other renewable energy technologies", [], []),
 ]),
 ("m", "Energy system-related energy efficiency technologies", "11-12", [
  ("Energy system-related energy efficiency technologies", ["Energy management systems (EMS)",
     "Building automation systems (BAS)", "Automated demand response (ADR)", "Variable speed drives",
     "Organic Rankine cycle (ORC) power systems"], [
    ("Energy management systems (EMS)", Y), ("Building automation systems (BAS)", Y),
    ("Automated demand response (ADR)", Y), ("Variable speed drives", Y), ("ORC turbines", Y)]),
  ("Heat and cold grid technologies", ["Heating and cooling distribution system pipework"], [("Pipe fitters and couplers", N)]),
  ("Other energy system-related energy efficiency technologies", [], []),
 ]),
 ("n", "Renewable fuels of non-biological origin technologies", "12", [
  ("Renewable fuels of non-biological origin (RFNBO) technologies", ["RFNBO plants"], [
    ("Reactors to convert H2 and CO2 or N2 into syngas or alcohols", Y),
    ("Reactors to convert syngas or alcohols into RFNBO", Y),
    ("Catalysts, enzymes and microorganisms for RFNBO production", N)]),
 ]),
 ("o", "Biotech climate and energy solutions", "12-13", [
  ("Biotech climate and energy solutions", ["Microorganisms and microbial strains (feedstock pretreatment and conversion)",
     "Enzymes (feedstock pretreatment and conversion, catalysis)", "Biopolymers"], [
    ("Microorganisms and microbial strains (feedstock pretreatment and conversion)", Y),
    ("Enzymes (feedstock pretreatment and conversion, catalysis)", Y), ("Biopolymers", Y)]),
 ]),
 ("p", "Transformative industrial technologies for decarbonisation", "13", [
  ("Transformative industrial technologies for decarbonisation", ["Electric arc furnaces",
     "Hydrogen-ready direct-reduced iron reactors", "Submerged arc furnaces", "Open slag bath furnaces",
     "Flash calciners", "Industrial electric boilers", "Industrial induction heaters / furnaces",
     "Industrial infrared heaters / furnaces", "Industrial microwave heaters / furnaces",
     "Industrial radio-wave heaters / furnaces", "Industrial resistive heaters / furnaces"], [
    ("Graphite or carbon electrodes for electric furnaces", Y), ("Flash calciners", Y), ("Industrial electric boilers", Y),
    ("Industrial induction heaters / furnaces", Y), ("Industrial induction coils", Y),
    ("Industrial infrared heaters / furnaces", Y), ("Industrial infrared emitters", Y),
    ("Industrial microwave heaters / furnaces", Y), ("Industrial magnetrons", Y),
    ("Industrial radio-wave heaters / furnaces", Y), ("Radio frequency generators", Y),
    ("Industrial resistive heaters / furnaces", Y), ("Molybdenum electrodes for electric furnaces", Y)]),
 ]),
 ("q", "CO2 transport and utilisation technologies", "14", [
  ("CO2 transport technologies", ["CO2 transport infrastructure"], [("CO2 compressors", Y)]),
  ("CO2 utilisation technologies", ["Thermochemical utilisation", "Electrochemical utilisation"], [
    ("Catalysts tailored for CO2 conversion processes", N), ("CO2 electrolysers", Y)]),
 ]),
 ("r", "Wind propulsion and electric propulsion technologies for transport", "14", [
  ("Wind propulsion technologies", ["Flettner rotors", "Suction wing sails", "Towing kites", "Rigid and semi-rigid wing sails"], []),
  ("Electric propulsion technologies", ["Electric propulsion systems for road and off-road transport",
     "Electric propulsion systems for rail transport", "Electric propulsion systems for waterborne transport",
     "Electric propulsion systems for air transport"], [
    ("Transport propulsion electric motors", Y), ("Permanent magnets of transport electric motors", Y),
    ("Transport battery packs", Y), ("Transport fuel cells", Y), ("Transport inverters", Y),
    ("Electric propulsion high voltage power distribution units", Y), ("Onboard chargers", Y), ("Charge ports", N),
    ("Onboard hydrogen storage tanks", Y), ("Current collectors (incl. pantographs)", N)]),
 ]),
 ("s", "Nuclear technologies not covered under previous categories", "14", [
  ("Other nuclear technologies (such as nuclear fusion technologies)", [], []),
 ]),
]

SRC_1463 = "Delegated Reg. (EU) 2025/1463, Annex, OJ L 28.7.2025, p. {p}"
SRC_1178 = "Implementing Reg. (EU) 2025/1178, Annex, OJ L 18.6.2025"


def main():
    comp_rows, fp_rows = [], []
    for letter, cat, pages, subs in ANNEX:
        for sub, fps, comps in subs:
            fp_group = "; ".join(fps)
            for fp in fps:
                fp_rows.append(dict(nzia_letter=letter, nzia_category=cat, sub_category=sub, final_product=fp,
                                    has_listed_components=bool(comps), source=SRC_1463.format(p=pages)))
            if not comps:
                comp_rows.append(dict(nzia_letter=letter, nzia_category=cat, sub_category=sub, final_products=fp_group,
                                      component="", main_component_1178="", node_note="no components listed in Annex",
                                      source=SRC_1463.format(p=pages)))
            for c, main in comps:
                comp_rows.append(dict(nzia_letter=letter, nzia_category=cat, sub_category=sub, final_products=fp_group,
                                      component=c, main_component_1178="yes" if main else "no", node_note="",
                                      source=SRC_1463.format(p=pages) + ("; " + SRC_1178 if main else "")))
    for name, rows in (("nzia_components.csv", comp_rows), ("nzia_final_products.csv", fp_rows)):
        with open(OUT / name, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            w.writeheader(); w.writerows(rows)
    comps = [r for r in comp_rows if r["component"]]
    main = [r for r in comps if r["main_component_1178"] == "yes"]
    print(f"categories: {len({r['nzia_letter'] for r in comp_rows})}, sub-categories: "
          f"{len({(r['nzia_letter'], r['sub_category']) for r in comp_rows})}, final products: {len(fp_rows)}, "
          f"component rows (1463): {len(comps)}, of which main (1178): {len(main)}, "
          f"unique component names: {len({r['component'] for r in comps})}")
    # cross-check with the '230 final products and main specific components' cited in C/2025/3236 p. 11
    fp_with_1178 = [r for r in fp_rows]
    print("final products + main component rows (1178 logic):", len(fp_with_1178) + len(main))


if __name__ == "__main__":
    main()
