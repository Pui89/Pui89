---
name: sensor-fusion
description: Specify and evaluate multimodal sensor fusion pipelines with explicit timing, calibration, coordinate frames, uncertainty and missing-data handling.
---

# Sensor Fusion Engineering

Use for PUI89 robotics, mobility and intelligent-device work involving multiple sensor streams.

## Procedure

1. Inventory each sensor and record modality, units, sample rate, timestamp source, frame, calibration status, expected noise and failure modes.
2. Define a common time base and document clock offsets, drift, synchronization method and dropped/out-of-order sample handling.
3. Define coordinate frames and transforms explicitly. Record calibration method, calibration version and uncertainty.
4. Specify preprocessing, filtering and fusion stages; distinguish raw measurements from derived estimates.
5. Represent uncertainty and confidence. Do not convert unknown or missing measurements into confident estimates.
6. Define behavior for stale, invalid, saturated, disconnected or contradictory sensor inputs.
7. Create deterministic synthetic test cases where simulator states or geometry provide ground truth. Do not use human annotation or AI pseudo-labels.
8. Evaluate each sensor alone, fused sensors, ablations, timing perturbations, calibration errors, noise, missing data and out-of-distribution conditions.
9. Keep simulation results separate from physical sensor tests.

## Rules

- Never assume timestamps are synchronized.
- Never mix coordinate frames without a documented transform.
- Never present AI predictions as ground truth.
- Do not claim safety or field readiness from offline metrics alone.

## Output

Sensor inventory; timing model; frame graph; calibration evidence; fusion design; uncertainty model; fault handling; test matrix; results; limitations; evidence status.
