# PUI89 Six-Product Source and Test Gap Audit — 2026-12-29

**Status:** source review extended; repository-native execution NOT RUN; no product is qualified by this audit.
**Scope:** six canonical product repositories plus Shared AI Core adapter registry and adapter implementation.
**Execution policy:** no GitHub Actions jobs were started; no paid services, external compute, hardware, or factory dispatch were used.

## 1. What was actually inspected

The following repository-native test modules and corresponding implementation files were fetched from GitHub and inspected as source (this is not a test execution):

| Product | Test modules inspected | Implementation evidence inspected | Source-review result |
|---|---|---|---|
| AI HOME | `tests/test_shared_core_v01.py`, `tests/test_indoor_perception.py`, `tests/test_safety_gate.py` | `src/pui89_home/safety_gate.py`, `pui89_perception/indoor.py` | Fail-closed advisory logic is present; indoor module explicitly says it does not run a vision model or control hardware. |
| AI NOMAD | `tests/test_shared_core_v01.py`, `tests/test_core.py`, `tests/test_nomad_side_by_side_sim.py` | `src/homeguard_ai/core.py`, `simulation/nomad_side_by_side_sim.py` | Deterministic evidence contracts and software-only side-by-side safety simulator are present; simulator explicitly is not firmware, physics simulation, or perception. |
| Sentinel | `tests/test_pui89_shared_core_v01.py`, `tests/test_fusion.py`, `tests/test_sensor_quality.py`, `tests/test_g1_sentinel_navigation_boundaries.py` | `src/narcotics_platform/fusion.py`, `screening.py`, `sensor_quality.py` | **P0 mission/scope conflict** (details below). Fusion and sensor-quality references are deterministic code, not validated field sensor fusion. |
| Global SUV | `tests/test_contracts.py`, `tests/test_safety.py` | `pui89_car/safety.py`, contracts test | Advisory-only validation and timestamp checks are present; no vehicle-control integration is evidenced by these files. |
| Step-Through Scooter | `tests/test_shared_core_v01.py`, `tests/test_motorcycle_risk_scenarios.py` | `src/pui89_motorcycle/risk_baseline.py` | Deterministic synthetic road-risk rules only; module explicitly says never use for real riding. |
| Coconut Harvest AI | `tests/test_pui89_coconut_shared_core_adapter.py`, `tests/test_coconut_maturity_model.py`, `tests/test_audit_dataset_split_leakage.py` | `pui89_models/coconut_maturity.py` | CPU-first global RGB histogram classifier and synthetic training tests; no fruit detector/localizer or calibrated confidence is implemented in this model file. |

Shared AI Core files inspected:
- `config/product_e2e_adapter_registry.v0.1.json`
- `pui89_core/product_adapters.py`

The registry explicitly has `status: specification_only`. The adapter module explicitly states it does not contain a neural network, load weights, train, access hardware, or issue actuator commands. Its backend is a protocol/interface for a future separately approved model.

## 2. Critical source-review findings

### P0 — Sentinel product mission conflicts with active source package

The Sentinel adapter registry defines Sentinel as an all-terrain industrial/infrastructure inspection robot and explicitly excludes narcotics detection/screening, X-ray screening, forensic spectra, autonomous enforcement, and unattended hazardous entry.

However, Sentinel's inspected source tree contains:
- `src/narcotics_platform/screening.py`, whose supported classes include amphetamine, heroin, methamphetamine crystal, narcotic unknown, and unknown substance.
- `src/narcotics_platform/fusion.py`, whose empty-input fallback label is `unknown_substance`.
- `tests/test_fusion.py`, which explicitly tests fusion of an `amphetamine` label.

The Shared AI Core adapter has an explicit Sentinel excluded-term guard, but that does not remove the contradictory legacy product-specific screening package or make its tests aligned with Sentinel's approved mission.

**Disposition:** BLOCK Sentinel product-level AI acceptance until the product owner resolves the scope. Recommended safe remediation is to quarantine/deprecate the narcotics-screening package and replace it with inspection-domain fusion contracts (terrain, obstacle, thermal anomaly, asset condition, sensor health), followed by tests that reject retired screening labels. Do not silently reinterpret the current package as an inspection system.

### P1 — Sensor quality may report usable while a modality is missing

In `src/narcotics_platform/sensor_quality.py`, `assess_sensor_quality` records unavailable modalities in `missing_modalities` and adds a reason, but its `usable` expression does not require `missing` to be empty. A set with one available high-quality sensor and one unavailable sensor can therefore be marked usable while also reporting a missing modality.

**Required regression:** assert expected policy for each required-vs-optional modality profile. If a modality is safety-critical/required, missing it must make the aggregate unusable; optional modalities must be explicitly declared optional in a product-specific profile. The current generic helper has no required/optional policy input.

### P1 — Calibration metadata is not enforced by the Sentinel sensor-quality helper

`SensorStatus` contains `calibration_id`, but the inspected quality evaluator does not validate its presence, calibration validity, calibration age, or calibration status. It checks quality, availability and synchronization only.

**Required regression:** missing, expired, invalid and mismatched calibration records; calibration status must be tied to the sensor identity and measurement configuration. Until implemented, do not claim calibration validation from this helper.

