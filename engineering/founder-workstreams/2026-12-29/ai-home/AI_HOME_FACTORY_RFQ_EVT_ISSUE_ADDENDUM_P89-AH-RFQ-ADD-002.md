# PUI89 AI HOME — Factory RFQ & EVT Build Issue Addendum
**Document ID:** P89-AH-RFQ-ADD-002  
**Project:** AIH-X1-001 | **Engineering baseline:** Rev X1  
**Parent controlled package:** P89-AH-HANDOVER-001 Rev A  
**Issue purpose:** Factory capability review, engineering gap closure proposal and quotation for one EVT prototype  
**Document status:** CONTROLLED RFQ ADDENDUM — NOT A MANUFACTURING RELEASE

> This addendum supplements the existing 13-file PUI89 AI HOME Factory Handover Package Rev A. It does not replace the editable RFQ, control register, CAD control, electrical design inputs, BOM/ZCOR-6 register, EVT plan or other controlled parent-package files. Do not treat this document alone as authority to fabricate, purchase, energize, charge, run motors or mass-produce.

## 1. Request to the factory

PUI89 requests one accountable prime factory/turnkey engineering contractor to:
1. Review the existing Rev X1 handover package and identify every missing or conflicting engineering input.
2. Complete mechanical, electrical, embedded/control, sensor, AI integration and safety engineering required for one engineering-validation prototype (EVT).
3. Produce and submit controlled native CAD, STEP, 2D drawings, schematics, harness drawings, BOM, software/firmware source, build instructions and test procedures for review.
4. Build one prototype only after the applicable design, BOM, origin and safety gates have written approval.
5. Execute agreed bench, software, sensor, HIL and physical EVT tests; provide raw logs, measurements, calibration records, photographs/video, deviations and corrective-action/retest evidence.
6. Deliver the complete as-built package and a production-readiness gap report.

The prime contractor remains accountable for all subcontractors and the integrated deliverable. No split responsibility between unrelated contractors.

## 2. Controlled product baseline

| Item | Controlled value | Status |
|---|---|---|
| Product | AI HOME — indoor home-safety mobile robot | Project identity |
| Model | AIH-X1-001 | Locked identifier |
| Engineering baseline | Rev X1 | Controlled handover baseline |
| Prototype | One EVT unit | Engineering validation only |
| Form | Four-wheel indoor mobile robot | Drive/steering details require engineering closure |
| Envelope target | W 270 × D 320 × H 304 mm | Owner target; verify against approved CAD |
| Complete mass target | Approx. 6.0 kg | Design target, not measured |
| Maximum design ceiling | 10 kg | Not a payload rating |
| Operation | Indoor, local-first | Define approved ODD and test surfaces |
| Connectivity | Wi-Fi only | No cloud dependency for safety |
| Perception baseline in parent Rev X1 | RGB + IR/night-vision capability; depth sensing candidate | Requirements/candidates only; exact parts not selected |
| Privacy | No face recognition or identity inference; physical camera/microphone disable required | Design requirement |
| Safety | Obstacle awareness, emergency stop and safe-state behavior | Not yet validated |
| Supply chain | Zero China-origin/control (ZCOR-6) | Mandatory evidence gate |

**Conflict control:** Historical R03/R04/R05 geometry is not Rev X1 manufacturing CAD. Existing records include 260 × 315 × 330/334 mm geometry, which conflicts with the Rev X1 envelope target. No historical CAD may be used as a manufacturing definition without a controlled reconciliation and signed design freeze. A camera-free proposal must likewise not silently replace the parent Rev X1 RGB+IR requirement; raise a formal requirement change with trade-off and approval.

## 3. Engineering work scope and deliverables

### WP-01 — Requirements, ODD and systems engineering
- Requirements traceability matrix with unique IDs, verification method, acceptance criteria and evidence owner.
- Indoor operational design domain: floors, thresholds, rugs, cables, stairs/drop-offs, lighting, occupancy and environmental limits.
- System architecture, interface-control document, state machine, fault handling, assumptions and hazard analysis.
- Explicitly identify advisory AI functions vs deterministic safety functions.

