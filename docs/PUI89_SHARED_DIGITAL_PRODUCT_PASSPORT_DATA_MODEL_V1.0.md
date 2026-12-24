# PUI89 Shared Digital Product Passport (DPP) Data Model

**Document ID:** PUI89-DPP-DM-001  
**Version:** 1.0.0  
**Status:** Proposed internal data model  
**Applies to:** The six existing PUI89 product families only

## Purpose

Define one common, machine-readable product passport and lifecycle-event structure that can be extended for all six product families. This is a specification and repository implementation; it is not a deployed database, factory integration, certification, or evidence that physical units exist.

## Product family namespace

| Product | Family code |
|---|---|
| Sentinel All-Terrain Inspection Robot Dog | `PUI89-SEN` |
| Coconut Harvest AI | `PUI89-CHV` |
| AI HOME | `PUI89-HOM` |
| AI NOMAD | `PUI89-NOM` |
| PUI89 AI Global SUV | `PUI89-SUV` |
| AI Step-Through Scooter | `PUI89-SCO` |

A proposed internal unit identifier follows `PUI89-{FAMILY}-{SEQUENCE}`, for example `PUI89-NOM-000001`. A UUID identifies the record/unit independently. Sequence numbers must be issued by an authorized registry before use; examples in this repository are templates only. IDs must never be recycled.

**Regulatory boundary:** PUI89 identifiers are internal identifiers. They do not replace a road vehicle VIN, statutory type approval, GS1 identifiers, an ISO-issued identifier, a certification mark, or a manufacturer's legally required marking.

## Files

- `schemas/product-passport.schema.json` — JSON Schema 2020-12 for the shared passport.
- `schemas/lifecycle-event.schema.json` — append-only lifecycle event schema.
- `examples/ai-nomad-passport.template.json` — explicitly non-operational example template.

## Data model

The passport holds identity, configuration/version references, supplier/component provenance, safety/compliance references, evidence references, lifecycle event references, privacy controls, and record timestamps. Product-specific fields should be added through versioned extensions only after review; do not fork the common identity fields.

Lifecycle events cover design release, supplier/component changes, manufacturing, inspection/testing, calibration, software/model updates, delivery, installation, maintenance, repair, incidents/recalls, and end-of-life. Events are append-only. Never silently overwrite an event: record a correction event with the prior event ID, reason, actor, time, and evidence.

## Evidence and integrity rules

1. No evidence reference means **NOT VERIFIED**; do not infer a pass.
2. Keep original source artifacts and record SHA-256 digests for integrity checking.
3. A SHA-256 digest detects content changes; alone it does not prove authorship, trusted time, truth, or authorization.
4. For controlled releases, add a signed manifest and key custody, rotation, and revocation procedures before claiming authenticity.
5. Preserve provenance, commercial-use and AI-training rights where relevant, privacy review, and country-of-origin status for components, models, dependencies, and infrastructure.
6. Never put credentials, private keys, personal data, or non-public supplier information in a public QR target or public repository.

## QR / Data Matrix resolution

A future physical label may encode a stable HTTPS resolver URL or opaque identifier that resolves to an approved public view. The public view must be allowlisted and must not expose internal event logs, personal data, security-sensitive configuration, supplier-confidential information, or unapproved evidence. QR labels are **not implemented** by this schema.

## Access, retention, and operations

Before operational use, define role-based access, authenticated write access, append-only audit logs, retention/deletion rules, backup and restore tests, export and migration formats, incident response, and a responsible record owner. Public read access and internal write access must be separated.

## Product-specific extension focus

- **SEN:** mobility assemblies, actuators, battery, sensors, safety interlocks.
- **CHV:** harvesting assemblies, contact surfaces, sensors, field-service parts.
- **HOM:** sensors, privacy configuration, network/security components; no face-identification field is defined.
- **NOM:** wheels, drive components, battery, thermal management, luggage-handling assemblies.
- **SUV:** statutory VIN and vehicle approvals remain separate; record software, safety, component and service references.
- **SCO:** statutory vehicle identifiers/approvals remain separate; record engine, battery, electric-assist, braking and service references.

## Implementation gates

| Gate | Required evidence | Current status |
|---|---|---|
| Specified | Reviewed schemas and data dictionary | DOCUMENTED in this repository |
| Implemented | Registry/service, access control, event store, QR resolver | NOT YET IMPLEMENTED |
| Tested | Schema validation, security, backup/restore, audit tests | NOT YET TESTED |
| Validated | Factory/service workflow and independent evidence review | NOT YET VALIDATED |
| Operational | Authorized production use and controlled ownership | NOT OPERATIONAL |

## Standards to assess (not compliance claims)

Assess applicability of ISO 9001, ISO 10007, ISO/IEC 15459, ISO/IEC 16022 (Data Matrix), ISO/IEC 18004 (QR Code), relevant GS1 specifications, and applicable vehicle/product regulations. No compliance, certification, GS1 registration, or regulatory approval is claimed.

## Versioning

Changes to required fields, enumerations, identity rules, or event semantics require a version increment and migration note. Preserve historical schema versions so old records remain interpretable.
