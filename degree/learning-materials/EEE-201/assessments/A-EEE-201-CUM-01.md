# EEE-201 — Cumulative assessment: Circuit theory and analysis

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** EEE-201 — Circuit Theory and Analysis  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-EEE-201-CUM-01  
**Units:** U01 DC Circuit Analysis; U02 AC Circuit Analysis and Frequency Response.

## 1. Purpose and classification
Assess integrated circuit modelling, network analysis, AC behaviour, power and transient response. Cumulative assessment; **60 marks, 40% course weighting**.

## 2. Outcome mapping
| Task | Course outcome | Unit outcome(s) | Performance |
|---|---|---|---|
| CUM-T01 | LO-01, LO-02 | U01-LO-01, U01-LO-02 | Analyse a DC network and equivalent circuit |
| CUM-T02 | LO-03 | U02-LO-01 | Analyse phasor impedance |
| CUM-T03 | LO-04 | U02-LO-02 | Interpret power and transient response |

## 3. Task brief
1. A 24 V ideal source supplies 4 Ω and 8 Ω resistors in parallel. Find branch currents, total current, equivalent resistance and total source power. Verify KCL. (14)
2. A sinusoidal source supplies a series R-L load with R=100 Ω, L=0.1 H at ω=1000 rad/s. Find impedance and current phasors for a 10 V RMS source. (14)
3. A load has RMS voltage 120 V, RMS current 2 A and power factor 0.8 lagging. Calculate apparent and real power and explain the current/voltage phase relation. (10)
4. An RC network has R=10 kΩ and C=100 μF. Calculate its time constant and describe the step-response value at one and five time constants. (10)
5. Explain why an ngspice simulation or ideal circuit calculation is not itself a physical measurement. State what evidence an experimental report would need. (12)

## 4. Required evidence
DC network calculation/KCL; AC phasor impedance/current; power-factor result; transient response; simulation-versus-measurement distinction.

## 5. Marks and evaluation
| Task | Marks |
|---|---:|
| T01 | 14 |
| T02 | 14 |
| T03 | 10 |
| T04 | 10 |
| T05 | 12 |
| **Total** | **60** |

Complete = correct calculations and physical interpretation with clear conventions; Partial = sound method with a material arithmetic or model gap; Not demonstrated = absent or invalid. No universal pass threshold is imposed.

## 6. Answer key, solution and self-check
1. Branch currents are 6 A and 3 A; total current 9 A; equivalent resistance 8/3 Ω; source power=24·9=216 W. KCL: 6+3=9 A.
2. Z=100+j100 Ω=141.4∠45° Ω; I=10/141.4∠−45°=0.0707∠−45° A RMS.
3. S=240 VA; P=192 W; current lags voltage.
4. τ=1 s. At τ, response reaches about 63.2% of total change; at 5τ it reaches about 99.3%.
5. A simulation uses a mathematical/device model and chosen parameters. A physical result requires actual equipment and setup, calibration or instrument specifications, procedure, recorded observations, repeats and uncertainty/error analysis.

Self-check DC power totals, phasor magnitudes/angles, real versus apparent power, exponential response percentages and evidence provenance.

## 7. Verification and reproducibility
All numerical results were checked using stated ideal models. The assessment distinguishes simulation and calculation from measured circuit data.

## 8. Placement
Formative A-EEE-201-F-U01/U02 during units; unit assessments A-EEE-201-U-U01/U02 after each; cumulative A-EEE-201-CUM-01 follows U02 and samples all four course outcomes.

## 9. Quality control and record
Both units and all course outcomes are sampled. Formal Academic, Curriculum, Pedagogical, Assessment and Technical audits remain outstanding. Version 0.1.0 / developing; 2026-12-05.

---

**Assessment acceptance check:** Cumulative task, 60 marks, worked numerical answers and self-check criteria are supplied. AI does not grade.
