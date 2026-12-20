---
name: google-skill-adoption-review
description: Screen Google Agent Skills and related dependencies for PUI89 use while preserving zero-cost, vendor-neutral and sourcing requirements.
---

# Google Skill Adoption Review

Use when considering a skill from google/skills or a Google product workflow.

## Procedure

1. Identify the exact upstream repository, skill name, revision/commit and license.
2. Read the complete SKILL.md and inspect referenced scripts, templates, dependencies and MCP configuration.
3. Identify all required accounts, network access, API keys, permissions, telemetry and data transfers.
4. Separate freely available source/instructions from paid or quota-limited Google products, APIs, cloud resources and hosted compute.
5. Check all dependencies against PUI89 origin/control restrictions. Do not adopt China-origin or China-controlled platform dependencies.
6. Check whether the skill can be used manually or with an already available free/local tool.
7. Record the exact scope and choose PASS, CONDITIONAL/HOLD or REJECT.
8. Pin the reviewed upstream revision. Re-review when the source or dependencies change.

## Rules

- A public GitHub repository does not make every service used by a skill free.
- Do not install all skills in bulk.
- Do not execute downloaded scripts before review.
- Do not provide secrets or private project data to an external MCP server without authorization.
- Unknown costs, permissions, data flows, origin or licensing = HOLD.
- Prefer adapting general methods into PUI89-owned, vendor-neutral instructions over hard dependency on one provider.

## Output

Upstream URL and revision; skill purpose; license; scripts/dependencies; permissions; data flows; direct/indirect costs; origin/control review; offline alternative; decision; evidence.
