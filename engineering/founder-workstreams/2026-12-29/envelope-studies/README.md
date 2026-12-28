# PUI89 Preliminary Vehicle / Machine Envelope Studies v0.1

**Date:** 2026-12-29  
**Status:** PARAMETRIC ENVELOPE STUDIES / NOT FROZEN / NOT FOR MANUFACTURE  
**Purpose:** Recover existing preliminary package ranges from product manufacturing briefs and create reproducible 3D/2D envelope references without inventing missing hardpoints or component geometry.

## Package contents

| Product | 3D source | 2D view | OpenSCAD output bounds |
|---|---|---|---|
| AI Global SUV | PUI89_GLOBAL_SUV_PRELIM_ENVELOPE_STUDY_V0_1.scad | PUI89_GLOBAL_SUV_PRELIM_ENVELOPE_STUDY_V0_1.svg | 4,875 × 1,940 × 1,800 mm |
| Step-Through Scooter | PUI89_STEP_THROUGH_SCOOTER_PRELIM_ENVELOPE_STUDY_V0_1.scad | PUI89_STEP_THROUGH_SCOOTER_PRELIM_ENVELOPE_STUDY_V0_1.svg | 2,000 × 730 × 1,200 mm |
| Coconut Harvest AI | PUI89_COCONUT_CRAWLER_BASE_ENVELOPE_STUDY_V0_1.scad | PUI89_COCONUT_CRAWLER_BASE_ENVELOPE_STUDY_V0_1.svg | 2,600 × 3,200 × 1,800 mm including stabilizer-width datum |

All OpenSCAD source models were exported using OpenSCAD 2021.01. STL meshes were watertight. SVG files parsed successfully as XML.

| Product | Watertight | Disconnected mesh components | Verified STL bounds |
|---|---|---:|---|
| SUV | Yes | 7 | 4,875 × 1,940 × 1,800 mm |
| Scooter | Yes | 10 | 2,000 × 730 × 1,200 mm |
| Coconut carrier/stabilizer study | Yes | 3 | 2,600 × 3,200 × 1,800 mm (includes stabilizer-width gauge) |

These are local tool checks, not GitHub Actions checks.

## SUV — preliminary range and midpoint

Source: https://github.com/Pui89/PUI89-AI-Global-SUV/blob/main/docs/PUI89_GLOBAL_MANUFACTURING_DESIGN_BRIEF_V1.0.md

| Parameter | Existing study range | Model default |
|---|---:|---:|
| Overall length | 4,800–4,950 mm | 4,875 mm |
| Body width (mirrors excluded) | 1,900–1,980 mm | 1,940 mm |
| Overall height | 1,750–1,850 mm | 1,800 mm |
| Wheelbase | 2,850–2,950 mm | 2,900 mm |
| Ground clearance | 220–250 mm | 235 mm |
| GVWR | 2,700 kg target | Not modelled |
| Payload | 500 kg target | Not modelled |

**Unresolved:** track, tyre, front/rear overhang distribution, approach/departure/breakover, H-points, cargo volume, powertrain envelopes, axle loads, curb mass, CoG, battery, cooling, crash structures and body surfaces. The axle reference planes are placed symmetrically only to visualize wheelbase; actual axle station coordinates and overhangs are not approved. The 700 mm wading objective is a separate unvalidated target, not ground clearance and not a safe-crossing instruction.

## Scooter — preliminary range and midpoint

Source: https://github.com/Pui89/AI-Step-Through-Scooter/blob/main/docs/PUI89_GLOBAL_MANUFACTURING_DESIGN_BRIEF_V1.0.md

| Parameter | Existing study range | Model default |
|---|---:|---:|
| Overall length | 1,950–2,050 mm | 2,000 mm |
| Handlebar width | 700–760 mm | 730 mm |
| Overall height | 1,150–1,250 mm | 1,200 mm |
| Wheelbase | 1,350–1,420 mm | 1,385 mm |
| Seat height | 760–800 mm | 780 mm |
| Ground clearance | 150–180 mm | 165 mm |
| Payload | 150 kg including rider/passenger/cargo target | Not modelled or rated |

**Unresolved:** axle station/overhang distribution, tyre size, track, frame hardpoints, floorboard, rider anthropometry, engine, motor-generator, transmission, fuel tank, battery/BMS, suspension, brakes and mass/CoG. Axle reference planes are symmetric visualization aids only. The 200 mm water-exposure target remains unvalidated and is not a water rating. Rider control of steering, throttle and braking is preserved.

## Coconut Harvest AI — preliminary carrier envelope and reach separation

Source: https://github.com/Pui89/Coconut-Harvest-AI/blob/main/docs/PUI89_GLOBAL_MANUFACTURING_DESIGN_BRIEF_V1.0.md

