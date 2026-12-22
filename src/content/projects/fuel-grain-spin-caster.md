---
title: Hybrid Rocket Fuel-Grain Spin-Caster
short: "Fuel-grain spin-caster"
summary: "Siemens NX design, 3D-printed fabrication, and thermal FEA for the spin-casting rig that produces solid fuel grains for the Illinois Space Society's hybrid rocket engine."
result: Parts designed in Siemens NX, made with 3D printing
year: 2026
category: Propulsion
tags: [Siemens NX, FEA, Heat Transfer Analysis, 3D Printing, Mechanical Design]
cover: /images/spin-caster-rig.jpg
coverPosition: "center 55%"
gallery:
  - { src: /images/spin-caster-rig.jpg, alt: "Aluminum-extrusion spin-casting rig on a workshop floor, holding a clear mold tube on red caster wheels, weighted with sandbags", caption: "Setting up the spin-caster: an aluminum-extrusion frame cradles the clear mold tube on caster wheels, with sandbags and blocks holding the frame down." }
featured: true
order: 2
started: '2026-08'
ended: 'present'
role: Manufacturing Engineer, Hybrid Team
org: Illinois Space Society
timeline: Aug 2026 – Present
status: In progress
---

## The goal

A hybrid rocket burns a solid fuel with a liquid or gas oxidizer. The fuel is cast as a hollow cylinder called a grain, and the oxidizer flows down the hole through the middle. Spin-casting rotates the mold while the fuel cures, so it sets with an even wall and a smooth bore. On the ISS Hybrid team, I'm working on the rig that does the spinning.

## My part

- Designed mechanical parts for the spin-caster in **Siemens NX**
- Made them with **3D printing**
- Ran **FEA** on heat distribution, thermal gradients, and heat transfer during a cast

## The rig in action

<div class="not-prose my-6 grid grid-cols-2 gap-3 sm:gap-4">
<figure class="m-0">
<video class="block w-full rounded border border-line bg-black" controls muted playsinline preload="metadata" poster="/images/spin-caster-a.jpg" width="464" height="832">
<source src="/videos/spin-caster-a.mp4" type="video/mp4" />
</video>
</figure>
<figure class="m-0">
<video class="block w-full rounded border border-line bg-black" controls muted playsinline preload="metadata" poster="/images/spin-caster-b.jpg" width="464" height="832">
<source src="/videos/spin-caster-b.mp4" type="video/mp4" />
</video>
</figure>
</div>

Spin tests from above: the mold tube turns on the caster wheels inside the frame.

## Why the thermal side matters

Curing fuel gives off heat, and the rig is spinning the whole time. If the temperature isn't even, the grain can end up with internal stresses or voids, and parts close to the heat have to hold their shape. The FEA shows where heat builds up so the design can account for it.
