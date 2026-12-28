# PUI89 Founder Workstream Execution Register — 2026-12-29

**Scope:** Founder-assigned product concept/architecture, CAD 3D/2D, engineering specifications and BOM/component selection for all six active products.  
**Status:** Active execution baseline. All six product PRs remain DRAFT / OPEN / UNMERGED.

## Master status

| Product | Concept / architecture | CAD 3D / 2D | Engineering specifications | BOM / component selection |
|---|---|---|---|---|
| AI HOME | IN_PROGRESS | IN_PROGRESS — exact SCAD export/mesh verified | IN_PROGRESS | HOLD |
| AI NOMAD Series 01 | IN_PROGRESS | IN_PROGRESS — exact SCAD export/mesh verified | IN_PROGRESS | HOLD |
| Sentinel | IN_PROGRESS | IN_PROGRESS — exact SCAD export/mesh verified | IN_PROGRESS | HOLD |
| AI Global SUV | IN_PROGRESS | IN_PROGRESS — preliminary envelope study verified; component package open | IN_PROGRESS | HOLD |
| Step-Through Scooter | IN_PROGRESS | IN_PROGRESS — preliminary envelope study verified; component package open | IN_PROGRESS | HOLD |
| Coconut Harvest AI | IN_PROGRESS | IN_PROGRESS — carrier envelope study verified; boom/stability package open | IN_PROGRESS | HOLD |

The central execution register contains 24 rows (four Founder responsibilities × six products). Current statuses: 18 IN_PROGRESS and 6 HOLD. HOLD is intentional where creating geometry or selecting parts without evidence would be unsafe or misleading.

## Draft PRs