| Parameter | Existing study range | Model default |
|---|---:|---:|
| Stowed transport length | 2,400–2,800 mm | 2,600 mm |
| Stowed transport width | 1,350–1,600 mm | 1,475 mm |
| Stowed transport height | 1,650–1,950 mm | 1,800 mm |
| Crawler contact width per track | 250–350 mm | 300 mm |
| Ground clearance | 350–500 mm | 425 mm |
| Deployed stabilizer footprint width | 2,800–3,600 mm | 3,200 mm |

**Reach reconciliation:** the existing manufacturing brief sets 8–12 m as the first practical reach-sizing study; 0–20 m is a later target; 20–30 m is long-term research. The founder's requested 15 m vs 20 m comparison is retained as a trade-study question, not a replacement of the earlier 8–12 m baseline. Orchard spacing of 5–7 m is an access context, not a boom-reach specification. The 0–30 m visual research strata are not mechanical reach.

**Unresolved:** tree/bunch height distribution, bunch mass and CoG, boom section geometry, actuator forces, boom deflection/buckling/fatigue, wind limits, soil bearing, stabilizer reactions, overturning margin, end-effector/cutting loads, bunch retention, power, transport compliance and recovery. No boom is modeled. The stabilizer-width datum is a gauge only, not an outrigger structure or load-bearing design.

## First-order engineering screening calculations

These are arithmetic screens from current target ranges only. They are not design allowables, ratings, component specifications or safety evidence.

| Product | Screening calculation | Result | Boundary |
|---|---|---:|---|
| AI HOME | Static wheel load = m × g / 4 for 4–6 kg complete mass | 9.81–14.71 N per wheel | Assumes level ground and equal load share; no acceleration, obstacle, payload or dynamic factor. |
| AI NOMAD | 10 kg complete-mass ceiling minus 8–9 kg empty-mass target | 1–2 kg payload headroom | Only if empty mass includes battery and installed hardware. Confirm the mass definition. |
| AI NOMAD | Current cargo placeholder = 338 × 238 × 490 mm | 39.42 L gross placeholder | Not a measured cavity or net usable volume. It is close to the 35–40 L usable-storage target; internal components and structure may reduce net volume. |
| Sentinel | 18–22 kg complete mass × g / 4 feet | 44.13–53.94 N per foot | If complete mass includes payload and load is equal/static. |
| Sentinel | (18–22 kg base mass + 2–4 kg payload) × g / 4 feet | 49.03–63.74 N per foot | Alternative interpretation if payload is additional. The mass/payload definition must be reconciled before actuator or foot sizing. |
| AI Global SUV | 2,700 kg GVWR target − 500 kg payload target | 2,200 kg implied curb-mass budget | Arithmetic only, assuming payload includes occupants/cargo and both targets use consistent definitions. |
| Step-Through Scooter | Combined rider/passenger/cargo payload study target | 150 kg | No curb mass/GVWR target is supplied here; axle loads and tyre/brake sizing cannot be derived. |
| Coconut Harvest AI | 3,200 mm midpoint deployed stabilizer width / 1,475 mm midpoint transport width | 2.17× width ratio | Width-gauge comparison only; no stabilizer reactions, support geometry or overturning margin is established. |

## Validation method and limits

- OpenSCAD CLI: 2021.01; each SCAD file exported to STL.
- Mesh inspection: trimesh; watertightness and bounding boxes checked.
- SVG validation: Python XML parser.
- No FreeCAD master assembly, STEP AP242, GD&T, FEA, full mass/CoG model, component fit, strength, dynamics, stability, ingress, safety or physical prototype validation is claimed. The first-order arithmetic screens above are not substitutes for those analyses.
- No component is selected. All product BOM lines remain HOLD pending exact manufacturer/MPN, datasheet, price/date, mass, material, lifecycle, COO, manufacturing site, beneficial ownership/control, certification and commercial-rights evidence.
- ZCOR-6 remains mandatory: no China-origin parts/materials/equipment/manufacturing inputs and no Chinese ownership/control/JVs/strategic partners. Unknown evidence remains HOLD.

## Next gates

1. SUV: confirm whether the preliminary envelope range is still the controlling package study; define track, axle stations, overhangs, H-points, tyre, mass/axle loads and RWD Full HEV package.
2. Scooter: confirm the preliminary envelope range; define track, wheel/tyre, frame hardpoints, rider package, floorboard, engine/MG/transmission and mass/CoG.
3. Coconut: field-survey orchard access and bunch height/mass/CoG; compare 8–12 m, 15 m and 20 m reach cases; calculate boom loads, wind, soil bearing, stabilizer reactions and overturning margin before modeling a boom.
4. Only after those gates: convert envelope studies into component-aware assemblies, then drawings/GD&T and manufacturing handoff.

**Release statement:** These are parametric envelope references derived from existing preliminary product brief ranges. They are not approved product dimensions, finished product CAD, engineering release, safety proof or manufacturing drawings.
