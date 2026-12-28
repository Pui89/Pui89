# AI HOME — GPT Engineering Gate Audit

**Date:** 2026-12-29  
**Product:** AI HOME / AIH-X1-001  
**Target baseline:** Rev X1, EVT prototype  
**Audit type:** Source review + static geometry/packaging checks + register/schema checks  
**Disposition:** **HOLD — NOT READY FOR FABRICATION, PURCHASE, ENERGIZATION OR MOTION TEST**

## 1. Source set inspected

- Existing Factory Handover Package P89-AH-HANDOVER-001 Rev A.
- Controlled Master Product & Engineering Specification P89-AH-X1-001 Rev X1.
- Mechanical CAD Control P89-AH-X1-002 Rev X1.
- Existing PR #183 branch `founder-workstream/ai-home-concept-cad-20261228`:
  - `cad/ai_home_v0_2/AI_HOME_CAMERA_FREE_PACKAGING_CONCEPT_V0_2.scad`
  - `cad/ai_home_v0_2/AI_HOME_V0_2_CAD_VERIFICATION_RECORD_2026-12-28.md`
  - `docs/AI_HOME_CONCEPT_ARCHITECTURE_AND_FOUNDER_WORKSTREAM_V0.2.md`
  - `engineering/one-person-build/AI_HOME_COMPONENT_SELECTION_REGISTER_V0.2.csv`
  - `tools/validate_ai_home_v0_2.py`
- Existing BOM/COO/Test Project Register workbook, including 14 acceptance-test rows and 14 open-item rows.

This audit reuses the existing handover and PR. It does not create a duplicate RFQ or factory-release package.

## 2. GPT-run checks and findings

| ID | Check | Result | Evidence / interpretation |
|---|---|---|---|
| GPT-AH-001 | Concept source and supporting records exist | PASS | SCAD, SVG, architecture, verification record and BOM register are present on PR #183. |
| GPT-AH-002 | Four wheel placeholder instances are defined | PASS | Four wheel calls are present in the SCAD assembly. |
| GPT-AH-003 | Wheel placeholder XY envelopes fit inside the declared 260 × 315 mm concept envelope | PASS — LIMITED | Using wheel centre offsets ±80/±122 mm, wheel diameter 64 mm and width 24 mm, the simple envelope check fits. This is not wheel sweep, clearance, load or interference verification. |
| GPT-AH-004 | Battery, compute and sensor placeholder heights remain inside the 334 mm concept envelope | PASS — LIMITED | Placeholder z-stacks fit numerically. This does not establish internal clash-free assembly, service access, thermal or RF performance. |
| GPT-AH-005 | BOM schema contains manufacturer, exact MPN, COO, manufacturing site, ownership, datasheet and status fields | PASS | Evidence fields exist. |
| GPT-AH-006 | BOM line IDs are unique and all unverified lines remain HOLD | PASS | 22 rows; 22 unique IDs; all are HOLD. This is a correct control state, not a verified or purchasable BOM. |
| GPT-AH-007 | No BOM line is represented as origin-cleared | PASS | COO and supporting evidence remain TBD / absent; ZCOR-6 clearance count is zero. |
| GPT-AH-008 | Camera-free concept is explicitly documented | PASS | v0.2 architecture describes a camera-free modality proposal and RF/antenna keep-outs. |
| GPT-AH-009 | CAD envelope matches controlled Rev X1 baseline 270 × 320 × 304 mm | **FAIL** | Current PR #183 SCAD declares 260 × 315 × 334 mm. Delta from controlled Rev X1: −10 mm width, −5 mm depth, +30 mm height. The checked-in model is not the approved Rev X1 geometry. |
| GPT-AH-010 | Sensor architecture is consistent across controlled handover and v0.2 concept | **FAIL — CONFIGURATION CONFLICT** | Master handover lists RGB + IR/night vision capability; v0.2 camera-free concept excludes optical cameras. A controlled change/decision must reconcile these before CAD freeze. Do not silently treat either document as superseding the other. |

### Result summary for the checked-in source

- 8 PASS (several explicitly limited to concept/document checks)
- 2 FAIL
- 0 physical prototype tests executed
- 0 ZCOR-6-cleared BOM lines
- 0 manufacturing-release approvals

The PASS results do not offset the two P0 configuration failures.

## 3. Corrective geometry experiment executed by GPT

A local working copy of the existing concept SCAD was generated with only the outer envelope parameters changed to the controlled Rev X1 target: **W=270, D=320, H=304 mm**. Internal placeholder dimensions and positions were retained. The checked-in PR #183 source was not modified by this experiment.

**Tool:** OpenSCAD CLI 2021.01; mesh inspection with Python / trimesh 4.11.1.

| Check | Result |
|---|---|
| OpenSCAD STL export | PASS |
| OpenSCAD top-level object | Simple: yes |
| Mesh watertight | PASS |
| Winding consistent / valid volume | PASS |
| Exported placeholder mesh bounds | 270 × 320 × 277 mm |
| Disconnected mesh islands | 7 |
| Exported faces | 776 |

**Interpretation:** This demonstrates that a local geometry trial using the target envelope can export as a valid closed mesh. The 277 mm mesh height is the highest exported placeholder geometry; the 304 mm outer reference envelope is a preview-only object and is not exported. Seven mesh islands are disconnected geometric groups, not an approved part count.

