# PHY-202 — LAB-01: Photon effects and atomic spectra (virtual/model-based)

**Template:** Approved Laboratory and Experimental-Work Template v1.0.0  
**Course:** PHY-202 — Modern Physics and Quantum Foundations  
**Version and status:** 0.1.0 / planned  
**Unit:** U01; **Sessions:** U01-S02–S04  
**Laboratory ID:** LAB-01  
**Assessment:** Ungraded Stage 6 practice; no Assessment ID or marks

## 1. Purpose and activity identity

### 1.1 Purpose

Investigate how photon energy, threshold behaviour and discrete atomic energy differences produce predictions about electron emission and spectral lines. The activity connects PHY-05.1 and PHY-05.2 to evidence-based model interpretation.

### 1.2 Activity type

Optional browser simulations plus a required analytical model investigation. PhET Photoelectric Effect and Models of the Hydrogen Atom are virtual models only. If either optional simulator is unavailable, complete the supplied parameter-based calculations and diagrams. No physical light source, laser, metal target, radioactive source, electrical apparatus or optical measurement is used.

### 1.3 Parent references

Course outcomes LO-01/LO-02; unit outcomes U01-LO-01/U01-LO-02; sessions U01-S02, U01-S03 and U01-S04. This is ungraded Stage 6 practice. It does not create a scored Assessment ID.

## 2. Objectives and outcome mapping

| Laboratory objective ID | Measurable objective | Course/unit outcome ID(s) | Evidence expected |
|---|---|---|---|
| LAB-01-OBJ-01 | Predict whether photons of stated energy can exceed a model work function and calculate the maximum excess energy. | LO-01; U01-LO-01; LO-02; U01-LO-02 | Parameter table, energy calculations and explanation |
| LAB-01-OBJ-02 | Relate discrete atomic energy-level differences to photon energy and wavelength. | LO-01; U01-LO-01; LO-02; U01-LO-02 | Energy-level diagram, transition table and spectrum sketch |
| LAB-01-OBJ-03 | Compare model output with a stated prediction and describe the model's limits. | LO-02; U01-LO-02 | Prediction/observation comparison and limitations statement |

**Coverage check:** The activity uses the photon energy balance and discrete-level transition model taught in S02–S04. Its evidence supports explanation and calculation outcomes; it does not establish the behaviour of a physical material or atom.

## 3. Preparation and entry requirements

### 3.1 Required prior knowledge

Photon energy E = hf; energy conservation; electronvolt and joule units; atomic energy levels; emission versus absorption. Revisit U01-S01–S04 as necessary.

### 3.2 Pre-laboratory preparation

Read the linked lesson material and prepare a table with columns for input values, model prediction, calculated result and interpretation. Optional simulations:

- PhET Photoelectric Effect: https://phet.colorado.edu/en/simulations/photoelectric
- PhET Models of the Hydrogen Atom: https://phet.colorado.edu/en/simulations/models-of-the-hydrogen-atom

Record the displayed simulation version if used. A compatible browser and network connection may be needed. The simulations are optional and must not be treated as required Linux dependencies.

### 3.3 Entry check

No separate scored entry assessment. Before proceeding, the learner should be able to convert eV to joules, rearrange E = hf and identify whether a transition is upward or downward. Revisit S01 or S03 if not.

## 4. Equipment, software and materials

| Item ID | Equipment/component/material/software | Purpose | Version/specification/range | Required or alternative | Availability/acquisition route |
|---|---|---|---|---|---|
| EQ-01 | Learner calculation record | Preserve inputs, calculations and conclusions | Plain text or notebook | Required | Learner-created |
| EQ-02 | PhET Photoelectric Effect | Optional visual model | current published web version; record the displayed version | Optional | Official simulation page |
| EQ-03 | PhET Models of the Hydrogen Atom | Optional atomic-model/spectrum visualisation | HTML5 v1.0.11 | Optional | Official simulation page |
| EQ-04 | Calculator or Python standard library | Check arithmetic | No third-party package required | Required; either method | Existing computer or hand calculation |

No physical component or material is required. PhET content is not redistributed with this record. Check the provider's current attribution and licensing terms before any reuse of assets.

## 5. Safety requirements and operating limits

### 5.1 Hazard and control record

