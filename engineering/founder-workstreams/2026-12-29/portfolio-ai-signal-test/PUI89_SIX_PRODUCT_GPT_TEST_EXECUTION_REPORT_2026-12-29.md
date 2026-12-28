# PUI89 Six-Product GPT Test Execution Report — 2026-12-29

**Campaign:** Portfolio AI Test Campaign  
**Overall status:** IN PROGRESS / NOT VERIFIED  
**Execution environment:** GPT-authored deterministic synthetic tests in isolated Python runtime; read-only GitHub source/config inspection.  
**No GitHub Actions were triggered.**

## 1. Scope inventory — no product omitted

Canonical products audited:
1. AI HOME — `Pui89/AI-Home-Safety-Robot`
2. AI NOMAD — `Pui89/AI-Mobile-Assistant-Robot`
3. PUI89 Sentinel — `Pui89/PUI89-All-Terrain-Inspection-Robot`
4. PUI89 AI Global SUV — `Pui89/PUI89-AI-Global-SUV`
5. PUI89 AI Step-Through Scooter — `Pui89/AI-Step-Through-Scooter`
6. Coconut Harvest AI — `Pui89/Coconut-Harvest-AI`

Shared AI Core is common infrastructure, not a seventh product.

Pinned main snapshots inspected:
- Shared AI Core: `eacf4bc42735ea261ff279901cb7469815f5dc00`
- AI HOME: `4871c3cfd373d113236252535e1a7665af5e8e3e`
- AI NOMAD: `8f7a1892665fc48097c0ae9b21d283fcc2ea3204`
- Sentinel: `7d2b4f5f74870f8d13fc13f766d836aed8cbfdf7`
- Global SUV: `787a8494176ac90f39b33ada9a9441d38282e93f`
- Scooter: `69805c65485312631421c953c4083265ccae0df3`
- Coconut: `b79bd33af2703b0bff1f0133dc50c303de972545`

## 2. Full capability/sensor inventory

- Shared AI Core catalogue contains **61 proposed perception capabilities**.
- The existing product capability matrix contains **344 product-capability assignments**.
- The existing modality completeness matrix contains **18 modality families × 6 products = 108 applicability rows**.
- Coverage taxonomy also contains 24 perception task IDs.
- The 61 catalogue entries are explicitly `REGISTERED_PROPOSED_NOT_IMPLEMENTED`; the 344 matrix rows remain `TEST_DEFINED_NOT_RUN`.
- The 108 modality rows remain `REVIEW_REQUIRED`; this is a completeness review, not a mandate to install all sensor families.

Relevant modality families include vision, thermal, acoustic/audio, gas/olfactory, tactile/force-torque, vibration, motion/IMU, humidity, moisture/water, pressure, air-quality/particulates, depth/ranging, light/UV/IR, electrical/magnetic, flow, water quality, chemical/biological and structural displacement/deformation.

**No capability has been silently marked implemented or passed.** Applicability requires a product ODD/requirement rationale. Unknown applicability remains REVIEW_REQUIRED.

## 3. GPT synthetic tests executed in this run

A deterministic standard-library Python harness was executed:
- Common six-product safety/observation policy suite: **23 tests, 23 PASS, 0 FAIL, 0 ERROR**.
- Product-specific synthetic scenario suite: **6 tests, 6 PASS, 0 FAIL, 0 ERROR**.
- Total this run: **29 test methods, 29 PASS, 0 FAIL, 0 ERROR**.

Covered synthetic cases:
- Six canonical products and product-specific candidate sensor allowlists.
- In-scope vs unrecognised modality.
- Stale and future timestamps.
- Missing/degraded observations (dropout).
- Missing/unknown calibration.
- NaN, infinity and out-of-range confidence.
- Privacy-disabled processing block.
- Missing coordinate frame.
- Time-sync skew threshold injection.
- Conflicting sensor values flagging.
- Dataset hash/provenance format check.
- OOD/unknown result must not be forced into a known class.
- Emergency-stop latch policy.
- Offline fallback must not actuate.
- Face/identity recognition prohibited.
- Cloud not required for safety decision.
- Actuator authority denied.
- Product-specific advisory boundaries for AI HOME, NOMAD, Sentinel, SUV, Scooter and Coconut.

**Evidence boundary:** these are GPT-authored synthetic policy tests, not imported repository-native tests. The tests do not execute the real adapters, perception models, model weights, ROS2/Gazebo/Webots, sensor drivers, production code or physical hardware. They do not establish model accuracy, latency, detection range, safety performance or product validation.

## 4. Source-level adapter audit

- Shared AI Core `config/product_e2e_adapter_registry.v0.1.json` is a specification/registry, not proof of six deployed integrations.
- Shared AI Core `pui89_core/product_adapters.py` implements proposal-only adapter structure; model backend and real inference are not established by the profile.
- AI HOME, NOMAD, Sentinel and Scooter adapter profiles declare `specification_only`, `model_backend.selected=false`, `training_authorized=false`, and `integration_status=not_verified`.
- SUV and Coconut manifests list positive/negative fixture paths for five contracts; path declarations alone do not prove the tests were executed or the runtime adapter is integrated.
- Safety boundary across adapters is advisory-only, human approval required, execution unauthorized and actuator commands disallowed.