**Limitations:** This is not an exact-commit rerun of PR #183, not a FreeCAD native assembly, not STEP AP242, not a 2D manufacturing drawing, and not a fit/interference/tolerance/FEA/mass/CG/strength/safety/manufacturability test. The source branch still contains the old 260 × 315 × 334 mm values; GPT-AH-009 therefore remains FAIL until the controlled source is updated and revalidated.

## 4. Additional engineering calculations already recorded

The preliminary static wheel-load calculation is in:

`engineering/founder-workstreams/2026-12-29/ai-home/AH_LOAD_ENVELOPE_PRELIMINARY_CALC_V0.1.md`

At a 4-wheel equal static split:
- 4 kg total: 9.81 N per wheel.
- 6 kg total: 14.71 N per wheel.
- 10 kg ceiling: 24.52 N per wheel.

For a conservative idealized 3-support share:
- 4 kg total: 13.08 N per support.
- 6 kg total: 19.61 N per support.
- 10 kg ceiling: 32.69 N per support.

These are idealized static shares only. They do not establish dynamic wheel reactions, uneven-floor load transfer, impact, traction, braking, tipping, fatigue or payload capacity. The 10 kg ceiling is not a payload rating.

## 5. Immediate corrective actions

| Priority | Action | Owner / execution | Exit evidence | Current status |
|---|---|---|---|---|
| P0 | Reconcile Rev X1 envelope against v0.2 CAD; update the controlled source to 270 × 320 × 304 mm | GPT has demonstrated a local geometry trial; source-branch correction and revalidation remain | Updated native source, STEP, 2D datum drawings, revision/change record and exact-source geometry test | BLOCKED — PR #183 source still mismatches |
| P0 | Resolve camera-free vs RGB+IR conflict | Record the camera-free direction as a controlled change only after requirement traceability is updated; preserve legacy RGB+IR line as superseded only through change control | Approved sensor architecture and revised requirements traceability | BLOCKED — conflicting controlled documents |
| P0 | Select drive/steering topology and define safe-stop path | GPT can compare architectures and calculate candidate loads/torque after speed, gradient, floor and stopping targets are set; qualified electrical/safety review required | Approved architecture, motor/gearbox datasheets, E-stop and motor-inhibit schematic | NOT STARTED / HOLD |
| P0 | Close battery, BMS, charger, fuse, wire and protection design | GPT can create a requirements-based design review; competent electrical reviewer must approve | Cell provenance, datasheets, protection coordination, schematic and calculations | NOT STARTED / HOLD — DO NOT ENERGIZE |
| P0 | Close ZCOR-6 for every part and sub-tier | GPT can screen evidence supplied by manufacturers/suppliers; no evidence means HOLD | Manufacturer, exact MPN, manufacturing site, COO, ownership/control and sub-tier evidence per line | HOLD — 0 cleared lines |
| P1 | Complete full assembly CAD, clash, service access, mass properties and CG | GPT can author/check CAD and calculations once exact components and materials are selected | Native assembly, STEP AP242, drawing pack, interference and mass-property reports | NOT STARTED |
| P1 | Define measurable performance targets | GPT can propose feasible target ranges for Founder review; must not invent approved values | Approved speed, runtime, payload, threshold, slope, stopping distance and ODD | OPEN — targets TBD |
| P1 | Execute software/sensor simulation and fault injection | GPT can implement software tests and synthetic test harnesses once interfaces are fixed | Reproducible test logs, coverage and failure reports | PARTIAL / NOT RUN against released interfaces |
| P2 | EMC, radio, battery and regulatory conformity | GPT can prepare applicability matrix and test plans | Accredited-lab or competent-body reports where required | NOT TESTED / NOT CERTIFIED |

## 6. Test execution boundary

### GPT can perform now
- Requirements and document consistency audits.
- CAD source inspection, parametric geometry edits and reproducible geometry scripts.
- Static calculations with explicitly stated assumptions.
- BOM schema, traceability and ZCOR-6 evidence audits.
- Software unit/integration tests, synthetic sensor-data tests and fault-injection simulations.
- Safety hazard analysis, FMEA, threat model, privacy architecture and test procedures.
- Test automation, acceptance records, build checklists and change-control documentation.

### Requires selected parts, competent review or physical prototype
- Native CAD kernel validation, STEP AP242 round-trip and tolerance/fit confirmation.
- Structural FEA with real material/fastener/joint properties and independent review.
- Motor torque/current/thermal validation and actual wheel traction.
- Battery/BMS/charger and protection tests.
- E-stop, stopping distance, collision, edge/cliff response and real obstacle detection.
- Thermal soak, runtime/endurance, wear, ingress and serviceability demonstration.
- RF/EMC and applicable regulatory tests by suitable facilities/bodies.

**Safety stop:** Do not fabricate, buy, energize, charge or conduct powered motion tests from the current concept package. The existing handover stop-work rule remains active.

## 7. Release gate

Current gate: **Engineering input closure / concept correction — HOLD**.

Not achieved: approved Rev X1 CAD freeze, approved BOM, ZCOR-6 clearance, electrical design approval, safe motion architecture, EVT build, DVT, PVT, FINAL Manufacturing Release or certification.

No status is upgraded to VERIFIED or APPROVED without source evidence and the required reviewer/approval.
