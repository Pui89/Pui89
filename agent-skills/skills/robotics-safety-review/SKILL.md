---
name: robotics-safety-review
description: Review PUI89 robotics concepts and software changes for hazards, safe states, uncertainty, human oversight and evidence gaps.
---

# Robotics Safety Review

Use before implementing or changing robot behaviors, autonomy, actuation, navigation or safety-related perception.

## Procedure

1. Define operating context, intended users, environment, operating limits and foreseeable misuse.
2. Identify hazards across motion, collision, entrapment, falls, power, heat, water, communications, sensing and software faults as relevant.
3. For each hazard, record cause, consequence, severity, likelihood assumptions, detection method and mitigation.
4. Define safe states and stop behavior for lost communication, low power, sensor disagreement, localization failure, obstacle uncertainty and actuator faults.
5. Keep safety-critical controls deterministic and independently reviewable where feasible; do not rely solely on a generative model.
6. Define human oversight, emergency stop, maintenance and recovery requirements.
7. Test with simulation and controlled bench tests before any field exposure. Obtain appropriate expert review for physical testing.
8. Record residual risks and explicitly state what has not been tested.

## Rules

- A design review is not a certification.
- Simulation is not physical validation.
- Do not recommend unsupervised field operation without sufficient evidence and safeguards.
- Unknown hazard severity or missing safe-state behavior = HOLD.

## Output

Operating context; hazard register; mitigations; safe-state specification; verification plan; residual risks; evidence and approval status.
