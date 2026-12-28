# PUI89 Zero-Omission Master Control Standard

- **Document ID:** PUI89-GOV-ZOC-001
- **Revision:** 1.0
- **Effective date:** 2026-12-28
- **Authority:** PUI89 portfolio governance
- **Applies to:** all six active products, all 12 canonical research topics, Shared AI Core, websites, repositories, engineering, manufacturing, verification, compliance and release artifacts.
- **Status:** CONTROL STANDARD PUBLISHED; item-level execution remains evidence-gated.

## 1. Mandatory rule

Nothing required may be silently omitted, assumed complete, hidden in an aggregate status, or approved without objective evidence. Every deliverable and every sub-deliverable must be individually identifiable and traceable. This rule applies to planning, implementation, reviews, handoffs, milestones, releases and future changes.

Parallelize independent work at the maximum practical rate. Do not parallelize conflicting writes to the same file, dependent engineering decisions before their inputs are stable, or safety-critical approvals. Speed never overrides completeness, safety, licensing, provenance or verification.

## 2. Portfolio scope lock

### Six active products
1. AI HOME Safety Robot
2. AI Mobile Assistant Robot (AI NOMAD; not a separate product named “AI NOMAD 2027”)
3. PUI89 All-Terrain Inspection Robot (Sentinel)
4. PUI89 AI Global SUV
5. AI Step-Through Scooter
6. Coconut Harvest AI

Shared AI Core is infrastructure, not a seventh product. Do not silently add, remove, merge or rename portfolio products.

### Twelve canonical research topics
C01 Coconut Appearance-Group Classification; C02 Occlusion-Aware 3D Coconut Localization; S01 Robot-Conditioned Terrain Traversability; S02 Physics-Guided Terrain Vibration and Robot-Anomaly Separation; H01 Privacy-Preserving Occupancy; H02 Multimodal Home-Hazard Detection; N01 Luggage Handling-Event Reconstruction; N02 Thermal Degradation Detection; V01 Road and Water-Hazard Perception; V02 Multimodal Vehicle-Risk Estimation; M01 Floodwater-Depth Estimation; M02 Two-Wheel Stability-Anomaly Detection. The canonical registry remains the authority for exact approved titles, scope, exclusions and product ownership.

## 3. Required register fields

Every controlled item must have:
- Unique immutable ID and parent ID
- Product/research topic/repository and workstream
- Requirement or deliverable description
- Accountable owner/role (never leave ownership implicit)
- Revision and source-of-truth location
- Status and status date
- Dependencies and interface references
- Acceptance criteria that are measurable or objectively reviewable
- Evidence URI/path, commit or artifact hash
- Test method, environment, command and result where applicable
- Reviewer/approver and approval reference
- Risk, blocker, deviation and change-request links
- Applicability decision and written rationale when excluded

If a field is not yet known, write UNKNOWN or NOT_ASSESSED and create a follow-up item. Never leave ambiguity disguised as a blank.

## 4. Controlled status vocabulary

Use the most conservative accurate status:
- NOT_ASSESSED — not yet item-by-item reviewed.
- NOT_STARTED — reviewed and not begun.
- IN_PROGRESS — work underway; evidence incomplete.
- BLOCKED — blocked by a named dependency, owner and resolution action.
- HOLD — deliberately paused pending a recorded decision.
- MISSING — required artifact or evidence is absent.
- DOCUMENTED — specification/document exists; implementation is not implied.
- IMPLEMENTED_UNTESTED — implementation exists; execution is not verified.
- TEST_DEFINED_NOT_RUN — test procedure exists; no retained run evidence.
- RUN_FAILED — executed and failed; retain logs and corrective action.
- UNVERIFIED — claim or artifact has not passed its required verification.
- VERIFIED — acceptance criteria passed with retained, revision-specific evidence.
- APPROVED — authorized reviewer approved the verified item for the stated scope.
- NOT_APPLICABLE — excluded only with documented rationale and authorized approval.

Do not use an unqualified “COMPLETE” status. VERIFIED is not APPROVED. A document, source file, simulation, synthetic image or test definition alone does not prove a physical product capability.

## 5. Mandatory completeness domains

For each product, decompose and track at minimum:
1. Product definition, users, use cases, operating environment and lifecycle.
2. Stakeholder, regulatory, market and system requirements.
3. Functional/non-functional requirements and measurable acceptance criteria.
4. System context, architecture, allocation, interfaces and trade studies.
5. Mechanical design, CAD, assemblies, drawings, GD&T/tolerances and design calculations.
6. Materials, finishes, processes, durability, repairability and end-of-life.
7. Electrical architecture, power budget, schematics, PCB, wiring, connectors, grounding, EMC and protection.
8. Sensors, signal catalogue, timing, calibration, coordinate frames, synchronization and fault handling.
9. AI/data/model architecture, dataset rights, provenance, preprocessing, training, evaluation, uncertainty and deployment limits.
10. Embedded, application, cloud/offline, robotics, control, communications, diagnostics and cybersecurity software.
11. Simulation models, assumptions, scenarios, reproducibility and validation limits.
12. Safety engineering, hazard analysis, risk controls, safe states, misuse and residual risk.
13. BOM, exact part numbers, manufacturer, datasheets, lifecycle, availability, pricing evidence and approved alternatives.
14. Country of origin, actual manufacturing location, ownership/control, subassemblies, raw materials and dependency provenance.
15. Manufacturing process, tooling, DFMA, assembly sequence, inspection, quality plan and supplier controls.
16. Verification matrix, test procedures, fixtures, calibration, environment, raw data, logs, failures and retests.
17. Reliability, maintainability, service intervals, spare parts, diagnostics and field support.
18. Standards applicability, regulatory strategy, technical file, declarations and certification evidence.
19. User instructions, installation, warnings, labels, training and service documentation.
20. Revision history, configuration baseline, approvals, release notes and archival evidence.

