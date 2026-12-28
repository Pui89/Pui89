# PUI89 Founder Workstream Execution Register — 2026-12-28

**Scope:** Founder-assigned product concept/architecture, CAD 3D/2D, engineering specifications and BOM/component selection for all six active products.  
**Status:** Active execution baseline. All product branches below are draft PRs and are NOT MERGED.

## Summary

| Product | Concept / architecture | CAD 3D / 2D | Engineering specifications | BOM / component selection |
|---|---|---|---|---|
| AI HOME | IN_PROGRESS | IN_PROGRESS | IN_PROGRESS | HOLD |
| AI NOMAD Series 01 | IN_PROGRESS | IN_PROGRESS | IN_PROGRESS | HOLD |
| Sentinel | IN_PROGRESS | IN_PROGRESS | IN_PROGRESS | HOLD |
| AI Global SUV | IN_PROGRESS | HOLD | IN_PROGRESS | HOLD |
| Step-Through Scooter | IN_PROGRESS | HOLD | IN_PROGRESS | HOLD |
| Coconut Harvest AI | IN_PROGRESS | HOLD | IN_PROGRESS | HOLD |

## Draft PRs

- [AI HOME #183](https://github.com/Pui89/AI-Home-Safety-Robot/pull/183)
- [AI NOMAD #214](https://github.com/Pui89/AI-Mobile-Assistant-Robot/pull/214)
- [Sentinel #317](https://github.com/Pui89/PUI89-All-Terrain-Inspection-Robot/pull/317)
- [AI Global SUV #197](https://github.com/Pui89/PUI89-AI-Global-SUV/pull/197)
- [Step-Through Scooter #182](https://github.com/Pui89/AI-Step-Through-Scooter/pull/182)
- [Coconut Harvest AI #440](https://github.com/Pui89/Coconut-Harvest-AI/pull/440)

## Evidence boundaries
- AI HOME, NOMAD and Sentinel have concept-level 3D/2D artifacts. These are not released manufacturing CAD or dimensioned drawings with GD&T.
- SUV, Scooter and Coconut mechanical CAD remain HOLD because essential dimensions, interfaces, load cases or stability inputs are not yet approved. The input-closure registers specify what must be known before geometry is created.
- Component-selection registers are not approved BOMs. All entries remain HOLD until exact part identity, datasheet, price/date, mass, materials, lifecycle, origin, manufacturing site, ownership/control and commercial rights are evidenced.
- ZCOR-6 remains mandatory. Unknown origin/control is HOLD.
- No procurement, supplier outreach, prototype build, safety certification or manufacturing readiness is claimed.
- Draft PRs remain OPEN / UNMERGED. No user login, approval or manual merge is required or assumed.

## GitHub Actions budget
GitHub automatically triggered repository checks when draft PRs were opened. These were not used as the primary compute environment. No workflow reruns were requested. Further changes should be validated locally or through connected ChatGPT tools first, to avoid additional Actions usage.

## Next execution sequence
1. Close requirement and ODD inputs for all six products in parallel.
2. Complete exact-commit local CAD tests for the three concept models; produce native FreeCAD masters and STEP AP242 only after review.
3. Close package dimensions and interfaces for SUV, Scooter and Coconut before 3D/2D geometry.
4. Convert every component category into exact candidate MPNs only after manufacturer evidence and ZCOR-6 screening.
5. Complete engineering calculations and independent safety/verification plans before any prototype handoff.

## Automated check observations (read-only review)
- AI HOME: repository quality gate and security audit passed.
- NOMAD: repository quality gate and PUI89 security checks passed, but HOMEGUARD CI and HOMEGUARD Security test job failed during pytest collection because `tests/test_nomad_side_by_side_sim.py` could not import `simulation` (`ModuleNotFoundError`). The failure is in the existing test/package import path, not in the new documentation or CAD files. This is recorded as a separate software-integration blocker; no workflow rerun was requested.
- Sentinel: listed automated verification, Python tests, repository quality and security checks passed.
- SUV: listed repository quality, security and product contract checks passed.
- Scooter: listed repository quality, security and product contract checks passed.
- Coconut: listed repository quality, automated verification and security checks passed; two additional jobs were still queued at the time of inspection.
- GitHub automatically triggered these checks when draft PRs were opened or synchronized. They were not used as the main execution environment. No manual workflow reruns were requested.
