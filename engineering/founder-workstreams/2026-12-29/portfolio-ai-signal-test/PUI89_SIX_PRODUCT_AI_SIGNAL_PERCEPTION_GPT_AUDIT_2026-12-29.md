# PUI89 Six-Product AI Core, Signal & Perception Test Campaign — GPT Audit

**Date:** 2026-12-29  
**Scope:** Shared AI Core + Signal + sensing + perception + spatial intelligence + temporal intelligence + fusion + resilience + safety across all six active products.  
**Disposition:** **PORTFOLIO TEST CAMPAIGN OPEN — NO PRODUCT HARDWARE VALIDATION CLAIMED.**

## 1. Canonical source inventory inspected

- Shared AI Core: `Pui89/PUI89-Shared-AI-Core`, main `eacf4bc42735ea261ff279901cb7469815f5dc00`.
- Capability catalogue: 61 proposed capabilities across VIS, GEO, TMP, MUL, ROB, SYS and SAFE families.
- Six-product perception coverage baseline: 24 perception task IDs and 18 modality families.
- Shared AI Core six-family research pipeline: Video, Semantic Segmentation, Temporal, Depth, LiDAR, ROS Bag/ROS2/MCAP; Sensor Fusion is the integration layer, not a seventh trainer.
- Sensor-fusion skill and robotics-safety-review skill inspected.
- Product-specific architecture/specifications inspected for all six repositories.

## 2. Six-product source revisions inspected

| Product | Repository | Main SHA |
|---|---|---|
| AI HOME | `Pui89/AI-Home-Safety-Robot` | `4871c3cfd373d113236252535e1a7665af5e8e3e` |
| AI NOMAD | `Pui89/AI-Mobile-Assistant-Robot` | `f1a187765a3fa531a8f8c7c07dd3de12e088ed04` |
| Sentinel | `Pui89/PUI89-All-Terrain-Inspection-Robot` | `4354bee8560e471dd81a5f287b027516abc78544` |
| Global SUV | `Pui89/PUI89-AI-Global-SUV` | `787a8494176ac90f39b33ada9a9441d38282e93f` |
| Step-Through Scooter | `Pui89/AI-Step-Through-Scooter` | `69805c65485312631421c953c4083265ccae0df3` |
| Coconut Harvest AI | `Pui89/Coconut-Harvest-AI` | `b79bd33af2703b0bff1f0133dc50c303de972545` |

## 3. Capability coverage extracted

- **61** shared perception/AI capabilities catalogued.
- **344** product-capability applicability rows generated from each capability's explicit `required_products` assignment.
- **18** cross-product sensor/modality families × 6 products = **108 modality applicability review rows**.
- All catalogue capability entries currently state `REGISTERED_PROPOSED_NOT_IMPLEMENTED`. The catalogue is a proposed registry, not evidence of trained or deployed models.
- Product-level test status is `TEST_DEFINED_NOT_RUN` until the exact product adapter is executed against its fixtures. A generic Shared Core test does not count as a product test.

Capability families include:
1. Vision: classification, multi-label, detection, open-vocabulary, instance/semantic/panoptic segmentation, pose, maturity/condition, OCR, quality/corruption, anomaly, change, retrieval, grounding, captioning and VQA.
2. Geometry/spatial: monocular/stereo depth, depth completion, normals, 3D detection/localisation, 6D pose, sensor calibration, VIO, SLAM/relocalisation, point clouds, scene reconstruction, occupancy/free-space, negative obstacles/drop-offs, terrain/surface classes.
3. Temporal: multi-object and point tracking, optical flow, activity recognition, event detection/forecasting, temporal state, intent/trajectory prediction, change/damage tracking.
4. Multimodal: RGB-depth-thermal fusion, camera-radar-LiDAR fusion, vision-language grounding, sensor health, time synchronisation, uncertainty calibration.
5. Robustness: OOD/open-set, domain generalisation, corruption/adversarial robustness, rare hazards, selective prediction/abstention, operating-envelope detection.
6. Systems: edge latency/memory, power/thermal profiling, compression/quantisation, dropout resilience, drift monitoring, reproducibility/integrity.
7. Safety: privacy/identity leakage, human factors/alerts, hazard analysis/safety case, closed-loop simulation/replay.

