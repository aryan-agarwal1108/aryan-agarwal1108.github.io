---
title: PA-28 Blown-Wing Aerodynamic Model
short: "Blown-wing mission model"
summary: "Mission-coupled model of electric wing blowing on a Piper Archer: actuator-disk slipstreams drive a spanwise lifting line inside a time-marching mission simulation, compared against a thrust-only control."
result: Takeoff distance to 50 ft cut from 373 m to 204 m (80 kW, 50% coverage)
year: 2026
category: Aerodynamics
tags: [Python, Aerodynamic Modeling, Lifting-Line Theory, Aircraft Performance Analysis, Numerical Methods]
featured: true
order: 1
started: '2026-08'
ended: 'present'
role: Undergraduate Researcher
org: Midwest Nice Aerospace Group
timeline: Aug 2026 – Present
status: In progress
supervisor: Dr. Elle Wroblewski
cover: /images/pa28-symposium.jpg
coverPosition: "center 52%"
links:
  paper: /files/Agarwal_Wroblewski_Blown_Wing_Paper.pdf
gallery:
  - { src: /images/pa28-symposium.jpg, alt: "Aryan Agarwal standing next to his research poster, Does Wing Blowing Beat Added Thrust?", caption: "Presenting the poster at the AE 298 Research Symposium at UIUC." }
  - { src: /images/pa28-takeoff-distance.png, alt: "Takeoff distance to 50 ft against high-lift-propeller power for 20 to 80 percent blown span", caption: "Takeoff distance to clear 50 ft against high-lift-propeller power for each blown-span coverage. Most of the gain comes by about 40 kW." }
  - { src: /images/pa28-blowing-advantage.png, alt: "Distance saved by blowing the wing relative to the thrust-only control", caption: "Distance saved by blowing the wing compared with the thrust-only control, which has the same propellers, mass, drag, and thrust." }
metrics:
  - { value: "373 → 204 m", label: "Takeoff distance to 50 ft" }
  - { value: "14%", label: "Shorter than the thrust-only control" }
  - { value: "86 kg", label: "Added system mass" }
  - { value: "~40 kW", label: "Onset of diminishing returns" }
---

**[Read the paper (PDF, 8 pages)](/files/Agarwal_Wroblewski_Blown_Wing_Paper.pdf)**: *Mission-Coupled Analysis of Electrically Blown-Wing Propulsion for a Piper Archer-Class Aircraft*, my AE 298 research paper with Dr. Elle Wroblewski. I presented the work at the **AE 298 Research Symposium**, and the paper is written and being submitted to journals.

## The goal

On a blown wing, electric propellers sit ahead of the wing and push faster air over it, so the wing makes more lift at low speed. But the same propellers also add thrust, mass, drag, and energy use, so a shorter takeoff alone doesn't prove that blowing the wing is worth it. With the Midwest Nice Aerospace Group, supervised by Dr. Elle Wroblewski, I asked whether blowing the wing of an existing light aircraft, a Piper Archer III, beats simply adding the same propellers where their slipstream doesn't reach the wing.

## How the model works

- An **actuator-disk (momentum-theory) slipstream model** with a finite-jet-height correction sets the velocity behind each of eight high-lift propellers
- A **spanwise-nonuniform lifting line** (50 panels per semispan) turns those slipstreams into lift, with a critical-section stall model
- A **time-marching mission simulation** (fourth-order Runge–Kutta) flies takeoff, climb, cruise, and landing, and **resizes the propeller battery** for every design until it converges
- Every blown design is compared with a **thrust-only control** (identical propellers, mass, drag, and thrust) that isolates the value of blowing itself
- Slipstream parameters were checked against **X-57 propeller data** and a **CFD-derived surrogate**, and the unblown aircraft was calibrated against published PA-28-181 performance

## What we found

- With 80 kW over half the exposed semispan, the distance to clear a 50 ft obstacle falls from **373 m to 204 m**, for **86 kg** of added mass and **5.5%** more mission energy
- Most of that improvement comes from the propellers' thrust: blowing the wing itself is worth **14%** of the control distance, rising to **22%** at 150 kW and 80% coverage
- The takeoff benefit per kilowatt saturates near **40 kW**, while the energy cost keeps rising, so **20–40 kW blowing 35–50% of the semispan** is the preferred trade-off
- Lowering the stall speed takes **wide blown-span coverage**, not more power