### WP-02 — Mechanical design and CAD
- Native editable assembly and all native part files.
- Master STEP and individual STEP for each custom part; 2D manufacturing drawings (PDF + editable/native source; DXF where applicable).
- Datum system, tolerances, materials, finishes, fasteners, inserts, wall thickness and manufacturing notes.
- Exploded view, assembly sequence, cable-routing zones, service access and maintenance clearances.
- Mass properties, centre of gravity, support polygon/tipping analysis, wheel sweep, interference/clash report and structural load cases.
- Drawing-to-BOM mapping and unique part IDs.
- Reconcile final envelope to 270 × 320 × 304 mm before design freeze.

### WP-03 — Drivetrain and mobility
- Propose motor/gearbox/wheel architecture with manufacturer datasheets, torque-speed curves, current, duty cycle, thermal limits and lifecycle.
- Show mounting, shaft/bearing, wheel material, traction assumptions, floor/rug/threshold performance and serviceability.
- Calculate worst-case stopping distance and stopping time for defined mass, speed, slope, floor friction and fault cases.
- Define independent safe stop, loss-of-control response, wheel lift/guarded test method and manual recovery.
- No motion testing until mechanical, electrical, E-stop and test-area gates are approved.

### WP-04 — Electrical, battery and charging
- System block diagram, complete schematic, power budget, wiring/harness drawings, connector pinout, wire gauge and insulation.
- Battery chemistry, pack configuration, cell and pack manufacturer P/N, BMS, charger, protection, fusing, disconnect, inrush and short-circuit strategy.
- Thermal design, enclosure, restraint, charge interlock, reverse-polarity protection, overcurrent/overtemperature response and safe isolation.
- Grounding, shielding, ESD/EMC plan and electrical inspection/test records.
- No battery, charger, fuse, wire or connector value may be guessed. Unknown ratings remain HOLD.

### WP-05 — Sensors, signal and AI software
The factory shall propose only sensors justified by the approved ODD and requirements. Do not install every sensor family by default.

Candidate functions for engineering evaluation:
- RGB/IR perception for identity-free common-area object/hazard context, subject to physical privacy disable.
- Depth/range for near-field obstacle and free-space context, if required by the ODD.
- Wheel encoders and IMU for odometry and motion state.
- Bumper and cliff/drop-off detection as dedicated deterministic safety inputs where required.
- Optional thermal, ToF, ultrasonic, mmWave/PIR or environmental sensors only when the requirement, risk reduction, interface and cost are justified.

Required software architecture:
- Sensor abstraction and timestamped observation records.
- Calibration, coordinate-frame and time-synchronization management.
- Sensor-health monitoring; stale, missing, degraded, contradictory, uncalibrated or out-of-distribution input shall produce UNKNOWN/SAFE_HOLD or a clearly bounded degraded state.
- Fusion must preserve source provenance, uncertainty and conflicts; do not hide disagreement by averaging.
- Local inference and local safety behavior; Wi-Fi/cloud loss must not disable emergency stop or deterministic safety.
- AI outputs are advisory proposals only. Deterministic safety controller/interlocks retain authority over physical motion.
- No face identification, biometric identification, person re-identification, private-room surveillance, remote camera/microphone activation or raw-media upload by default.
- Provide physical camera/microphone disable state and verify that software cannot override the physical disable.
- Deliver source code, build instructions, model/dependency inventory, version hashes, configuration, interface docs and reproducible CPU test instructions.
- No unverified pretrained weights, paid cloud/API dependency, China-origin/control dependency or unlicensed dataset/model.

### WP-06 — Safety and cybersecurity
- Hazard analysis and risk controls for collision, stairs/drop-offs, entrapment, tip-over, battery/charging, thermal, electrical fault, runaway, communication loss and unexpected restart.
- E-stop architecture, independent energy/motion inhibit as appropriate, latching behavior, reset conditions and verification procedure.
- Safe boot, secure device identity, signed update approach, access control, debug-port policy, logging and vulnerability handling.
- AI must never bypass the safety supervisor or command actuators directly.
- Home robot alerts do not replace certified smoke, CO or other household alarms.