### Product-specific focus and boundary

| Product | Synthetic scope focus | Critical boundary |
|---|---|---|
| AI HOME | Indoor objects/presence without identity, doorway/stair/obstacle context, local environment and safety alerts | No face ID, private-room surveillance or autonomous intervention |
| AI NOMAD | Near-field obstacle, floor/ramp/terrain, local spatial awareness, luggage/user-task context | No remote surveillance or direct motor/brake command |
| Sentinel | Terrain, traversability, localization confidence, inspection evidence, robot health | Human-supervised inspection; no autonomous hazardous entry or retired screening scope |
| Global SUV | Road users, lane/road geometry where supported, water/flood/weather hazard context | Advisory/read-only; no steering, throttle, braking or propulsion commands |
| Step-Through Scooter | Rider-centric hazards, wet-road/water, visibility and dynamics context | Rider retains control; no steering/throttle/braking commands |
| Coconut Harvest AI | Fruit/bunch detection, maturity class, localization, occlusion/count uncertainty, harvest-zone assessment | No autonomous cutting or unverified reach claim |

## 5. Repository-native test execution status

Repository test files and workflows were inventoried from pinned main trees, but were **not executed in this GPT runtime**. Examples:
- AI HOME: `tests/test_shared_core_v01.py`, `tests/test_indoor_perception.py`, `tests/test_safety_gate.py`, `tests/test_g1_home_invalid_action_boundary.py`.
- NOMAD: `tests/test_shared_core_v01.py`, `tests/test_core.py`, `tests/test_g1_nomad_finite_contracts.py`, `tests/test_nomad_side_by_side_sim.py`.
- Sentinel: `tests/test_pui89_shared_core_v01.py`, `tests/test_fusion.py`, `tests/test_sensor_quality.py`, `tests/test_fault_monitor.py`, `tests/test_g1_sentinel_navigation_boundaries.py`, plus broad simulation/evaluation suites.
- SUV: `tests/test_contracts.py`, `tests/test_shared_contract_adapter.py`, `tests/test_shared_core_v01.py`, `tests/test_safety.py`.
- Scooter: `tests/test_shared_core_v01.py`, `tests/test_g1_scooter_unknown_surface.py`, `tests/test_motorcycle_risk_scenarios.py`.
- Coconut: contract fixtures and broad dataset/ground-truth/leakage, maturity, perception, safety and workflow suites including `tests/test_pui89_coconut_shared_core_adapter.py`, `tests/test_audit_dataset_split_leakage.py`, `tests/test_coconut_maturity_model.py`, `tests/test_g1_coconut_safety_boundaries.py`.

Why not marked PASS: repository files were inspected remotely through GitHub source access; no complete pinned checkout was available in the execution runtime to import and run those test suites. No Actions quota was consumed.

## 6. Dataset, ground truth and benchmark

Not verified by this run:
- commercial-use and ML-training rights for every media file/model/dependency;
- source-level provenance and rights evidence;
- simulator-generated ground truth with deterministic geometry/physics/sensor metadata;
- train/validation/test split leakage and near-duplicate detection;
- class coverage, label quality and uncertainty policy;
- benchmark runs and metrics such as precision/recall, per-class recall, mAP/IoU where relevant, calibration error, OOD AUROC/FPR, latency, throughput and resource use.

No human annotation or correction should be silently introduced into synthetic-only research tracks. No Kaggle, paid compute, China-origin/control dependency or unverified pretrained weights.

## 7. Remaining actions

**P0**
1. Obtain a complete pinned source checkout in a local CPU environment and run repository-native tests for Shared Core and all six products.
2. Recover precise Shared AI Core Security Monitor CI failure evidence; previous failed job logs were unavailable (404), so root cause remains unconfirmed.
3. Verify adapter code, contract schema versions, fixture execution and product integration, not merely profile/manifest declarations.
4. Resolve AI HOME sensor baseline through controlled requirements change: current factory handover Rev X1 says RGB+IR/night capability and depth candidate; a camera-free concept must not silently override it.

**P1**
5. Execute product-specific deterministic scenarios for fusion, time sync, calibration drift, dropout, OOD, contradictory sensors, privacy, storage/network outage and recovery.
6. Audit dataset rights, ground truth, leakage and benchmark evidence.

**P2**
7. HIL and physical EVT only after traceable non-China-origin hardware, approved CAD/BOM, calibrated instruments and safe test procedures exist.

## 8. Final assessment

**GPT synthetic policy suite: PASS (29/29).**  
**61-capability implementation: NOT VERIFIED.**  
**344 capability/product test assignments: NOT RUN against actual implementations.**  
**108 sensor-family applicability reviews: REVIEW REQUIRED.**  
**Repository-native tests: NOT RUN in this runtime.**  
**AI/model accuracy, sensor hardware, HIL, physical EVT and certification: NOT VERIFIED.**

Portfolio campaign remains **IN PROGRESS / NOT VERIFIED**. This report must not be represented as a product qualification, factory manufacturing release or certification.