## 4. Product sensor/task scope — exact product-specific test boundary

| Product | Primary focus | Candidate sensing to evaluate (not approved BOM) |
|---|---|---|
| AI HOME | Identity-free occupancy/presence, indoor objects, corridors/doorways, stairs/drop-offs, events, environment alerts, safe-hold | RGB only if privacy-approved; depth; thermal; mmWave/radar if justified; PIR; ToF; ultrasonic; LiDAR; bumper; cliff; wheel encoders; IMU; smoke/CO/gas/temp/humidity/water-leak only for exact selected modules |
| AI NOMAD | Near-field people/obstacles, floor/ramp/curb, free-space, traversability, localisation, slip/traction, luggage/task context | RGB, depth/stereo, optional LiDAR, ToF/ultrasonic, bumper, wheel encoders, IMU, optional acoustic/environment |
| Sentinel | 360° scene, people/obstacles, terrain, drop-offs, traversability, localisation/mapping, foot/body pose, gait/slip, thermal anomalies, inspection change | RGB, depth/LiDAR, optional radar, thermal, audio, IMU, joint/foot encoders/contact, force/torque/vibration as instrumented |
| Global SUV | Road users, lanes/edges/signs where supported, relative motion, road/water/flood/weather context, advisory warnings | RGB surround, optional radar/LiDAR, GNSS, IMU, wheel speed, rain/light, read-only vehicle signals, optional microphone with privacy/distraction review |
| Step-Through Scooter | Rider-centric near-field road users, road edges, potholes/debris, wet/slippery surface, water/flood appearance vs measured depth, lean/slip, advisory warnings | RGB, optional radar, IMU, wheel speed, GNSS, rain/water sensors, optional vibration/thermal/audio |
| Coconut Harvest AI | Fruit/bunch detection/counting, maturity, stalk/harvest-zone localisation, 3D reachability, occlusion, canopy/branch, swing, outcome inspection | RGB, stereo/depth, range sensor, arm encoders, IMU, optional force/torque, tactile/contact, vibration and environmental inputs where instrumented |

**Applicability rule:** modality-family inventory is a completeness sweep, not an instruction to install all 18 families on every product. Mark NOT_APPLICABLE only after a written product ODD/requirements rationale. Candidate sensors remain unselected until MPN/datasheet, power/interface, calibration, COO, manufacturing site and ZCOR-6 evidence pass.

## 5. GPT-run synthetic verification executed in this turn

A GPT-authored, standard-library synthetic contract harness was executed against common Observation, fusion and safety-gate rules, with all six product profiles included.

**Result: 18 tests run, 18 passed, 0 failures, 0 errors.**

Cases covered:
- valid/fresh observations; missing observations;
- stale, future, malformed/NaN and invalid-confidence observations;
- unknown calibration;
- time skew and coordinate-frame conflict;
- contradictory sensor values;
- emergency stop and communication loss;
- offline/local-only fallback;
- identity recognition and raw-media upload privacy blocks;
- prohibition of motor, steering, throttle, brake, cutter, gripper and valve actuation;
- all six product profiles fail-safe under E-stop.

**Evidence boundary:** this harness validates the synthetic rules written for this audit. It does not execute the actual six repository adapters, train or infer a perception model, read physical sensor data, or validate physical safety. Its results are not product pass results.

## 6. Existing repository CI status — historical, not newly rerun

Latest runs visible at audit time:
- AI HOME: quality and security jobs succeeded on branch `feat/ai-home-rev-x1-freecad-native-foundation`, SHA `61c4ce1331e9032e9cc7330a63dfb4b637c0c3de`; this is not this audit's new sensor campaign.
- AI NOMAD: HOMEGUARD CI, security and quality jobs succeeded on `founder-workstream/nomad-cad-architecture-20261228`, SHA `39f9afe94c53f0ce1b5b14e2ac8c4062f8cd3a15`.
- Sentinel: Python tests and multiple quality/security/verification workflows succeeded on `founder-workstream/sentinel-cad-architecture-20261228`, SHA `1a05929e9d7ef1384168147d5e1b0344dda0b20c`; latest main free cloud-side verification succeeded at `4354bee8560e471dd81a5f287b027516abc78544`.
- Global SUV: quality, security and shared-core contract jobs succeeded on `founder-workstream/suv-founder-workstream-20261228`, SHA `f692e98a5ed05695805638e6796474ef1265d570`.
- Scooter: quality, security and shared-core contract jobs succeeded on `founder-workstream/scooter-founder-workstream-20261228`, SHA `77577f7e9c569132eb4e38228234ff885cd965eb`.
- Coconut: tests, verification, security and research CI jobs succeeded on `research/three-volume-parallel-plan-20261228`, SHA `9bc2d04c90e4922810bc02135c9240912fe81859`.
- Shared AI Core: recent visible Security Monitor and Shared Core Contract Checks runs on 17–18 December include failures. These require log-level diagnosis and are not considered passed.