### WP-07 — Prototype build and quality
- Incoming inspection, part traceability, serial/lot tracking, material certificates and COO evidence.
- Controlled assembly instructions, torque values, adhesives, cable routing, strain relief, ESD and battery handling.
- Inspection checkpoints, calibrated tool list, nonconformance report, rework/retest and as-built deviations.
- No undocumented substitution of part, material, supplier, firmware, drawing or process.

### WP-08 — Verification, EVT and handover
- Test procedures with prerequisites, hazards, instruments, calibration status, sample count, acceptance criteria, raw data and sign-off.
- Software/unit/contract tests; sensor fault injection; time-sync and calibration checks; privacy disable; offline/fallback; E-stop and safe restart.
- Bench tests before guarded mobility tests; controlled indoor obstacle, threshold, cable and floor-surface tests only after safety approval.
- HIL and physical EVT reports with raw measurements, videos/photos, logs and deviation closure.
- Final native CAD/source, STEP, 2D, BOM, schematics, firmware/software, model/dependency manifest, calibration files, test reports, maintenance instructions and as-built configuration.

## 4. AI HOME verification matrix — factory to propose numeric acceptance thresholds

| ID | Verification | Required evidence | Gate |
|---|---|---|---|
| AIH-AI-01 | Identity-free object/obstacle perception | Rights-cleared test set, ground truth, per-class precision/recall, confusion matrix | AI review |
| AIH-AI-02 | Depth/range consistency (if selected) | Calibration, range error distribution, invalid-return behavior | Sensor review |
| AIH-AI-03 | Sensor timestamp alignment | Clock source, skew distribution, injected offset/drift results | Integration review |
| AIH-AI-04 | Calibration/frame transform | Calibration procedure, residuals, transform version/hash | Sensor review |
| AIH-AI-05 | Sensor dropout/staleness | Missing/stale stream injection, safe-state and recovery logs | Safety review |
| AIH-AI-06 | Contradictory sensor evidence | Conflict detection, UNKNOWN/SAFE_HOLD evidence | Safety review |
| AIH-AI-07 | OOD/unknown scene | Unknown rejection, false-safe analysis, confidence calibration | AI review |
| AIH-AI-08 | Privacy disable | Physical switch/shutter/mic disable test; no software override; no upload | Privacy review |
| AIH-AI-09 | Offline operation | Wi-Fi/router/cloud loss test; local safety and logging behavior | Systems review |
| AIH-AI-10 | Emergency stop | Stop latency/distance, latch, reset and fault-injection evidence | Safety review |
| AIH-AI-11 | Obstacle and drop-off response | Defined geometry/surfaces, repeatability, misses/false alarms | Safety review |
| AIH-AI-12 | Battery/power fault | BMS, overcurrent, undervoltage, overtemperature, charger and isolation evidence | Electrical review |
| AIH-AI-13 | Runtime/thermal | Workload, duty cycle, ambient conditions, current, temperature and runtime | EVT review |
| AIH-AI-14 | Cybersecurity/update | Secure boot/update verification, access and recovery test | Security review |
| AIH-AI-15 | Maintenance/recovery | Wheel, battery, sensor and enclosure service procedure; time/tools | Handover review |

Factory must propose measurable numerical thresholds and test methods for approval before testing. Do not invent or self-approve thresholds after results are known. Synthetic simulation results must be labelled synthetic and never substituted for physical measurements.

## 5. Zero China-Origin and Control (ZCOR-6) — mandatory sourcing gate

For every BOM line, including electronics, sensors, batteries, motors, fasteners, materials, subassemblies, tooling and manufacturing inputs, submit:
1. Manufacturer legal name and full beneficial ownership/control disclosure.
2. Manufacturing site and country of manufacture.
3. Country of origin (COO) evidence for the exact part/lot.
4. Sub-tier supplier and origin evidence for critical materials/components.
5. Exact manufacturer part number, datasheet, revision and lifecycle status.
6. Material composition/certificates where relevant.
7. Export/import, safety and regulatory documentation where applicable.
8. Quote, MOQ, lead time, warranty and traceability method.

