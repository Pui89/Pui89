---
name: synthetic-ground-truth
description: Design synthetic datasets and deterministic automatic ground truth for PUI89 research without human annotation, manual label correction or AI-generated pseudo-labels.
---

# Synthetic Data and Automatic Ground Truth

Use for PUI89 research topics that can be represented by simulation, geometry, physics, sensor measurements or deterministic metadata.

## Permitted ground-truth sources

- Simulator state and known scene configuration.
- Object geometry, pose, dimensions and spatial relationships.
- Physics-based quantities and deterministic simulation outputs.
- Sensor measurements with known calibration and coordinate transforms.
- Joint states, force, IMU, depth and LiDAR measurements where available.
- Deterministic rules and generated metadata.

## Prohibited as ground truth

- Human annotation or manual label correction.
- AI predictions, model-generated labels or pseudo-labels.
- Unsupported assumptions presented as measured truth.

If the ground truth cannot be established deterministically, label it UNKNOWN or exclude it from the relevant metric.

## Required design

1. Define the task, label schema, units, coordinate frames and valid/unknown states.
2. Define the simulator or deterministic generation process.
3. Record generator version, parameters, random seeds and source configuration.
4. Keep synthetic ground truth separate from physical sensor observations and any physical ground truth.
5. Check physical plausibility, label consistency, class balance, distribution coverage and train/test leakage.
6. Design controlled baselines, ablations, robustness tests and counterfactual scenarios where relevant.
7. Save manifests and SHA-256 hashes for generated files.
8. Report limitations: synthetic-to-real gap, simulator assumptions and untested physical conditions.

## Output

Provide: generation specification; deterministic label derivation; schema; reproducibility metadata; quality checks; leakage controls; evaluation plan; known limitations; evidence status.

Do not claim that a dataset was generated, a model was trained or an evaluation passed unless the corresponding work was executed and recorded.
