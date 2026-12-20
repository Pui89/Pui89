# PUI89 Agent Skills — Free-Only Foundation

**Status:** DOCUMENTED. These are reusable agent instruction files, not software implementations, trained models or validation evidence.

## Purpose

Provide vendor-neutral procedures for PUI89 research, Edge AI, sensor intelligence and robotics while preserving zero-cost, sourcing, safety and evidence requirements.

## Skill catalog

| Skill | Purpose |
|---|---|
| `free-only-resource-gate` | Screen tools, models, datasets and infrastructure for total cost, rights, provenance and origin. |
| `evidence-first-engineering` | Separate proposed, implemented, tested and validated work. |
| `synthetic-ground-truth` | Define deterministic synthetic data and ground truth without human annotation or AI pseudo-labels. |
| `edge-ai-deployment-planning` | Plan offline/edge deployment and hardware-specific evaluation without assuming compatibility. |
| `sensor-fusion` | Specify timestamps, calibration, coordinate frames, uncertainty and sensor-failure handling. |
| `robotics-safety-review` | Review hazards, safe states, human oversight and verification gaps. |
| `google-skill-adoption-review` | Screen Google Agent Skills and dependencies for cost, permissions, data flows and vendor lock-in. |

## Manual use — no installation required

1. Open the relevant `SKILL.md`.
2. Copy its instructions into an AI assistant that you already have access to.
3. Ask the assistant to apply the procedure to one defined task.
4. Review suggested commands, code and external dependencies before execution.
5. Save actual evidence and update project status only after work is performed.

The Markdown files are free to read and use. This does **not** make an AI assistant, API, MCP server, model hosting, cloud compute or other external service free. Check each platform's current terms and limits.

## Adoption gates

- Discover → Screen → Approve → Implement → Test → Validate.
- Unknown cost, licensing, provenance, origin, permissions or data flows = HOLD.
- No paid service, API, cloud compute, GPU, purchase, billable workflow, merge or deployment without explicit approval.
- Inspect third-party skill instructions, scripts, dependencies and permissions before use.
- Prefer local/offline and vendor-neutral methods where practical.

## PUI89 engineering constraints

- No human annotation, manual label correction or AI pseudo-labels for research ground truth.
- Permitted ground truth: simulator state, geometry, physics, sensor measurements and deterministic metadata/rules.
- Unsupported ground truth = UNKNOWN.
- Synthetic results are not physical validation.
- Exclude China-origin or China-controlled hardware, sensors, robotics components, compute, AI models/weights, cloud/infrastructure and platform dependencies.
- Dataset/model rights, privacy, provenance and SHA-256 must be checked before adoption.

## Current implementation status

- Skill documents: **DOCUMENTED** in this branch.
- Manual copy/paste use: available; not yet demonstrated in an external agent.
- Agent installation: **NOT YET IMPLEMENTED**.
- Automated lint/tests: **NOT YET TESTED**.
- Product integration: **NOT YET IMPLEMENTED**.
- Operational validation: **NOT YET VERIFIED**.


## Local metadata check

A dependency-free validator is included:

```bash
python agent-skills/scripts/validate_skills.py
```

It checks that each `skills/*/SKILL.md` has required frontmatter, a valid unique name matching its folder, a non-empty description within the length limit, and a non-empty instruction body. It does not execute skills or validate runtime behavior, security, licensing or research quality. Python 3 is required; no package installation is needed.