Prohibited: China-origin components/materials/subassemblies/equipment/manufacturing inputs; Chinese ownership/control, JV or strategic partner dependency. Unknown, unverifiable or incomplete origin/control evidence = **HOLD / NOT APPROVED**. No substitution without written Founder approval. No BOM line is currently declared ZCOR-6 cleared by this addendum.

## 6. Governance and stop-work rules

- Founder retains authority over product requirements, design freeze, supplier selection, BOM, origin, purchase approval, test acceptance and release.
- Factory is responsible for engineering execution, subcontractors, quality, safety procedures, traceability, test evidence and complete handover.
- No purchase, fabrication, battery assembly, charging, energization, motor movement or user/home deployment before written approval of the applicable gate.
- Any deviation, failure, unknown rating, undocumented substitution or failed safety test triggers HOLD, documented root cause, corrective action and retest.
- One EVT unit only. This engagement is not authority for mass production or public deployment.

## 7. Gate and milestone structure

| Gate | Required submission / acceptance | Release authority |
|---|---|---|
| G0 — Input review | Requirements trace, discrepancy register, ODD, hazard analysis, complete quotation and work plan | Founder |
| G1 — Design review | Native CAD, STEP, 2D, calculations, architecture, schematic, harness, safety design | Founder + competent engineering review |
| G2 — BOM/origin freeze | Exact BOM, datasheets, COO, beneficial ownership, sub-tier evidence, cost/lead time | Founder |
| G3 — Build authorization | Approved drawings/BOM, build traveler, inspection plan, safe work procedures | Founder |
| G4 — Bench/HIL authorization | Electrical inspection, firmware controls, E-stop/safety review, calibrated instruments, approved procedures | Founder + competent test/safety review |
| G5 — EVT acceptance | Raw results, deviations closed/accepted, as-built package, maintenance and production-readiness gap report | Founder |

Factory must quote each gate and identify dependencies, duration, staffing, subcontractors, assumptions, exclusions, warranty and retest cost. No automatic progression between gates.

## 8. Quotation response template

Please return a written response covering:
- Legal entity, ownership/control and manufacturing locations.
- Named accountable project lead and engineering disciplines.
- Relevant indoor mobile robotics prototype experience and evidence.
- Work-package-by-work-package scope, deliverables, hours, rates and fixed/variable costs.
- Separate engineering completion, tooling, fabrication, assembly, software/AI, test, correction/retest and documentation costs.
- Parts/material budget as a separately itemized estimate; no purchases without Founder approval.
- ZCOR-6 evidence capability and proposed traceability process.
- Proposed schedule, milestone dependencies, risks, assumptions and exclusions.
- Test equipment, calibration certificates, safety facilities and subcontractor list.
- IP ownership, source/native-file handover, confidentiality, warranty and defect correction terms.
- Confirmation that no fabrication, purchase, energization or motion testing will occur before written gate approval.

## 9. Factory submission checklist

- [ ] G0 requirements/ODD/discrepancy review
- [ ] Rev X1 CAD and drawing package with native source
- [ ] Mechanical calculations and stopping-distance proposal
- [ ] Electrical schematic, harness, power budget and protection coordination
- [ ] Battery/BMS/charger and thermal safety file
- [ ] E-stop and deterministic safety architecture
- [ ] Sensor/AI architecture, privacy and cybersecurity design
- [ ] Exact BOM with ZCOR-6 evidence for every line
- [ ] Software/firmware source, build and reproducibility instructions
- [ ] Assembly/build traveler and inspection plan
- [ ] Bench/HIL/EVT test procedures with approved thresholds
- [ ] Raw test evidence, deviations, corrective actions and retest
- [ ] As-built CAD/BOM/source/calibration/maintenance package
- [ ] Production-readiness gap report (not a production release)

**Issue note:** This document is prepared for attachment to the existing P89-AH-HANDOVER-001 Rev A package when PUI89 selects a factory. No factory or recipient has been identified in this work session; it has not been sent, accepted or contractually issued.