| Hazard/source | Applicable operating limit | Control or prohibition | Stop condition | Supervision or location requirement |
|---|---|---|---|---|
| No physical apparatus, source or target is used | Not applicable — virtual/analytical activity only | Do not substitute a real light source, laser, electrical supply or material sample | Stop if any instruction appears to require a physical setup | Ordinary self-study; no laboratory access |

### 5.2 Programme safety constraints

- Simulation and calculations only. No physical experiment or measurement is part of LAB-01.
- Do not construct or improvise an apparatus based on simulator diagrams.
- Do not use a physical laser, intense light source, electrical supply or unknown material sample.
- Simulator values and calculated examples are not physical readings.

### 5.3 Emergency and stop procedure

No physical experiment occurs. Close the simulation if it behaves unexpectedly or shifts toward a physical setup. Do not improvise a substitute experiment.

## 6. Setup and reproducible procedure

### 6.1 Setup and configuration

Create a fresh record with the date, session references, calculation method and evidence classification. If using a simulator, open it from the official page, record its displayed version and initial settings, and reset between separate comparisons. If a simulator cannot be used, continue with the parameter values in §6.2; the analytical pathway is sufficient to complete this learning activity.

### 6.2 Procedure

| Step | Action and conditions | Expected observation/check | Record produced |
|---:|---|---|---|
| 1 | Write Eγ = hf and the photoelectric energy balance Kmax = hf − Φ for hf ≥ Φ. | The threshold condition is explicit; negative kinetic energy is not assigned below threshold. | Equations and assumptions |
| 2 | Use the instructional model work functions Φ = 2.0 eV, 2.5 eV and 3.0 eV. These are hypothetical teaching inputs, not measured material properties. | The three threshold cases can be compared without claiming actual sample data. | Input table |
| 3 | For each work function, test photon energies 1.5 eV, 2.5 eV and 3.5 eV. Record emission/no-emission and Kmax where emission is allowed. | Only inputs at or above the threshold produce a non-negative excess energy in this simplified model. | Prediction matrix |
| 4 | If available, open Photoelectric Effect. Select a material/control setting and vary frequency while holding intensity fixed. | Crossing a threshold changes whether emission is predicted; above threshold, maximum electron energy responds to frequency. | Simulator setting and simulated display |
| 5 | Restore the baseline and vary intensity only, keeping frequency above threshold. | The model distinguishes the number/rate of emitted electrons from the maximum energy per electron. | Second setting and comparison |
| 6 | Build a three-level energy diagram using E₁ = −13.6 eV, E₂ = −3.4 eV and E₃ = −1.51 eV as a simplified hydrogen illustration. | The energy gaps are discrete and positive for downward emission. | Labelled energy diagram |
| 7 | Calculate transition energies and wavelengths for the downward transitions E₃→E₂, E₂→E₁ and E₃→E₁ using hc ≈ 1240 eV·nm. | Each transition gives a distinct photon energy/wavelength. | Transition table |
| 8 | If available, use Models of the Hydrogen Atom to compare model representations and inspect the relationship between transitions and spectral output. | Different atomic models have different assumptions; the display remains a simulation. | Model name, version and notes |
| 9 | Compare the calculations with the optional simulations or the expected analytical trend. | Any discrepancy is explained through input choice, model representation or reading precision, not silently discarded. | Comparison and explanation |
| 10 | Write a conclusion identifying what the models support and what would require physical measurement or more advanced theory. | Evidence classifications and limitations are explicit. | Conclusion |

### 6.3 Reproducibility limits

The hypothetical work-function values are instructional inputs, not sourced measurements. The hydrogen energies are simplified reference values for a teaching calculation. PhET controls, versions and displays may change. A visual display is not a precision instrument; do not infer additional digits or real-material properties from it.

## 7. Data collection and records

### 7.1 Data to collect

| Data ID | Quantity/output | Source (instrument/software/model) | Unit or format | Collection method/conditions | Precision or sampling requirement |
|---|---|---|---|---|---|
| DATA-01 | Work function and photon energy | Supplied instructional inputs | eV | Record each pair explicitly | Use the supplied values; no invented precision |
| DATA-02 | Threshold decision and Kmax | Calculated model result; optional PhET display | Yes/no and eV | Apply the stated energy-balance condition | Preserve input values and units |
| DATA-03 | Atomic energy levels and transition energies | Supplied instructional model | eV | Subtract final and initial level energies | State rounding |
| DATA-04 | Transition wavelength | Calculated from hc/ΔE | nm | Use hc ≈ 1240 eV·nm | Round suitably and state approximation |
| DATA-05 | Displayed simulation settings/output | Optional PhET models | Displayed values/qualitative record | Record only what the simulation actually displays | Label simulated; no fabricated digits |