These are existing GitHub Actions records, not newly launched runs. No new Actions were triggered to conserve the exhausted/limited Actions quota.

## 7. What remains untested / not passed

1. Actual implementation status of all 61 catalogue tasks: proposed/not implemented per catalogue; task-level trained-model validation absent.
2. Exact product adapter tests for every applicable capability: not executed by this audit.
3. Per-product 18-family applicability decisions: 108 rows require product ODD-based disposition.
4. Sensor MPN selection, non-China origin/site/ownership evidence and calibration: not closed.
5. Physical sensor tests: no hardware, calibration rig or reference instruments connected.
6. Real-media evaluation with rights-cleared datasets, leakage-safe splits and independent ground truth: not established by this audit.
7. Measured precision/recall/mAP/IoU/depth error/pose error/latency/power/thermal/robustness metrics: no new measured model benchmark produced.
8. RF range, GNSS accuracy, radio/EMC, acoustic performance, ingress, thermal endurance and physical fail-safe: not tested.
9. Product-specific safety acceptance: no physical actuation, vehicle, cutter or robot movement test is authorised by this campaign.
10. Shared AI Core CI failures: investigate exact failing logs and remediate before claiming core conformance.

## 8. Immediate execution order

P0:
- Freeze the 6 product ODDs and sensor/task applicability; explicitly mark N/A with rationale, not by omission.
- Reconcile AI HOME camera-free vs RGB/depth legacy architecture.
- Repair Shared AI Core CI failures; run local tests only where source/runtime is available.
- Create exact product adapter tests for Observation, WorldState, ActionProposal, FailureReport, Evidence Passport and fault states.

P1:
- Run per-product synthetic scenario suites: stale/missing/conflicting/calibration/time-sync/OOD/privacy/comms/offline/replay/resource/stop/recovery.
- Add modality-specific deterministic simulator truth tests and ablation/fault injection.
- Establish rights-cleared datasets and approved evaluation metrics per capability.

P2:
- Select only justified, traceable non-China sensors; complete calibration, bench, HIL and physical EVT tests.
- External laboratory tests where required for EMC/radio/electrical/battery/vehicle safety.

## 9. Safety and governance

- AI perception emits evidence and bounded proposals only.
- Deterministic safety controls and independent hardware interlocks remain authoritative.
- No face recognition, person re-identification or identity inference.
- No raw media upload by default; no cloud/network dependency for safety decisions.
- No autonomous vehicle steering/throttle/braking, robot motor actuation or coconut cutter/gripper actuation.
- Unknown, stale, contradictory, uncalibrated or untrusted input must remain UNKNOWN / SAFE_HOLD.
- No China-origin/control hardware, models, weights, cloud or platform dependencies; unknown provenance = HOLD.
- No paid compute, Kaggle or GitHub Actions use for this audit.
- Simulation PASS never equals physical product PASS, certification or manufacturing approval.

## 10. Generated audit artefacts

- `PUI89_SIX_PRODUCT_AI_SIGNAL_PERCEPTION_CAPABILITY_TEST_MATRIX_2026-12-29.csv` — every applicable capability/product pair.
- `PUI89_SIX_PRODUCT_SENSOR_MODALITY_COMPLETENESS_MATRIX_2026-12-29.csv` — 18 modality families × 6 products.
- This audit report — sources, execution boundary, current CI snapshot, open items and gate status.

**Overall campaign status: IN PROGRESS / NOT VERIFIED.** No product is declared AI/perception/sensor validated by this audit.
