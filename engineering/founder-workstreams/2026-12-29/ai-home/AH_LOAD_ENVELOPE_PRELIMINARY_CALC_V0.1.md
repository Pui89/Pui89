# AI HOME — Preliminary Static Wheel-Load Envelope (V0.1)

**Status:** PRELIMINARY CALCULATION / NOT A COMPONENT SPECIFICATION / NOT A DESIGN RELEASE  
**Date:** 2026-12-29  
**Configuration reference:** AI HOME Rev A / HomeBot V1 concept envelope, 270 × 320 × 304 mm  
**Mass basis:** 4–6 kg target; approximately 6 kg current concept estimate; 10 kg upper design ceiling.

## 1. Purpose and boundary

This note converts the current mass targets into a first-order vertical wheel-load envelope so wheel, axle, bearing, mount and floor-contact sizing can proceed from explicit loads rather than guessed component ratings.

It is a static load calculation only. It does **not** establish dynamic impact loads, braking loads, traction, tipping stability, suspension behaviour, fatigue life, ingress protection, floor compatibility, or a safe payload. It is not evidence that a physical robot exists or has passed testing.

## 2. Method

Use standard gravity (g = 9.80665\,m/s^2).

- Total static weight: (W = m g)
- Ideal equal four-wheel share: (F_{4} = W/4)
- Conservative simple three-point support share: (F_{3} = W/3)

The three-point case is a load-distribution screening case, not a prediction of actual wheel lift or dynamic cornering. Real reactions depend on wheel coordinates, chassis stiffness, battery and component placement, floor flatness, tolerances and centre of gravity.

## 3. Calculated vertical loads

| Total robot mass | Total weight | Equal share / 4 wheels | Equal share / 3 support points |
|---:|---:|---:|---:|
| 4.0 kg | 39.23 N | 9.81 N/wheel | 13.08 N/support |
| 6.0 kg | 58.84 N | 14.71 N/wheel | 19.61 N/support |
| 10.0 kg | 98.07 N | 24.52 N/wheel | 32.69 N/support |

The 6 kg row is the current concept-estimate reference. The 10 kg row is the upper mass-ceiling screening case, not a desired operating mass.

## 4. Engineering implications

1. Wheel, axle, bearing, fastener and mounting ratings must be checked against the final measured mass and calculated reaction loads, with separately justified allowances for starts/stops, thresholds, floor joints, obstacle contact, manufacturing tolerance and fatigue.
2. Do not select a wheel using only the ideal four-way share. Evaluate unequal reactions from the final CAD mass properties and wheel contact geometry.
3. The 10 kg ceiling substantially increases static loads relative to the 6 kg concept estimate; mass growth must be controlled by a subsystem mass budget.
4. Payload remains **TBD**. No payload may be added to the mass basis until structural, traction, braking, stability and thermal margins are demonstrated.
5. Do not assign a component part number or declare a wheel load rating acceptable until the exact manufacturer datasheet, material, manufacturing site and non-China origin evidence pass the ZCOR-6 gate.

## 5. Inputs still required

- Controlled CAD with wheel contact coordinates, wheelbase/track, chassis stiffness and mass properties.
- Verified mass breakdown for chassis, battery, motors, wheels, electronics, enclosure, wiring and serviceable covers.
- Battery location and loaded centre-of-gravity envelope.
- Wheel/tyre candidate datasheets, bearing and axle ratings, fastener/joint design.
- Operating surface definition, threshold/edge cases, maximum speed, acceleration and braking requirements.
- Design load factors and acceptance criteria approved through the product requirements and safety review.
- Supplier/manufacturing-site/ownership and sub-tier COO evidence for every selected item.

## 6. Acceptance boundary and next gate

**Current status: DOCUMENTED preliminary calculation only.**

This note may support initial component screening and requirements closure. It must not be used as a purchase specification, manufacturing drawing, safety claim or product performance statement.

Next gate: populate the AI HOME mass budget from controlled CAD and actual datasheets; calculate wheel reactions using actual geometry and CG; complete traction, braking and tipping analyses; then define and execute verification tests on a controlled prototype.
