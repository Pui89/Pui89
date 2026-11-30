# PUI89 Agent Skills, Agents, MCP & Plugins Reuse Policy

**Policy ID:** PUI89-ENG-GOV-AGENT-001  
**Version:** 1.0  
**Effective date:** 30 November 2026  
**Applies to:** PUI89 Shared AI Core, all six active products, research repositories, website, documentation and engineering workflows.

## 1. Purpose

PUI89 follows **Search First → Verify → Reuse → Integrate → Build Only What's Missing**.

Before creating a new Agent Skill, AI Agent, MCP server, plugin, agent workflow or orchestration component, inspect the nine designated upstream repositories below. The goal is to reuse suitable, maintained capabilities, reduce duplicated engineering and avoid unnecessary dependencies. This policy does not authorize installation, downloads, account creation, service activation or purchases.

## 2. Required discovery sources

Search the repositories relevant to the task; inspect all nine when the task is broad or cross-project.

| # | Source repository | Primary discovery areas |
|---|---|---|
| 1 | [Anthropic Skills](https://github.com/anthropics/skills) | Documents (DOCX, XLSX, PDF, PPTX), frontend design, MCP development and reusable workflow skills |
| 2 | [Anthropic Knowledge Work Plugins](https://github.com/anthropics/knowledge-work-plugins) | Business, sales, finance, legal, engineering and knowledge-work plugins |
| 3 | [Vercel Agent Skills](https://github.com/vercel-labs/agent-skills) | React, web performance, frontend, web design review and deployment workflows |
| 4 | [Hugging Face Skills](https://github.com/huggingface/skills) | Models, datasets, training, evaluation, Gradio, Spaces and research workflows |
| 5 | [OpenAI Plugins for Codex](https://github.com/openai/plugins) | Codex plugins and external tool integrations |
| 6 | [NVIDIA Skills](https://github.com/NVIDIA/skills) | GPU, CUDA, robotics, Physical AI, simulation, RAG and NVIDIA ecosystem workflows |
| 7 | [Cloudflare Skills](https://github.com/cloudflare/skills) | Workers, Durable Objects, Agents SDK, edge applications and deployment |
| 8 | [Microsoft Skills](https://github.com/microsoft/skills) | Azure SDKs, Microsoft Foundry, custom agents, MCP configurations and AGENTS.md patterns |
| 9 | [AWS CLI Agent Orchestrator](https://github.com/awslabs/cli-agent-orchestrator) | Multi-agent coordination across supported coding agents, including Claude Code, Codex and Kiro |

These are discovery starting points, not endorsements, blanket approvals or an exhaustive universe of tools. Verify the upstream repository and current contents at the time of each review; do not rely on remembered names, stale copies or third-party summaries.

## 3. Required review before reuse

For every candidate, record and assess:

1. **Fit:** exact task, expected input/output, supported agent/runtime and integration boundary.
2. **Provenance:** canonical upstream owner, repository, path, release/tag or commit SHA, last review date and maintainer activity.
3. **Licence and rights:** licence for the skill/plugin source, bundled code, model weights, datasets, documentation and dependencies. Check commercial use, modification, redistribution, attribution, patents and any separate terms. "Free to download" or "open source" alone is not sufficient.
4. **Security:** permissions, shell commands, network access, credential handling, prompt-injection exposure, data exfiltration risk, install scripts, dependency/supply-chain status and update mechanism.
5. **Privacy and data:** what information is sent externally, where it is processed, retention, logging and whether PUI89 or third-party confidential data is exposed.
6. **Cost and resources:** subscription, API, token, cloud, GPU, storage, bandwidth, hosting, usage limits and maintenance costs.
7. **Compatibility and maintenance:** supported OS, language, framework, agent client, MCP protocol/version, dependencies, release health and test evidence.
8. **Operational boundary:** whether it can change files, run commands, deploy, access accounts, spend money or take consequential actions.

For PUI89, prefer transparent, open-source-first components with clear provenance and commercially compatible terms. Do not adopt models, tools or dependencies of Chinese origin, or unclear origin, under the current PUI89 sourcing constraint. If origin, licence or security cannot be verified, mark the candidate **not approved** and do not install or use it.

## 4. Reuse decision record

Every candidate considered for adoption must receive one of these outcomes:

- **Reuse:** suitable as-is, with a pinned source/version and recorded review.
- **Adapt:** suitable after a documented, limited modification that preserves licence obligations.
- **Reference only:** useful design guidance, but not approved for execution or inclusion.
- **Reject / defer:** incompatible, unmaintained, insecure, unclear provenance/licence, excessive cost or insufficient evidence.

Record at minimum: task, candidate, upstream URL, exact path, commit/tag/version, licence evidence, provenance/origin, dependencies, permissions, data flow, cost, compatibility, review date, decision, adaptations and test results. Re-check the source before upgrades or material changes.

Do not copy an entire repository or vendor code merely because it is public. Follow the original licence and attribution requirements. Keep third-party code, prompts, skills, model files and datasets distinguishable from PUI89-authored material.

## 5. When new development is allowed

Create a new PUI89 skill, agent, MCP server, plugin or orchestrator only after:

1. The relevant designated sources have been searched.
2. Existing candidates have been reviewed against Section 3.
3. The capability gap is written down, including why reuse or adaptation is unsuitable.
4. Scope, interfaces, permissions, safety boundaries, data handling, licence and maintenance owner are defined.
5. Tests and acceptance criteria are specified.

Prefer a small, single-purpose component over a broad autonomous agent. Avoid duplicate skills and unnecessary agent frameworks. Do not add a new component solely because a repository contains an install command.

## 6. PUI89-specific application

| PUI89 area | Discovery emphasis |
|---|---|
| Shared AI Core | Contracts, evidence/provenance, uncertainty, abstention, safety gates, MCP interfaces, test/evaluation and bounded orchestration |
| PUI89 Research | Literature/research workflows, model and dataset discovery, licence review, reproducibility and evaluation |
| Coconut Harvest AI | Computer vision, image/data preparation, annotation, model evaluation and edge inference |
| PUI89 Sentinel | Multimodal inspection, sensor evidence, spatial reasoning, uncertainty and human review |
| AI HOME | Indoor perception, event/change detection, privacy and supervised assistance |
| AI NOMAD | Outdoor mobility, terrain/context perception, uncertainty and safe advisory workflows |
| AI Global SUV | Road-scene understanding, driver assistance information and vehicle-health analysis; no autonomous steering, throttle or braking |
| AI Step-Through Scooter | Rider awareness, road/weather hazards and vehicle-health advisory; no autonomous steering, throttle or braking |
| Website and documentation | Frontend quality, accessibility, bilingual documents, diagrams, reports and static-site maintenance |
| Engineering operations | GitHub review, testing, documentation and carefully bounded multi-agent workflows |

Product-specific research directions and safety boundaries remain authoritative in each product repository. Reuse does not make a proposed capability implemented or validated.

## 7. Security, approval and repository workflow

- Default to read-only discovery and inspection.
- Never install, download, execute, connect, deploy, create external accounts, enable services, purchase, subscribe or incur metered usage without the user's explicit approval.
- Never expose secrets, tokens, credentials, personal data or confidential project information to an external agent or MCP server.
- Use least privilege; prefer local, auditable, bounded tools and mock/test environments.
- Do not grant agents unrestricted shell, repository, network, billing, account or deployment access.
- Human approval is required for destructive changes, external communication, spending, permission changes, deployments and consequential physical actions.
- Do not edit the default branch directly. Use a feature branch and pull request; preserve existing branch protections and required checks. Do not auto-merge or bypass review.
- Preserve existing files and workflows. No automatic deletion, overwrite, broad refactor or settings change as part of a reuse review.
- A passing software test does not prove physical-world performance, product safety or regulatory compliance.

## 8. Review cadence and policy maintenance

Re-check upstream repositories when a new task needs them, before installing/upgrading a candidate, and when a material licence, security, compatibility or release change is reported. Keep dated decision records. Update this policy through a reviewed pull request; do not silently replace the approved source list or relax PUI89 constraints.

---

**Operating rule:** Search the designated sources first. Verify rights, provenance, security, compatibility and cost. Reuse only what is suitable and approved. Build only a documented missing capability.
