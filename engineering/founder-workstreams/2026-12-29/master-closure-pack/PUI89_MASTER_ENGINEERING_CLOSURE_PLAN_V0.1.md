# PUI89 Master Engineering Closure Plan — v0.1

Date: 2026-12-29  
Status: WORKING ENGINEERING PLAN — NOT A DESIGN RELEASE, SAFETY CASE, CERTIFICATION OR MANUFACTURING AUTHORIZATION.

## Governance rules
1. Number every requirement; record source, rationale, priority, safety relevance, verification method, measurable acceptance criterion, configuration, owner, revision, evidence URI and reviewer.
2. Separate user targets, derived requirements, assumptions, design decisions and verified results. A target is not a frozen requirement until its boundary and test method are approved.
3. Do not invent dimensions, loads, ratings, component part numbers, supplier origin or regulatory conformity.
4. VERIFIED requires reproducible evidence. APPROVED requires an identified authorized reviewer. A passed software workflow does not verify physical safety or engineering.
5. AI remains advisory/assistive unless product-specific safety analysis authorizes bounded automation. Safety control must be independent, deterministic, fail-safe and testable.
6. Enforce ZCOR-6 across beneficial ownership/control, manufacturing site, sub-tier suppliers, raw materials, subassemblies, tooling/equipment and software/cloud dependencies. Unknown = HOLD.
7. CAD release sequence: envelope → packaging → component-aware assembly → interface control → dimensioned drawings/GD&T → manufacturing package.
8. Tests record configuration/revision, environment, instrumentation/calibration, raw data, operator, deviations, result and reviewer.

## Common stage gates
| Gate | Entry | Required evidence/output | Exit criterion |
|---|---|---|---|
| G0 Mission/ODD | Product intent | Intended use, users, environment, misuse, exclusions | ODD approved |
| G1 Requirements | G0 | Numbered system/subsystem requirements and traceability | Every requirement has source and measurable criterion or named TBD owner |
| G2 Architecture | G1 | Functional architecture, interfaces, safety partition, data/control flows | Interfaces reviewed |
| G3 Preliminary design | G2 | Envelope CAD, budgets, hazard analysis, candidate BOM | Assumptions explicit; no unresolved critical contradiction |
| G4 Detailed design | G3 | Component-aware CAD, calculations, drawings, evidence-backed BOM | Independent design review |
| G5 Verification readiness | G4 | Test procedures, fixtures, calibrated instrumentation, safety controls | Acceptance criteria frozen and procedures reviewed |
| G6 Verification | G5 | Test reports, anomalies, corrective actions | Release-critical tests pass or have approved disposition |
| G7 Validation | G6 | Intended-user/intended-environment evidence | Use cases validated |
| G8 Production readiness | G7 | Qualified suppliers, process controls, inspection, service and compliance file | Traceable supply chain and controls approved |
| G9 Release/lifecycle | G8 | Released configuration, service/recall/incident and end-of-life plan | Formal authorization |

## Requirement schema
Requirement ID, product ID, system/subsystem, text, source type/reference, rationale, priority, safety-related flag, verification method, acceptance criterion, test configuration, owner role, revision, status, evidence URI, reviewer, approval date, assumptions, dependencies and change impact. Source types: USER_NEED, REGULATION, STANDARD, HAZARD_CONTROL, INTERFACE, DERIVED, DESIGN_CONSTRAINT. Derived requirements link to parent and calculation.

## Product-specific closure priorities

### AI HOME — first physical prototype
Confirm indoor/condo ODD, floors, thresholds, slopes, doors, children/pets, spills, furniture and interactions. Reconcile target envelope 250–280 × 300–330 × 300–350 mm with Rev A 270 × 320 × 304 mm and 4–6 kg target (10 kg ceiling). Define payload, duty, runtime, charging, noise, speed, stopping, tipping, pinch/shear, thermal, battery, fire and recovery. Camera-free packaging is proposed, not approved; reconcile radar/ToF/ultrasonic/IMU/encoder/antenna coverage and privacy. Define manual stop, safe state, obstacle response and degraded modes. No face identification.

