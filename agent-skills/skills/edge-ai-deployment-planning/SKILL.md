---
name: edge-ai-deployment-planning
description: Plan resource-aware, offline-capable Edge AI deployment for PUI89 without assuming target hardware, performance or compatibility.
---

# Edge AI Deployment Planning

Use when assessing whether an AI workload can run locally on an embedded, mobile or edge device.

## Procedure

1. Define the task and measurable latency, throughput, memory, power, thermal and reliability requirements. If values are unknown, mark them TBD.
2. Identify the exact target device, operating system, accelerator, runtime and supported operators. Do not assume hardware availability or compatibility.
3. Screen candidate runtimes and model formats for license, commercial-use rights, supported hardware, offline operation and total cost.
4. Prefer local inference and portable model formats where practical. Treat hosted inference and cloud conversion as out of scope unless separately approved.
5. Establish a reproducible baseline before optimization.
6. Evaluate quantization, pruning or distillation only when technically justified; compare accuracy and resource use against the baseline.
7. Test cold start, steady-state latency, peak memory, thermal behavior, power if measurable, offline behavior and failure recovery on the actual target.
8. Record model version/hash, runtime version, device details, settings, test inputs and results.

## Rules

- No paid API, cloud GPU, subscription or hardware purchase without explicit approval.
- Do not claim edge compatibility based only on a model card or desktop test.
- Simulation and emulator results are not physical-device validation.
- Unknown hardware specifications or runtime support = HOLD.

## Output

Requirements; target platform; candidate runtime/model; license and cost gate; compatibility evidence; benchmark protocol; actual measurements; limitations; status.
