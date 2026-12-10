---
title: SNSPD Receiver Optics & Atmospheric Depolarization
short: "SNSPD receiver optics"
summary: "Optical work on superconducting nanowire single-photon detector (SNSPD) receivers, focused on how polarized light depolarizes as it propagates through the atmosphere."
year: 2024
category: Quantum
art: Detector
tags: [Quantum Optics, Polarization Optics, Optical Alignment, Python, SolidWorks]
featured: false
order: 5
started: '2024-07'
ended: '2024-08'
role: Junior Research Intern
org: Technology Innovation Institute
timeline: Jul 2024 – Aug 2024
metrics:
  - { value: "Youngest", label: "Quantum researcher at TII" }
---

<!--
  TODO (Aryan): add a CAD render of the opto-mechanical mounts under `gallery:`,
  and any detail you're allowed to share about the photon-absorption mechanism.
-->

## The goal

Single-photon receivers built around superconducting nanowire single-photon detectors (SNSPDs) are used in free-space quantum optics, where information is often carried in the polarization of individual photons. As light propagates through the atmosphere, scattering partly depolarizes it, and those depolarized photons show up as errors at the receiver.

At TII's Quantum Research Center, as its youngest quantum researcher, I did optical work on SNSPD receivers, mainly on this depolarization.

## My part

- Did optical work on **SNSPD receiver** setups, focused on the **depolarization of light during atmospheric propagation**
- Investigated how **beam coherence** affects depolarization, and derived **theoretical equations for the intensity efficiency of Gaussian beams**
- **Aligned the receiver optics with nanopositioners** to couple light onto the detector
- Automated measurements in **Python on a Raspberry Pi**
- Designed and fabricated **custom opto-mechanical mounts in SolidWorks**
- Investigated a **novel photon-absorption mechanism** for the detector
- Worked alongside **PhD researchers** from institutions around the world

## The physics behind it

An SNSPD is a thin superconducting nanowire, cooled in a cryostat and biased just below its critical current. When a single photon is absorbed, it breaks superconductivity in a small hotspot, the wire briefly turns resistive, and that produces a voltage pulse: a detection event. How well the optics couple light onto the nanowire, and how efficiently the wire absorbs it, set the detector's **system detection efficiency**. That is why sub-micron alignment with nanopositioners and rigid opto-mechanical mounts matter so much.

When polarized light crosses the atmosphere, scattering from aerosols and water droplets rotates the polarization of part of the beam and lowers its **degree of polarization**. In a polarization-encoded measurement, a depolarized photon can land in the wrong detector channel, which raises the error rate no matter how good the detector is. My [research paper on atmospheric depolarization](/projects/atmospheric-depolarization) measures the same effect in the lab, as a function of temperature.