- [AI HOME #183](https://github.com/Pui89/AI-Home-Safety-Robot/pull/183)
- [AI NOMAD #214](https://github.com/Pui89/AI-Mobile-Assistant-Robot/pull/214)
- [Sentinel #317](https://github.com/Pui89/PUI89-All-Terrain-Inspection-Robot/pull/317)
- [AI Global SUV #197](https://github.com/Pui89/PUI89-AI-Global-SUV/pull/197)
- [Step-Through Scooter #182](https://github.com/Pui89/AI-Step-Through-Scooter/pull/182)
- [Coconut Harvest AI #440](https://github.com/Pui89/Coconut-Harvest-AI/pull/440)

## CAD verification — exact branch source

OpenSCAD 2021.01 was run against SCAD source fetched from each PR branch. For each file, the local Git blob SHA-1 matched the GitHub blob SHA-1 before export.

| Product | Branch source blob SHA-1 | STL result | Watertight | Connected mesh components | Exported bounds |
|---|---|---|---|---:|---|
| AI HOME | `9502c60f03909dba9da51f7affbbca63e7e67181` | PASS | Yes | 7 | 260 × 315 × 307 mm |
| AI NOMAD | `faf3ec5ad04636ddc1ef1b189a71a4967afbc2a9` | PASS | Yes | 6 | 350 × 250 × 550 mm |
| Sentinel | `c32007501214f4756dddef89f30bf56c95d0c4df` | PASS | Yes | 1 | 820 × 480 × 590 mm |

Reference envelopes:
- AI HOME: 260 × 315 × 334 mm. Exported solids are within the reference envelope; the background reference box is intentionally excluded from STL.
- NOMAD: 350 × 250 × 550 mm.
- Sentinel: 925 × 500 × 625 mm.

**Boundary:** This proves source identity, OpenSCAD export and mesh integrity only. It does not prove fit, mass properties, centre of gravity, strength, fatigue, stability, torque, braking, thermal behaviour, RF performance, safety, manufacturability or physical performance. No FEA, prototype, certification or production CAD release is claimed.

## Preliminary envelope CAD — SUV, Scooter and Coconut

A consolidated parametric envelope package is stored in [engineering/founder-workstreams/2026-12-29/envelope-studies](https://github.com/Pui89/Pui89/tree/main/engineering/founder-workstreams/2026-12-29/envelope-studies). The package README records source ranges, assumptions, exact file names, validation method and limits.

- [SUV 3D OpenSCAD](https://github.com/Pui89/Pui89/blob/main/engineering/founder-workstreams/2026-12-29/envelope-studies/PUI89_GLOBAL_SUV_PRELIM_ENVELOPE_STUDY_V0_1.scad) · [2D SVG](https://github.com/Pui89/Pui89/blob/main/engineering/founder-workstreams/2026-12-29/envelope-studies/PUI89_GLOBAL_SUV_PRELIM_ENVELOPE_STUDY_V0_1.svg)
- [Scooter 3D OpenSCAD](https://github.com/Pui89/Pui89/blob/main/engineering/founder-workstreams/2026-12-29/envelope-studies/PUI89_STEP_THROUGH_SCOOTER_PRELIM_ENVELOPE_STUDY_V0_1.scad) · [2D SVG](https://github.com/Pui89/Pui89/blob/main/engineering/founder-workstreams/2026-12-29/envelope-studies/PUI89_STEP_THROUGH_SCOOTER_PRELIM_ENVELOPE_STUDY_V0_1.svg)
- [Coconut carrier/stabilizer 3D OpenSCAD](https://github.com/Pui89/Pui89/blob/main/engineering/founder-workstreams/2026-12-29/envelope-studies/PUI89_COCONUT_CRAWLER_BASE_ENVELOPE_STUDY_V0_1.scad) · [2D SVG](https://github.com/Pui89/Pui89/blob/main/engineering/founder-workstreams/2026-12-29/envelope-studies/PUI89_COCONUT_CRAWLER_BASE_ENVELOPE_STUDY_V0_1.svg)
- [Envelope study README and evidence boundaries](https://github.com/Pui89/Pui89/blob/main/engineering/founder-workstreams/2026-12-29/envelope-studies/README.md)

Local OpenSCAD 2021.01 export and mesh checks passed; all three STL meshes are watertight. SUV bounds: 4,875 × 1,940 × 1,800 mm (7 disconnected components); Scooter: 2,000 × 730 × 1,200 mm (10 components); Coconut: 2,600 × 3,200 × 1,800 mm including the stabilizer-width datum (3 components). SVG XML parsing passed. These are envelope/reference models, not body/chassis/boom designs, fit checks or load-bearing structures.

Coconut reach baseline reconciled: the existing manufacturing brief uses 8–12 m as the first practical reach-sizing study, 0–20 m as a later target, and 20–30 m as long-term research. The founder-requested 15 m vs 20 m comparison remains a trade-study question. Orchard spacing 5–7 m and visual research strata 0–30 m are not mechanical reach specifications.

## BOM and CAD input closure audit

All six component-selection CSVs were fetched from their PR branches and parsed.

| Product | BOM rows | Unique line IDs | BOM status |
|---|---:|---:|---|
| AI HOME | 22 | 22 | 22 HOLD |
| AI NOMAD | 12 | 12 | 12 HOLD |
| Sentinel | 15 | 15 | 15 HOLD |
| AI Global SUV | 16 | 16 | 16 HOLD |
| Step-Through Scooter | 16 | 16 | 16 HOLD |
| Coconut Harvest AI | 16 | 16 | 16 HOLD |
| **Total** | **97** | **97** | **97 HOLD** |

Every line remains a functional category, not an approved component. Manufacturer, exact MPN, quantity, unit mass, price/quote date, datasheet, COO, manufacturing site, ownership screen, material, lifecycle, certification and commercial rights remain TBD where not yet evidenced. No supplier or procurement is approved. ZCOR-6 remains mandatory.

CAD input-closure registers:
- SUV: 18 inputs, all HOLD.
- Scooter: 16 inputs, all HOLD.
- Coconut: 16 inputs, all HOLD.
- Total: 50 explicit CAD-blocking inputs, all HOLD.

Preliminary SUV and Scooter envelope studies were created from existing Global Manufacturing Design Brief ranges; these are not component-aware body/chassis CAD. Coconut carrier/stabilizer envelope study was created from existing transport, track, clearance and stabilizer ranges; no boom or load-bearing stabilizer structure is modeled. Remaining hardpoints, interfaces, loads and stability inputs remain open.

## NOMAD software CI correction

The initial NOMAD CI failure was traced to pytest not including the repository root for imports from the top-level `simulation` directory. `pyproject.toml` was updated with:

```toml
[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["."]
addopts = "-q"
```

Updated PR head: `39f9afe94c53f0ce1b5b14e2ac8c4062f8cd3a15`.

Automatic PR-head checks after the fix all passed:
- HOMEGUARD CI — test job SUCCESS.
- HOMEGUARD Security — Python dependency/code checks, secret scan, dependency review and CodeQL SUCCESS.
- PUI89 Automated Repository Quality Gate — SUCCESS.
- PUI89 Security Audit — SUCCESS.
- PUI89 Three-Layer Security Baseline — SUCCESS.

No manual workflow rerun was requested. These Actions were automatic after the one required branch update; Actions are not being used as the primary compute environment.

## Other automated checks

At the latest inspected PR heads:
- AI HOME: repository quality gate and security audit passed.
- NOMAD: all listed updated checks passed after the import-path correction.
- Sentinel: automated verification, Python tests, repository quality, software/observability, pitfall and security checks passed.
- SUV: repository quality, security and AI Global SUV contract checks passed.
- Scooter: repository quality, security and motorcycle contract checks passed.
- Coconut: automated verification, repository quality, pitfall, system guardrail and security checks passed.

## Evidence boundaries and constraints

- AI HOME camera-free is a proposed configuration; reconcile it with authoritative requirements before design freeze. No face recognition.
- NOMAD remains the upright smart-suitcase AI companion with four wheels and retractable handle. “AI NOMAD 2027” is not a separate product. No airline/cabin-baggage approval is implied.
- Sentinel is a supervised quadruped concept; no validated gait, actuator, payload, terrain or safety capability is claimed.
- SUV is petrol-primary RWD Full HEV Series 1; future E-AWD is a conditional derivative. 700 mm wading remains a target only. AI is read-only/advisory.
- Scooter is petrol-primary non-plug-in MHEV; rider retains full control. 20 cm water exposure remains an unvalidated target.
- Coconut is ground-based/no-climbing. 15 m vs 20 m is a mechanical reach trade study; 0–30 m visual research strata are not mechanical reach.
- ZCOR-6: no China-origin parts/materials/subassemblies/equipment/manufacturing inputs and no Chinese ownership/control/JVs/strategic partners. Unknown evidence = HOLD.
- No supplier outreach, procurement, prototype build, safety certification or manufacturing readiness is claimed.
- No user login, approval, merge or manual action is assumed. All six PRs remain OPEN / DRAFT / UNMERGED.
- PUI89-MOS remains PRIVATE.

## Next engineering gates

1. AI HOME: reconcile camera-free requirements; close sensor/RF interfaces, power/thermal budget, wheel load/torque/braking, mass/CoG, enclosure and safety case.
2. NOMAD: close net usable storage, total mass budget, CG/tip stability, wheel/drive/brake/handle sizing, physical privacy shutter interfaces and manual recovery.
3. Sentinel: define mission ODD, coordinate frames, joint axes/ranges, link lengths, actuator torque-speed/thermal, foot contact, mass/CoG/inertia and static/dynamic stability.
4. SUV: confirm the preliminary envelope range; close track, axle stations/overhangs, H-points, RWD Full HEV package, HV battery, axle loads/CoG, thermal and wading hazard inputs.
5. Scooter: confirm the preliminary envelope range; close track, tyre, frame hardpoints, rider package, engine/MG/transmission, battery/BMS, brakes/suspension, fuel/exhaust thermal separation and water ingress requirements.
6. Coconut: reconcile 8–12 m first practical study with the 15 m vs 20 m founder comparison; survey orchard spacing and bunch geometry/mass/CG; calculate boom bending/buckling/deflection/fatigue, wind, overturning, soil bearing, stabiliser reactions and end-effector loads.
7. Convert category BOMs into exact candidates only after datasheet, MPN, lifecycle, price, COO, manufacturing site, ownership and commercial-rights evidence exists.
8. Create FreeCAD master assemblies, STEP AP242, drawings/GD&T and manufacturing handover only after package, interfaces and engineering reviews close.

**Release statement:** This is an updated execution and verification record. It does not claim completed engineering design, approved components, physical validation, prototype readiness or manufacturing release.


## Expanded completeness register and closure pack — 2026-12-29

The Master Register now tracks eight founder workstreams for each of six active products (48 product/workstream rows): concept/architecture, CAD, engineering specifications, BOM/component selection, requirements traceability, safety/risk analysis, verification/validation, and service/maintenance/lifecycle. The four new dimensions are NOT_STARTED; this is an explicit completeness gap, not a claim of completed work. The existing 18 IN_PROGRESS and 6 HOLD statuses remain unchanged.

The consolidated closure pack is at [master-closure-pack](https://github.com/Pui89/Pui89/tree/main/engineering/founder-workstreams/2026-12-29/master-closure-pack):
- [Master Engineering Closure Plan](https://github.com/Pui89/Pui89/blob/main/engineering/founder-workstreams/2026-12-29/master-closure-pack/PUI89_MASTER_ENGINEERING_CLOSURE_PLAN_V0.1.md)
- [36-row Verification Matrix](https://github.com/Pui89/Pui89/blob/main/engineering/founder-workstreams/2026-12-29/master-closure-pack/PUI89_MASTER_VERIFICATION_MATRIX_V0.1.csv)
- [Master Risk Register](https://github.com/Pui89/Pui89/blob/main/engineering/founder-workstreams/2026-12-29/master-closure-pack/PUI89_MASTER_RISK_REGISTER_V0.1.csv)

The verification matrix defines six scenarios per product. Every test remains NOT_STARTED; acceptance thresholds must be derived from approved requirements and applicable standards before execution. The risk register records common and product-specific hazards; severity/likelihood remain TBD pending formal assessment. HOLD is used where design evidence or risk controls are critical and absent.

The closure plan defines G0–G9 from mission/ODD through lifecycle release, requirement schema, product-specific input priorities, Shared AI Core boundaries, ZCOR-6 supplier evidence and change control. It is a work breakdown and evidence framework, not a safety case or product release.