### P1 — Fusion implementation is a deterministic weighted label vote, not a validated multimodal model

`MultimodalFusion.fuse` sums `quality × confidence` by label and derives agreement from winning modality count. The inspected code does not establish sensor independence, cross-modal time alignment, calibration compatibility, correlated-error handling, spatial registration, physical consistency, or an empirically validated confidence calibration.

**Required regression/evidence:** repeated observations from one modality, duplicate/correlated sensors, timestamp skew, contradictory observations, missing modalities, low-quality inputs, out-of-distribution labels, and confidence calibration on held-out rights-cleared data. Until then call it a deterministic fusion baseline, not validated sensor fusion.

### P1 — Coconut model is not fruit detection or harvest-readiness prediction

The inspected `coconut_maturity.py` extracts global RGB histograms/means/standard deviations. Its own limitations state that it has no fruit localization/object detection, appearance classes are not botanical maturity or harvest-readiness certification, and probabilities are uncalibrated. Its tests train on generated feature prototypes, not a rights-cleared orchard dataset.

**Disposition:** research baseline only. Do not use its class output to authorize harvesting, calculate yield, or assert maturity accuracy. Implement separate fruit localization, bunch/fruit association, occlusion handling, calibrated uncertainty and orchard-held-out evaluation before those claims.

### P1 — AI HOME indoor perception is an adapter-facing decision layer, not an AI perception model

The inspected module says candidate detections are supplied by a future local vision adapter; it does not execute a vision model. It uses camera availability as a required input. The module also relies on upstream calibrated distance and does not infer distance from bounding-box size. This is consistent with conservative software policy but does not prove camera hardware, IR/night capability, distance sensor calibration, or perception performance.

### P1 — NOMAD simulator is not robot physics, perception or firmware

The inspected side-by-side simulator explicitly declares synthetic already-estimated inputs and says it is not firmware, a physics simulator, a perception system, or evidence of physical safety. Its tests are useful software boundary regression tests only. Real sensor timing, wheel odometry, traction, braking, payload, stability, obstacle clearance and human-following performance remain unverified.

### P1 — SUV and Scooter tests are software policy tests, not vehicle integration

SUV safety code validates timestamp/provenance/integrity and blocks physical-control wording; Scooter risk baseline accepts synthetic structured inputs and returns advisory-only risk states. The inspected files do not demonstrate integration with production automotive sensors, ECU/CAN, brake/steer/throttle control, functional safety, road testing or vehicle homologation.

## 3. Test execution status — do not overstate

| Evidence class | Current result |
|---|---|
| GPT-authored cross-product synthetic policy suite from this campaign | 29/29 PASS (synthetic only; previously recorded) |
| Repository-native test modules fetched and source-inspected | 6/6 products: source review performed |
| Repository-native test suites executed in a pinned checkout | NOT RUN |
| 61 proposed Shared AI Core capabilities executed against real product implementations | NOT RUN; catalog is proposed, not evidence of implementation |
| 344 product-capability assignments | NOT verified against runtime implementations |
| Sensor modality applicability matrix (108 rows) | Review required; applicability is not proof of a sensor being installed or validated |
| Fusion/calibration/time-sync/fault injection | Partial synthetic/reference-code review only; no full integration execution |
| Dataset rights, deterministic GT, leakage across real source assets | NOT VERIFIED |
| Model accuracy, precision/recall, calibration, latency, robustness benchmarks | NOT RUN |
| HIL / physical EVT / stopping-distance / environmental testing | WAITING FOR HARDWARE |
| AI HOME factory RFQ/EVT addendum | Prepared as supplement to existing Rev A handover; not manufacturing release |
| Factory dispatch | NOT SENT |

## 4. Next execution gates

1. Resolve Sentinel P0 scope conflict before accepting its AI/perception package.
2. Obtain a complete, pinned source checkout and reproduce each repository's documented environment without installing paid or unapproved dependencies; then run each native suite locally/CPU-side and preserve raw logs, commit SHA, command, environment and exit code.
3. Add missing-modality and calibration-validity regression tests to the Sentinel sensor-quality helper only after required/optional sensor profiles are approved.
4. Add fusion tests for duplicate modalities, timestamp skew, cross-sensor contradictions, correlated evidence, OOD abstention and calibration; label current code as deterministic baseline.
5. For all six products, map each of the 61 proposed capability IDs to exact source symbol, test ID, fixture, expected result and evidence artifact. Mark NOT IMPLEMENTED/NOT APPLICABLE/HOLD where appropriate; do not force every modality onto every product.
6. Dataset gate: source-level rights and license evidence, origin/COO where relevant, deterministic simulator GT with geometry/physics/sensor metadata, SHA-256 provenance, group-level split isolation and independent held-out evaluation.
7. AI HOME factory gate remains G0–G5. Do not purchase, fabricate, energize or test motion until design freeze, safety requirements, approved BOM/ZCOR-6 evidence and written founder authorization are complete.

## 5. Limitations of this audit

This audit fetched and inspected selected source files through the GitHub connector. The complete repositories were not available as a local pinned checkout in the current execution environment, so native test commands were not run. File existence and source inspection do not prove runtime integration. No physical system, sensor, model weights, dataset corpus, factory, or supplier was accessed or validated.
