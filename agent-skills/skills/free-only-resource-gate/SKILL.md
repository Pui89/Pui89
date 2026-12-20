---
name: free-only-resource-gate
description: Screen tools, datasets, models, APIs, infrastructure and dependencies against PUI89 zero-cost, licensing, provenance, privacy and origin requirements before adoption.
---

# Free-Only Resource Gate

Use this skill before recommending, installing, downloading or integrating an external resource into PUI89.

## Procedure

1. Identify the exact resource, provider, version, intended use and all dependencies.
2. Separate source-code license from service pricing. Check API calls, hosted inference, compute, GPU, storage, bandwidth, quotas, trial expiry and account requirements.
3. Check commercial-use and AI-training rights for datasets and models. Do not infer permissions from public availability.
4. Record provenance, ownership/control, geographic origin and privacy implications.
5. Apply PUI89 exclusions: do not adopt China-origin or China-controlled hardware, sensors, robotics components, compute, AI models/weights, cloud/infrastructure or platform dependencies.
6. Check whether the resource can run locally/offline using already available equipment.
7. Produce a decision: PASS, CONDITIONAL/HOLD or REJECT, with evidence and unresolved questions.

## Rules

- Unknown price, rights, provenance, origin or permissions = HOLD.
- Never claim “free” without checking the complete usage path.
- Never create billable resources, accounts, API keys, workflows or deployments.
- Do not upload private or sensitive project data to an external service without authorization.
- Prefer vendor-neutral formats and replaceable dependencies.

## Output

Report: resource/version; intended purpose; direct and indirect cost; license/rights; provenance/origin; privacy/security; local/offline feasibility; dependencies; evidence; decision; conditions.
