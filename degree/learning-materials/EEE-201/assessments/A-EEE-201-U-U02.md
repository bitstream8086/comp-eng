# EEE-201 — Unit assessment U02: AC circuit analysis and frequency response

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** EEE-201 — Circuit Theory and Analysis  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-EEE-201-U-U02  
**Unit/session:** U02; all recorded U02 sessions.

## 1. Purpose and classification
Assess sinusoidal steady-state analysis, phasors/impedance, power and first-order circuit response using explicit conventions. Scored unit assessment; **40 marks, 30% course weighting**.

## 2. Outcome mapping
| Task | Course outcome | Unit outcome | Performance |
|---|---|---|---|
| U02-T01 | LO-03 | U02-LO-01 | Convert sinusoidal signals and calculate impedance |
| U02-T02 | LO-03, LO-04 | U02-LO-01, U02-LO-02 | Analyse AC series circuit |
| U02-T03 | LO-04 | U02-LO-02 | Interpret power and transient response |

## 3. Task brief
1. Convert \(v(t)=10\cos(1000t+30^\circ)\) into an RMS phasor and state the corresponding frequency in hertz. (6)
2. A series circuit contains R=100 Ω and L=0.1 H at ω=1000 rad/s. Find impedance, magnitude and current phasor when the source is 10∠0° V RMS. (10)
3. Explain the phase relation of voltage/current for R, L and C elements, using the passive sign convention. (8)
4. A sinusoidal load has RMS voltage 120 V and RMS current 2 A with power factor 0.8 lagging. Find apparent power and real power; explain what the lagging label means. (8)
5. A series RC circuit has R=10 kΩ and C=100 μF. Find its time constant and state the approximate fraction of the total step change completed after one time constant. (8)

## 4. Required evidence
Phasor conversion; impedance/current calculation; phase table; power calculations; RC transient interpretation.

## 5. Marks and evaluation
| Task | Marks |
|---|---:|
| T01 | 6 |
| T02 | 10 |
| T03 | 8 |
| T04 | 8 |
| T05 | 8 |
| **Total** | **40** |

Complete = correct phasor convention, equations and interpretation; Partial = valid method with material unit/sign error; Not demonstrated = absent or inconsistent. No universal pass threshold is imposed.

## 6. Answer key, solution and self-check
1. RMS phasor is 7.07∠30° V. Frequency is \(f=ω/(2π)=1000/(2π)≈159.15\) Hz.
2. Z=100+j100 Ω =141.4∠45° Ω. I=V/Z=0.0707∠−45° A RMS.
3. R: V and I in phase. L: voltage leads current by 90°. C: current leads voltage by 90°.
4. Apparent power S=VI=240 VA; real power P=VI·pf=192 W. Lagging current means current lags voltage, conventionally associated with inductive behaviour.
5. τ=RC=10,000·100×10⁻⁶=1 s. After one time constant, the response has completed approximately 63.2% of its total change.

Self-check RMS versus peak, radians/second versus hertz, complex impedance angle, power factor sign/description and first-order response convention.

## 7. Verification and reproducibility
Numerical results were recalculated. The phasor current uses the stated RMS source magnitude. No physical waveform or power measurement is claimed.

## 8. Placement
Formative A-EEE-201-F-U02 during U02; unit A-EEE-201-U-U02 after U02; cumulative A-EEE-201-CUM-01 after U02 and samples all course outcomes.

## 9. Quality control and record
All U02 outcomes map to tasks. The 40-mark total and numerical answers were checked. Independent Academic, Pedagogical and Assessment review remains outstanding. Version 0.1.0 / developing; 2026-12-05.

---

**Assessment acceptance check:** 40 marks, answers, phasor conventions and self-check criteria are supplied. AI does not grade.