### AI NOMAD
Confirm Series 01 form factor, 35–40 L usable capacity, 8–9 kg target, 10 kg ceiling and whether empty mass includes battery/hardware. Validate net volume after installed components. Keep N01 luggage event reconstruction separate from N02 thermal function. Define human control, speed, braking, tip stability, thresholds, lift/handle loads, pinch points, thermal, battery and recovery. Resolve simulation test import path locally before any future PR sync.

### Sentinel
Freeze terrain/slope/step/obstacle/weather/dust/water/temperature/comms-loss/recovery ODD. Compare quadruped and alternatives against mobility, stability, payload, power and maintainability. Reconcile 18–22 kg complete mass and 2–4 kg payload; calculate dynamic foot/leg, fall and recovery loads. Define operator authority, communications-loss policy, geofencing and exclusion zones. Establish actuator, battery, ingress, EMC, fatigue, fall and recovery tests.

### AI Global SUV
Retain petrol-primary RWD Full HEV Series 1; E-AWD is a future conditional derivative. Freeze H-points, axle/track/tyre, mass/axle loads, crash structure, battery, cooling, exhaust/fuel and service envelopes. Treat 700 mm wading as unvalidated; define depth, speed, duration, current, surface, entry/exit, temperature, recovery and post-event inspection before test design. Establish braking, steering, torque arbitration, HV isolation, battery abuse, thermal, crashworthiness, emissions, cybersecurity and homologation workstreams. No road or water test based on concept CAD.

### Step-Through Scooter
Confirm rider/passenger/cargo payload, anthropometry, seat/step-through/floorboard, wheel/tyre, wheelbase, frame and suspension hardpoints. Define engine/MG/transmission, fuel, exhaust, battery/BMS, thermal separation, brakes and service clearances. Treat 200 mm water exposure as unvalidated; define duration, speed, current, ingress, post-event inspection and isolation. Preserve rider control of steering/throttle/braking; AI advisory only. Establish braking, stability, fatigue, lighting, EMC, battery, fuel/fire, noise/emissions and roadworthiness tests.

### Coconut Harvest AI
Survey tree/bunch height/mass/CG, spacing, slope, soil bearing, wind, access, overhead obstacles and transport. Reconcile 8–12 m first practical reach study, Founder 15 m vs 20 m comparison, later 0–20 m target and 20–30 m long-term research. Calculate boom bending/buckling/deflection/fatigue, joint/actuator forces, wind, stabilizer reactions, soil pressure, overturning and cutting/retention loads before boom CAD. Define positive bunch retention, controlled lowering, exclusion zone, emergency lowering, manual recovery and safe stow. No tree climbing or entry into suspended-load zone.

## Shared AI Core
Shared AI Core is infrastructure, not a seventh product. Define traceability, configuration, logging, health monitoring, data/model provenance, signed updates, cybersecurity, diagnostics, rollback and safety-state interface. Product safety controllers and hardwired protections must not depend on cloud or probabilistic AI. Define data minimization, retention, privacy, local-first behavior, communication-loss handling, SBOM, model cards, deterministic replay, regression, version pinning and rollback evidence.

## ZCOR-6 procurement evidence
For each item record exact manufacturer legal entity, product/MPN/revision, datasheet/drawing/material declaration/lifecycle, finished-item COO and critical subcomponent/material origin, actual manufacturing/assembly site, supplier/sub-tier legal entities and beneficial ownership/control/JVs/strategic ties, tooling/equipment/input origin, compliance declarations, commercial-use rights, dated source docs, reviewer, evidence hash and decision. Unknown COO/control, opaque ownership, prohibited origin/control, NC/ND/research-only rights, unverifiable certificates or broker-only listings without manufacturer traceability remain HOLD.

## Change control
Changes to mission, ODD, mass, envelope, powertrain, sensor, model, supplier, COO, firmware, safety control or acceptance criteria trigger impact analysis across requirements, hazards, CAD, BOM, software, tests, compliance and service. No silent substitutions. Preserve immutable revisions and SHA-256 evidence hashes.

## Release boundary
This plan defines work and evidence expectations only. It does not claim a product is built, safe, certified, compliant, production-ready or validated.
