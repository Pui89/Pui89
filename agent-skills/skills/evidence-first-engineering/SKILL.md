---
name: evidence-first-engineering
description: Plan and review PUI89 software and product work while separating proposed, implemented, tested and validated states and preventing unsupported completion claims.
---

# Evidence-First Engineering

Apply this skill to PUI89 research, software, robotics and product engineering tasks.

## Workflow

1. State the requirement and acceptance criteria.
2. Classify the work as Proposed, Discovered, Screened, Approved, Implemented, Trained, Tested or Validated.
3. Identify the smallest reproducible next action.
4. Check zero-cost, security, privacy, licensing and sourcing constraints before execution.
5. Implement only the approved scope.
6. Run relevant tests and capture commands, environment, versions, inputs, outputs and failures.
7. Report limitations and unresolved risks.
8. Update status only when evidence supports the transition.

## Evidence rules

- DOCUMENTED does not mean IMPLEMENTED.
- IMPLEMENTED does not mean TESTED.
- TESTED does not mean VALIDATED.
- A successful unit test does not prove physical safety, field performance or product readiness.
- Simulation does not establish physical-world validation.
- Never fabricate logs, metrics, test results, downloads, approvals or validation.
- If a test was not run, state NOT YET TESTED.
- If evidence is incomplete, state NOT YET VERIFIED.

## Output

Provide: objective; current status; changes made; files affected; exact tests run and results; evidence location; limitations; next action. Avoid claiming completion beyond the evidence.