### 7.2 Raw record

Retain the supplied input table, each calculation before rounding, simulator/version/settings if used, any screenshots or written descriptions, and the final interpretation. Keep raw displayed output separate from calculations and derived values.

### 7.3 Measurement/evidence classification

- DATA-01: externally supplied instructional inputs.
- DATA-02–04: calculated from the simplified model.
- DATA-05: simulator-produced if the optional simulation is used.
- Explanations and conclusions: inferred from the model and calculations.
- No item is physically measured.

## 8. Calculations, analysis and uncertainty

### 8.1 Required calculations

For photoelectric emission, use Kmax = hf − Φ when hf ≥ Φ and otherwise record no emission in the one-photon model. With photon energy already expressed in eV, Kmax is also in eV. For transition energy, use ΔEγ = |Eupper − Elower|. Use λ = hc/ΔEγ and hc ≈ 1240 eV·nm for wavelength in nanometres.

### 8.2 Analysis procedure

Compare frequency changes with the threshold and maximum-energy prediction. Compare intensity changes with the expected rate/current interpretation. From the atomic-level diagram, calculate each transition energy and wavelength, rank the transitions by energy and wavelength, and compare them with any optional spectrum display. Explain why discrete levels yield discrete transition energies in the model.

### 8.3 Uncertainty and error

No physical measurement uncertainty is estimated because no physical quantity is measured. State rounding and reading limitations for any simulator display. The hypothetical inputs should not be assigned experimental uncertainty.

### 8.4 Simulation and numerical limitations

The simulations visualise selected idealised models. They do not reproduce every material, multi-electron effect, fine structure, line broadening, detector response or environmental interaction. The supplied energy levels are a deliberately bounded teaching example; no precision spectroscopy claim is made.

## 9. Results, interpretation and limitations

### 9.1 Required interpretation

Explain the threshold condition; distinguish photon energy from intensity; calculate and rank the atomic transition energies/wavelengths; and state how the optional simulation supports or illustrates the model. Distinguish observations within a simulator from physical evidence.

### 9.2 Conclusion limits

The activity supports understanding of the simplified photoelectric and atomic-transition models. It does not establish a real material's work function, measure a physical spectrum, determine atomic structure experimentally or validate an actual device.

### 9.3 Physical versus simulated evidence

No physical measurement or experiment was performed. Calculations are model-derived; optional PhET outputs are simulated; the final account is an inference. Use these labels in every report table.

### 9.4 Failure and anomaly handling

If a simulator fails to load, use the supplied analytical route and note that the optional simulation was unavailable. If a displayed result seems inconsistent, reset the model, check material/mode/units and record unresolved differences. Do not invent or silently replace a result.

## 10. Report, assessment and self-check

### 10.1 Required report or equivalent record

Retain the purpose, input assumptions, equations, threshold matrix, energy-level diagram, transition table, optional simulation details, evidence classifications, interpretation and limitations.

### 10.2 Assessment mapping

Ungraded Stage 6 practice only. Supports LO-01/LO-02 and U01-LO-01/U01-LO-02. No formal Assessment ID, marks or grading rubric is created here; scored assessment belongs to Stage 7.

### 10.3 Self-check material

Check that no-emission cases are not assigned negative kinetic energy; photon energy depends on frequency; intensity is not substituted for energy per photon; emission transitions have positive released energy; wavelength is inversely related to transition energy; and every optional simulator output is labelled simulated. Recompute one transition independently. The learner self-checks; AI does not grade.

### 10.4 Completion evidence

Retain the completed parameter table, calculations, energy-level diagram, transition/spectrum record, optional simulation settings and the limitations statement.

---

**Laboratory acceptance check:** Another learner can complete this virtual/analytical activity without physical apparatus, reproduce its calculations from the stated inputs and distinguish calculated, simulator-produced and inferred evidence.
