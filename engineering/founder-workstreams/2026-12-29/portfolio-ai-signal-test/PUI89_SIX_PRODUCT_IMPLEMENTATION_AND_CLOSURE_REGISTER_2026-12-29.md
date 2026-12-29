# PUI89 Six-Product Implementation & Closure Register — 2026-12-29

**Register status: OPEN / EVIDENCE-GATED.** This file is the portfolio-level execution record, not a declaration that products are qualified.

## Scope and execution rules

Exactly six active products are tracked: AI HOME, AI NOMAD, Sentinel, Global SUV, Step-Through Scooter, and Coconut Harvest AI. Shared AI Core is infrastructure, not a seventh product. PUI89-MOS remains private. No paid APIs, cloud compute, hosted runners, dependency installation, factory dispatch, or hardware work is authorized by this register. Unknown origin, ownership, test evidence, or safety status means HOLD.

## What GPT implemented in this change

- Added \`tools/pui89_portfolio_native_test_runner.py\`, an offline-first runner that discovers the six local repositories, records each repository HEAD SHA, runs only the already-installed local \`python -m pytest -q\`, captures per-repository logs/exit codes, and writes timestamped JSON/text evidence.
- Runner does not clone repositories, install packages, invoke GitHub Actions, or use paid services. Missing repositories and unavailable pytest are reported as skipped/not-run, never as passes.
- Sentinel draft PR #319 adds inspection-domain fusion terminology, required-modality gating, optional calibration-ID presence gating, and regression test definitions. It is still draft/unmerged/unexecuted and does not remove the remaining legacy screening package.

## Portfolio closure matrix

| Product / workstream | Source evidence | Native tests | AI/model/sensor evidence | Disposition |
|---|---|---|---|---|
| AI HOME | Advisory safety gate and adapter-facing indoor perception inspected | NOT RUN in pinned checkout | No deployed vision model, installed sensor evidence, stopping-distance validation, or HIL | HOLD — continue Rev A factory handover; design/BOM/ZCOR-6/safety freeze incomplete |
| AI NOMAD | Evidence-contract logic and software-only side-by-side simulator inspected | NOT RUN in pinned checkout | No robot physics, firmware, perception, traction/braking/payload or field validation | HOLD — software-only evidence |
| Sentinel | P0 legacy narcotics-screening conflict confirmed; PR #319 is partial remediation | NOT RUN; PR additions also NOT RUN | Deterministic weighted vote only; no validated multimodal fusion or calibration | BLOCK — isolate/remove legacy screening and reconcile imports/tests before acceptance |
| Global SUV | Advisory provenance/timestamp safety code inspected | NOT RUN in pinned checkout | No production ECU/CAN/brake/steer integration, vehicle tests or homologation evidence | HOLD — advisory baseline only |
| Step-Through Scooter | Synthetic advisory road-risk baseline inspected | NOT RUN in pinned checkout | No production vehicle integration or road/functional-safety validation | HOLD — advisory baseline only |
| Coconut Harvest AI | Global RGB histogram maturity baseline inspected | NOT RUN in pinned checkout | No fruit detector/localizer, calibrated readiness model, or rights-cleared orchard evaluation | HOLD — research baseline only |
| Shared AI Core | Adapter registry says specification-only; adapter is protocol/interface | NOT RUN as integrated six-product runtime | 61 capabilities remain proposed; 344 assignments are not runtime proof | HOLD — map each capability to source symbol, test, fixture and evidence |
| Dataset / Auto-GT / rights / leakage | No complete corpus/manifests or evidence package inspected | NOT RUN | Rights, origin/COO, deterministic geometry/physics/sensor GT, SHA-256 provenance, group split and leakage audits unverified | HOLD |
| Benchmarks | No benchmark execution evidence | NOT RUN | Accuracy, precision/recall, calibration, latency, robustness and resource measurements unavailable | NOT RUN |
| AI HOME manufacturing release | Existing P89-AH-HANDOVER-001 Rev A and RFQ addendum are preparation artifacts | N/A | No frozen production CAD/STEP/2D, complete approved BOM, supplier COO/ownership evidence, verified safety tests or prototype | NOT RELEASED — no factory dispatch/fabrication authorization |

## Capability mapping rule for the 61 proposed Shared AI Core capabilities

Do not invent implementation coverage. Each capability must have one traceability row with:
1. exact capability ID and approved requirement;
2. product applicability decision and rationale (applicable / not applicable / hold);
3. exact repository path and symbol, or \`NOT IMPLEMENTED\`;
4. native test ID and fixture, or \`NO TEST\`;
5. command, pinned commit SHA, environment and exit code;
6. result evidence path and reviewer/date.

The 344 product-capability assignments must be reconciled against this evidence. A registry entry, adapter protocol, README statement, synthetic test, or test definition is not runtime implementation proof.

## Sensor, fusion and fault-regression minimums

For every product-specific sensor profile, record required vs optional modalities, identity, calibration certificate/status/expiry, configuration, timestamps, synchronization tolerance, health, failure response, and safe degraded mode. Exercise missing required/optional sensors, stale/expired/mismatched calibration, clock skew, dropped frames, duplicate/correlated observations, contradictory evidence, out-of-distribution inputs, NaN/infinite/bool values, communication loss, power loss, and recovery. Do not label a weighted label vote as validated sensor fusion.

## Dataset and benchmark acceptance gates

- Rights gate: per-file license/permission, commercial-use status, source URL/owner, acquisition date, restrictions, derivative rights, and provenance; unresolved/NC/ND/research-only/unclear = reject/HOLD.
- ZCOR-6 gate: verify manufacturer, manufacturing site, country of origin, sub-tier origins, ownership/beneficial control and strategic relationships; unknown = HOLD.
- Auto-GT gate: deterministic simulator ground truth must bind geometry, pose, physics state, sensor model, timestamp and coordinate frame to each sample; generated pixels alone are not ground truth.
- Integrity gate: SHA-256 per source asset and derived artifact; immutable manifest; deduplication and group-level split by source asset/scene/session/site; no near-duplicate leakage across train/validation/test.
- Benchmark gate: independent held-out data, baseline comparison, task-specific metrics, confidence calibration, latency/memory/CPU/GPU reporting, fault/OOD tests, and reproducible commands/seeds. No accuracy claims without measured results.

## AI HOME release gates

Continue the existing P89-AH-HANDOVER-001 Rev A package as the single source of truth. This register does not create a duplicate RFQ. A single accountable turnkey prime contractor must deliver design, CAD, electrical/mechanical engineering, sourcing, fabrication, assembly, software integration, testing and handover. The current RFQ addendum is not manufacturing release.

Do not release until all of the following are signed and evidenced: controlled geometry/weight/CG and interface freeze; native CAD plus STEP and dimensioned drawings; drivetrain/traction/braking/stopping-distance analysis; battery/BMS/charger/electrical protection; E-stop and safe-state architecture; cybersecurity/privacy review; complete production-intent BOM with manufacturer part numbers and lifecycle; ZCOR-6 origin/ownership/sub-tier evidence; risk assessment and verification plan; and written founder authorization. No face recognition. No purchase, fabrication, energizing or motion test before the relevant gate.

## How to run locally

From a workspace containing the six repository folders as siblings:

\`\`\`powershell
python .\\Pui89\\tools\\pui89_portfolio_native_test_runner.py --root . --timeout 1800
\`\`\`

If the central repository folder is named differently, point to the script's actual path. If repositories are elsewhere, supply repeated \`--repo "AI HOME=C:\\path\\to\\AI-Home-Safety-Robot"\` arguments. The runner uses the current Python environment only; install nothing as part of the run. Run each repository in its own approved environment if dependencies differ. Preserve JSON/text artifacts and do not combine a skipped/not-run result with PASS.

## Closure definition

A workstream closes only when its acceptance criteria are met, a pinned commit and reproducible command are recorded, native tests pass where applicable, independent evidence is attached, safety and rights gates are satisfied, and unresolved risks are accepted by the authorized owner. A PR open, source edit, test addition, synthetic pass, or document is not closure.

**Current portfolio decision: NOT CLOSED.** Source-level work has advanced; repository-native execution, capability traceability, dataset/GT/leakage evidence, benchmarks, hardware validation, and AI HOME manufacturing release remain open.


## 2026-12-29 follow-on implementation

A new draft PR was opened in the private Shared AI Core repository:
- PR #684: https://github.com/Pui89/PUI89-Shared-AI-Core/pull/684
- Branch: gpt/dataset-sensor-benchmark-gates-20261229
- Adds structural validators for dataset rights declarations, ZCOR-6 evidence fields, SHA-256 integrity, deterministic simulator Auto-GT metadata, source/near-duplicate group leakage, sensor calibration/expiry/timestamp synchronization, and held-out classification benchmark metrics.
- Adds synthetic tests in tests/test_portfolio_evidence_gates.py.
- The PR is draft, unmerged, and native tests are NOT RUN. The new code validates supplied declarations and metadata only; it does not independently authenticate them or prove real-world dataset/model/sensor quality.

The existing Sentinel PR #319 remains draft/unmerged and remains a product acceptance BLOCK until the legacy narcotics-screening code is isolated or removed and all imports/tests are reconciled.

This follow-on implementation closes only the creation of validation tooling. It does not close the six product native suites, 61 proposed capabilities, 344 capability assignment executions, 108 sensor applicability decisions, benchmark measurements on a verified held-out corpus, or any physical EVT/manufacturing release gate.


## GPT documentation closeout — 2026-12-29

The consolidated documentation closeout record is [PUI89 GPT Documentation Closeout](PUI89_GPT_DOCUMENTATION_CLOSEOUT_2026-12-29.md). It closes the documentation-consolidation task for evidence accessible to GPT while explicitly keeping product engineering, native tests, datasets, benchmarks, physical EVT and manufacturing release open. See that record for the six-product disposition, twelve-topic register, documentation inventory, evidence gaps and exact reopening criteria.
