# TBR-HS — Product Brief (Designed, beyond concept)

Source: [tbr-hs](https://github.com/garba-the-analyst/tbr-hs) repo (planning pack: `ARCHITECTURE` + `DATABASE` + `API` + `ROADMAP` + `RISKS`). Design complete (architecture, signal chain, data model, interfaces); no code yet.

## What it is
A people-sensing system. Microwave signals and supporting sensors find nearby people, including through barriers, and tell them apart from water-filled objects. Each person appears as a single point on a minimap, worn on the arm or mounted on a weapon. Friendlies carry signed tags; everyone else is shown as unidentified, never as hostile. Uses: situational awareness at the frontline, and locating people in search-and-rescue missions. Health tracking with wearable vitals is an optional added feature. Cellular-network sensing is a study track, and the sensing core is studied in parallel with the silent recon and mapping drone.

## Problem
At the frontline a squad cannot see who is moving behind a wall or around a corner, and friend and foe are hard to tell apart. In search and rescue, finding people trapped behind obstacles costs critical time.

## Solution
Micro-Doppler radar signal chain (C++/Rust FFT + Butterworth bandpass) detects movement and presence, plotted on a 60–180° radar HUD arc (the minimap), with Ed25519 signed IFF tokens to separate friendly from unknown. Optional wearable vitals (BLE/UWB) add advisory HR/HRV/trauma-shock scores for friendlies.

## Status / Evidence
Designed, beyond concept: architecture, DSP chain, data model and API are written. Next: bench simulation (no people involved). Safety + ethics review mandatory before any human testing.

## Standards & compliance
Safety/testing discipline before deployment, lawful users only, human decision-maker in the loop.

## Cost & impact
Early trauma flagging + IFF-disambiguated sensing on commodity sensors.

## Next 90 days
Bench simulation of the signal chain through to the minimap display (gated: no build beyond simulation until AeroPulse-NG trial report + treasury review).
