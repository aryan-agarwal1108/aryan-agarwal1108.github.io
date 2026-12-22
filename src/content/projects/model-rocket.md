---
title: Model Rocket Design, Simulation & Launch
short: "Model rocket design & launch"
summary: "AE 100 team rocket designed in OpenRocket for a 2.54-caliber static stability margin and a 101 m predicted apogee on a D12-3 motor, then built and launched."
result: Launched on a D12-3 motor, 101 m predicted apogee
year: 2026
category: Rocketry
tags: [OpenRocket, Flight Simulation, Stability Analysis, Python, Data Analysis]
cover: /images/rocket-launch.jpg
coverPosition: "center 66%"
featured: false
order: 7
gallery:
  - { src: /images/rocket-horizon-design.png, alt: "OpenRocket side view of the Team Horizon rocket with center of gravity and center of pressure marked", caption: "Our final OpenRocket design: 58.8 cm long, 5 cm diameter. The CG (blue) sits at 26.3 cm and the CP (red) at 39 cm, a 2.54-caliber stability margin." }
  - { src: /images/rocket-horizon-sim.png, alt: "OpenRocket plot of altitude, vertical velocity, and vertical acceleration against time for the D12-3 flight", caption: "Simulated flight on a D12-3: burnout near 1.7 s, apogee of 101 m near 4.8 s, then parachute descent to landing at about 37 s." }
metrics:
  - { value: "101 m", label: "Predicted apogee" }
  - { value: "2.54 cal", label: "Static stability margin" }
  - { value: "38.3 m/s", label: "Predicted max velocity" }
  - { value: "~37 s", label: "Simulated flight time" }
started: '2026-08'
ended: '2026-11'
role: AE 100 @ UIUC
team: Team Horizon
timeline: Fall 2026
status: Flown
---

## The goal

For AE 100, my team, Team Horizon, designed a model rocket in **OpenRocket**, built it, and launched it on a D12-3 motor.

## The launch

<figure>
<video class="mx-auto block max-h-[34rem] w-auto rounded border border-line bg-black" controls muted playsinline preload="metadata" poster="/images/rocket-launch.jpg" width="464" height="832">
<source src="/videos/rocket-launch.mp4" type="video/mp4" />
</video>
<figcaption>Liftoff on the D12-3.</figcaption>
</figure>

## The design

- 58.8 cm long with a 5 cm maximum diameter; 269 g empty and 311 g with the motor
- Ellipsoid PLA nose cone (9 cm) with a transition into the body tube
- Four trapezoidal balsa fins: 5 cm root and tip chord, 3 cm span, 3 mm thick
- Cardboard motor tube held in place by balsa centering rings
- 76 cm polyethylene parachute (drag coefficient 1.06, six shroud lines), deployed by the motor's ejection charge

## Stability first

Before the team build, my individual OpenRocket assignment showed why stability decides everything. With the center of gravity behind the center of pressure (−0.79 calibers), the simulated rocket started to tumble under thrust 0.86 s after ignition. Moving the CG ahead of the CP (+1.03 calibers) gave a clean flight to 146 m.

On Team Horizon's rocket, the mass is arranged so the CG sits 26.3 cm from the nose, 12.7 cm ahead of the CP at 39 cm. That is a 2.54-caliber margin: enough to weathercock into the flow and fly straight.

## Simulated flight

OpenRocket predicts motor burnout near 1.7 s, a peak velocity of 38.3 m/s (Mach 0.11), a peak acceleration of 87 m/s², and apogee at 101 m near 4.8 s. The parachute opens at apogee and the rocket lands at about 37 s. I also analyzed exported OpenRocket flight data in **Python**.