For each research topic, additionally track: research question, systematic literature search, novelty and related-work review, protocol, hypotheses, simulator specification, deterministic ground-truth definition, coordinate/units conventions, dataset schema, data rights, generator version, seed, coverage, splits/leakage audit, baselines, metrics, statistical analysis, ablations, robustness/fault tests, compute environment, logs, figures, tables, manuscript sections, references, journal scope/fees/open-access policy, submission files and reproducibility package.

## 6. Traceability requirements

Maintain bidirectional links:
- Stakeholder need → system requirement → subsystem requirement → architecture element → implementation item → verification method → result/evidence → approval.
- Research question → protocol → dataset/generator/ground-truth field → experiment → metric → result → figure/table → manuscript claim → citation/evidence.
- BOM line → manufacturer → exact part number → datasheet → manufacturing site/COO → ownership/control → materials/subassemblies → licence/certification → inspection/test → approved use.
- Hazard → hazardous situation → risk estimate → mitigation → implementation → verification → residual risk → approval.
- Change request → impacted requirements, CAD, drawings, BOM, software, datasets, tests, manuals, website and releases.

A broken or one-way trace is an open completeness issue.

## 7. PUI89 non-negotiable constraints

- Zero China-origin and zero China-controlled supply chain (ZCOR-6). Unknown origin, beneficial ownership, manufacturing location, material or critical dependency is HOLD, not approved.
- $0 / free-tool / no paid API, cloud, GPU, subscription or activation dependency unless separately authorized.
- Use only tools, assets, datasets, software, models and dependencies whose commercial-use, derivative, redistribution and provenance terms have been reviewed.
- Research core uses deterministic simulator-derived truth; do not substitute human annotations, human corrections or pseudo-labels for guaranteed simulator truth.
- Preserve privacy and cybersecurity by design; AI HOME does not use face recognition.
- Do not claim prototype, manufacturing, test, performance, compliance, certification, journal quartile or deployment status without matching evidence.
- Keep PUI89-MOS private. This control does not authorize changing repository visibility.
- Do not depend on founder login, manual PR merge or unavailable account recovery for execution claims.

## 8. Parallel execution and dependency control

Maintain separate work packages for independent disciplines and run them concurrently where interfaces are stable. Use explicit dependency edges and interface contracts. Serialize conflicting changes to the same artifact. Safety, provenance, legal/licensing and release approvals remain independent gates and cannot be bypassed by parallel completion.

Every blocker must state: blocked item ID, blocking dependency, accountable owner, impact, next action and review date. Escalate unresolved blockers; do not silently drop them.

## 9. Required audits

Run and retain an item-by-item audit:
- At work-package start and completion.
- Before every design review, handoff, prototype/factory package and milestone.
- Before every research submission or public release.
- Before every website update and product status claim.
- After any change to requirements, architecture, interfaces, BOM, code, datasets, risk controls or regulatory scope.

Each audit must check missing rows, orphan artifacts, broken trace links, unowned items, unknown dependencies, untested changes, stale revisions, duplicate/conflicting requirements, inconsistent EN/TH content, obsolete product names, evidence integrity, licensing/provenance, safety and cybersecurity impacts, and release packaging.

Audit output must list: items checked, VERIFIED/APPROVED items, missing items, blockers, conflicts, failed tests, exclusions with rationale, changed items, evidence references and residual risks. “No omissions found” is allowed only when the audited scope and evidence are enumerated.

## 10. Release and handoff gate

No handoff or release is complete until:
- Scope and configuration baseline are frozen.
- All applicable register rows are dispositioned.
- All mandatory acceptance criteria have evidence.
- All failures, deviations and residual risks are recorded and accepted by authorized roles.
- BOM and provenance checks pass.
- Safety, cybersecurity, licensing and compliance reviews are complete for the release scope.
- Drawings, source, tests, manuals, evidence and revision history are packaged.
- EN/TH, README, website and repository status are consistent.
- Independent completeness audit is recorded.

A gate may be BLOCKED or HOLD. It must never be passed by optimism, schedule pressure or documentation volume.

## 11. Change control

Every change receives a unique change ID, reason, author, date, affected item list, impact assessment, updated revisions, regression tests, review and approval. Update every impacted register and downstream artifact. Preserve superseded revisions and audit history; never silently overwrite evidence.

## 12. Starter register and local adoption

The portfolio-level starter register is `governance/PUI89_MASTER_COMPLETENESS_REGISTER_V1.0.csv`. It is a baseline inventory, not an assertion that the universe of work has already been fully decomposed. Expand it recursively into item-level records. Research-specific controls remain in the canonical research register. Local repository adoption files identify local scope and link back to this authority.

**Governing principle: NOTHING OMITTED. NOTHING ASSUMED. NOTHING APPROVED WITHOUT EVIDENCE.**
