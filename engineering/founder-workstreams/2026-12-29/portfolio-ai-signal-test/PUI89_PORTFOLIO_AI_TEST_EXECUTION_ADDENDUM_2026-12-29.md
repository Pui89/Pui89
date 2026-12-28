# PUI89 Portfolio AI Test Campaign — Execution Addendum
Date: 2026-12-29
Status: IN PROGRESS / NOT VERIFIED

## New GPT-run synthetic execution
A second GPT-authored, deterministic, standard-library fault-injection suite was executed in an isolated Python runtime:
- 17 test methods passed; 0 failures; 0 errors.
- Each test exercises all six canonical product profiles where applicable.
- Cases: in-scope modality, out-of-scope modality, stale/future timestamps, dropout/degraded quality, calibration missing, invalid confidence, privacy denied, coordinate-frame mismatch, sensor conflict, time-sync skew, NaN/Inf values, emergency-stop latch, network-loss fallback, raw-media upload disabled, identity inference disabled, and actuator authority denied.
- This is a synthetic policy/contract harness. It does not import or execute the actual product repositories, Shared AI Core adapters, perception models, sensor drivers, or simulators. It is not product validation.

Previous GPT synthetic common-contract suite: 18/18 passed (as recorded in the parent campaign audit). Combined GPT-authored synthetic checks: 35 test methods, but they are not equivalent to 35 repository-native tests.

## Source-level adapter findings
Inspected Shared AI Core main:
- `config/product_e2e_adapter_registry.v0.1.json` declares exactly six products but explicitly sets `status: specification_only`.
- Global boundary is advisory-only; human approval required; execution unauthorized; actuator commands prohibited.
- `pui89_core/product_adapters.py` describes proposal-only adapters around an independently approved backend; it does not contain model inference, model weights, training, hardware access, or actuation.
- Product profiles inspected in AI HOME, AI NOMAD, Sentinel and Scooter state `status: specification_only`, `model_backend.selected: false`, `training_authorized: false`, and `integration_status: not_verified`.
- Global SUV and Coconut adapter manifests list positive and negative contract fixture paths; this is fixture declaration, not evidence that their full runtime integrations are verified.
- Central profile index is `tracking_only` and reports every product integration as `not_verified`.

## Shared AI Core CI failure investigation
Two failed Security Monitor runs were identified:
- Run 50250572659, commit b485e7aa5555fd646538e0d119995d66c69725d2
- Run 50250549744, commit f887e59d26b978ae8d16f07208a464511ddfea2f

Both runs contain one failed job, `Read-only repository security checks`. GitHub's jobs endpoint returned no step details, and the job-log download endpoint returned 404 BlobNotFound. Therefore the precise finding(s) causing the failure cannot be established from retained evidence. Do not infer a secret leak or any other root cause. The workflow executes `python3 -m pui89_core.repository_monitor --github-summary`; the monitor exits nonzero only when its scan reports at least one critical finding. This makes critical findings a hypothesis to investigate, not a confirmed diagnosis. No rerun was triggered.

## P0 remaining
1. Re-run the security monitor locally against a complete, pinned Shared AI Core checkout; preserve the redacted JSON report and exact finding paths/lines.
2. Fix confirmed critical finding(s) only; rerun the same local command and unit tests.
3. Execute repository-native `tests/test_product_adapters.py`, `tests/test_repository_monitor.py`, schema fixtures, and each product's existing tests against pinned commits. This GPT session has not yet executed those repository-native suites.
4. Verify each product adapter profile/manifest is actually wired to the Shared AI Core contract version; profile files and fixture declarations alone are insufficient.
5. Resolve AI HOME camera-free vs RGB/IR baseline via controlled product requirement decision before sensor acceptance testing.

## P1 remaining
- Deterministic per-product scenarios must cover fusion, timestamp synchronization, clock skew, calibration drift, missing/stale streams, contradictory sensors, OOD/unknown classes, privacy denial, storage/network outage, and safe fallback.
- Dataset rights, provenance, ground-truth generation, train/validation/test split leakage, and benchmark metrics remain unevaluated by this addendum.
- Do not treat modality candidate lists as a requirement to install every modality. Keep non-applicable sensors excluded only with a documented ODD/rationale.

## P2 blocked pending physical articles
HIL, sensor calibration bench, EMI/EMC, thermal, ingress, vibration, braking/traction, actuator interlock, and physical EVT tests cannot pass without traceable non-China-origin hardware, calibrated instruments, test fixtures, and recorded measurements.

## Evidence boundary
No model accuracy, sensor performance, functional safety, hardware reliability, regulatory conformity, certification, or product readiness is claimed. No GitHub Actions were launched by this addendum.
