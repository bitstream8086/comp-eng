# EEE-201 — LAB-02: First-Order Transients and AC Response (Simulation Only)

**Template:** Approved Laboratory and Experimental-Work Template v1.0.0  
**Course:** EEE-201 — Circuit Theory and Analysis  
**Version and status:** 0.1.0 / planned  
**Unit:** U02; **Sessions:** U02-S08–S16  
**Laboratory ID:** LAB-02  
**Assessment:** Ungraded Stage 6 computational practice; no Assessment ID or marks

## 1. Purpose and activity identity

### 1.1 Purpose

Use ngspice transient and AC analyses to inspect ideal RC/RL first-order responses, qualitative RLC damping and the frequency response of a first-order RC network. Compare the simulated traces with analytical time-constant and phasor predictions taught in EEE-201.

### 1.2 Activity type

Software-only computational experiment using ngspice netlists. All results are simulated outputs from ideal circuit models. No physical circuit is assembled, wired, connected, powered or measured. The RLC case is qualitative only; no second-order differential-equation solution is taught or assessed.

### 1.3 Parent references

Course outcomes LO-01/LO-02; unit outcomes U02-LO-01/U02-LO-02; sessions U02-S08–S16. Ungraded Stage 6 practice only; no scored Assessment ID exists.

## 2. Objectives and outcome mapping

| Laboratory objective ID | Measurable objective | Course/unit outcome ID(s) | Evidence expected |
|---|---|---|---|
| LAB-02-OBJ-01 | Predict and interpret first-order RC/RL responses using initial/final values and time constants. | LO-01; U02-LO-01; LO-02; U02-LO-02 | Calculations, netlists and transient data |
| LAB-02-OBJ-02 | Compare qualitative RLC transient patterns across a stated model parameter set. | LO-01; U02-LO-01 | Parameter record and qualitative comparison |
| LAB-02-OBJ-03 | Interpret AC magnitude/phase output for a simple RC network and compare with phasor predictions. | LO-01/LO-02; U02-LO-01/U02-LO-02 | Frequency table, gain/phase and analytical prediction |
| LAB-02-OBJ-04 | State solver/model limits and distinguish calculated, simulated and inferred evidence. | LO-02; U02-LO-02 | Evidence classification and limitations |

**Coverage check:** The netlists support ideal-model interpretation of EEE-01.4 and EEE-01.5. The activity does not validate physical components, instrument readings or hardware safety.

## 3. Preparation and entry requirements

### 3.1 Required prior knowledge

Capacitor voltage and inductor current continuity; first-order time constants; exponential response form; complex impedance; sinusoidal phasors; frequency-response magnitude and phase; U02-S08–S16.

### 3.2 Pre-laboratory preparation

Use the supplied netlists:

- `degree/learning-materials/EEE-201/code/rc_step.cir`
- `degree/learning-materials/EEE-201/code/rl_step.cir`
- `degree/learning-materials/EEE-201/code/rlc_damped.cir`
- `degree/learning-materials/EEE-201/code/rc_ac_sweep.cir`

Use ngspice 47 or a compatible ngspice release. GNU Octave 11.3.0 is optional for independent calculations and plotting. Record the installed versions and execution environment.

### 3.3 Entry check

No separate scored entry assessment. Before simulation, calculate τRC = RC, τRL = L/R and the ideal RC characteristic frequency fc = 1/(2πRC) for the supplied parameters.

## 4. Equipment, software and materials

| Item ID | Equipment/component/material/software | Purpose | Version/specification/range | Required or alternative | Availability/acquisition route |
|---|---|---|---|---|---|
| EQ-01 | Linux-compatible computer and terminal | Run local simulations | Existing system | Required | Existing computer |
| EQ-02 | ngspice | Transient and AC analyses | Reference ngspice 47; compatible release acceptable | Required | Official ngspice source/download page or Linux distribution package |
| EQ-03 | Four course netlists | Define ideal RC/RL/RLC/AC models | Supplied course files | Required | Repository paths above |
| EQ-04 | GNU Octave | Independent calculations and plots | Reference 11.3.0 | Optional | Official GNU Octave download or Linux distribution package |

No physical capacitor, inductor, resistor, power supply, oscilloscope or measurement instrument is required or used.

## 5. Safety requirements and operating limits

### 5.1 Hazard and control record

| Hazard/source | Applicable operating limit | Control or prohibition | Stop condition | Supervision or location requirement |
|---|---|---|---|---|
| No physical apparatus is used | Software simulation only | Run supplied netlists locally; do not assemble, wire, power or measure real circuits | Stop if an instruction is interpreted as requiring physical electrical activity | Ordinary self-study on a computer |

### 5.2 Programme safety constraints

- This is a software-only activity. No physical experiment, circuit construction, electrical wiring or live measurement takes place.
- Do not convert the netlists into a real hardware build or connect any external electrical source.
- Do not treat a simulator waveform as a measured voltage/current.
- Keep all values as ideal model parameters and preserve the simulator/version context.

### 5.3 Emergency and stop procedure

No physical experiment occurs. If a simulator run fails or gives unexpected output, stop the run, preserve the error message and inspect netlist syntax, units, analysis type and initial conditions. Do not attempt physical testing as a workaround.

## 6. Setup and reproducible procedure

### 6.1 Setup and configuration

Copy the four netlists to a working directory. Record operating system, ngspice version, source revision and exact commands. Run one deck at a time. The transient and AC decks write generated data files into the current directory; keep these outputs separate from the source netlists.

### 6.2 Procedure

| Step | Action and conditions | Expected observation/check | Record produced |
|---:|---|---|---|
| 1 | Calculate the RC time constant for R = 1 kΩ and C = 10 μF. | τRC = 10 ms. | Analytical prediction |
| 2 | Run `ngspice -b rc_step.cir` and inspect the output file. | The capacitor voltage approaches the 5 V final value exponentially in the ideal first-order model. | Actual console/output data |
| 3 | Calculate the RL time constant for L = 10 mH and R = 100 Ω. | τRL = 0.1 ms; final current for a 5 V step is 50 mA. | Analytical prediction |
| 4 | Run `ngspice -b rl_step.cir` and inspect the output data. | Inductor current approaches its final value continuously. | Actual console/output data |
| 5 | Calculate the characteristic frequency for R = 1 kΩ and C = 100 nF. | fc ≈ 1.59 kHz. | Analytical prediction |
| 6 | Run `ngspice -b rc_ac_sweep.cir` and inspect the output data. | Magnitude ratio and phase vary with frequency; near fc the ideal low-pass magnitude is 1/√2 and phase −45°. | AC output data and frequency table |
| 7 | Run `ngspice -b rlc_damped.cir` and inspect the transient output. | The stated parameter set produces a qualitatively underdamped series-RLC model response. | Parameter/qualitative output record |
| 8 | Compare the simulated RC/RL points with the analytical first-order response, and compare AC output with ideal phasor predictions. | Differences are considered in relation to step resolution, solver settings, rounding and assumptions. | Analytical/simulated comparison |
| 9 | Explain why the RLC case is interpreted qualitatively only. | No general second-order differential-equation solution is introduced. | Scope/limitation note |
| 10 | Classify each record as calculated, simulated or inferred and write a qualified conclusion. | No simulated output is represented as physically measured. | Evidence classification |

### 6.3 Reproducibility limits

The netlists use ideal components and ideal sources. Solver step size, numerical tolerances and simulator version can affect trace sampling. The RLC case is for qualitative damping interpretation; no exact analytical waveform or measured quality factor is claimed. AC analysis is a small-signal steady-state frequency sweep of the stated linear model.

## 7. Data collection and records

### 7.1 Data to collect

| Data ID | Quantity/output | Source (instrument/software/model) | Unit or format | Collection method/conditions | Precision or sampling requirement |
|---|---|---|---|---|---|
| DATA-01 | RC/RL values and time constants | Supplied models and hand calculations | Ω, F, H, s | Calculate before running simulations | Show units and formula |
| DATA-02 | RC transient output | ngspice | Time and voltage | Run rc_step.cir | Preserve generated data and actual console output |
| DATA-03 | RL transient output | ngspice | Time, voltage and current | Run rl_step.cir | Preserve generated data and actual console output |
| DATA-04 | RLC transient output | ngspice | Time and selected node/current variables | Run rlc_damped.cir | Qualitative classification only |
| DATA-05 | RC AC sweep | ngspice | Frequency, magnitude/phase vectors | Run rc_ac_sweep.cir | Preserve frequency range and data |
| DATA-06 | Independent calculations/plots | Hand calculation or optional Octave | Tables/plots | Compare only with same model assumptions | Label as calculated |

### 7.2 Raw record

Retain original netlists, simulator version, command transcripts, console messages, generated data files, calculations and plots. Keep raw simulator data separate from rounded analytical summaries.

### 7.3 Measurement/evidence classification

- DATA-01 and DATA-06: calculated.
- DATA-02–DATA-05: simulator-produced computational output.
- Waveform classification and comparisons: inferred from the stated models.
- No quantity is physically measured.

## 8. Calculations, analysis and uncertainty

### 8.1 Required calculations

For the RC netlist, τ = RC = (1 kΩ)(10 μF) = 10 ms. For the RL netlist, τ = L/R = 10 mH/100 Ω = 0.1 ms; the final ideal current for 5 V is 50 mA. For the AC netlist, fc = 1/(2πRC) ≈ 1.59 kHz. At the ideal first-order RC cutoff, magnitude ratio = 1/√2 and phase = −45°. For RLC, record the stated ideal parameters and qualitative damping; do not derive a general second-order solution.

### 8.2 Analysis procedure

Compare selected points in the transient output with the expected first-order exponential; inspect inductor-current continuity; compare AC magnitude/phase trends with impedance calculations; and describe the RLC waveform qualitatively. Record solver time step and the analysis interval when comparing a numerical trace with a predicted time constant.

### 8.3 Uncertainty and error

No physical measurement uncertainty is estimated. Solver precision, discretisation, numerical convergence, time-step selection, rounding and model simplification are computational limitations. These are not instrument uncertainty or experimental error bars.

### 8.4 Simulation and numerical limitations

The models are ideal and lumped. They omit component tolerance, parasitic resistance/inductance/capacitance, temperature effects, source impedance unless explicitly modelled, measurement loading and electromagnetic coupling. ngspice AC analysis is a small-signal steady-state model analysis; it is not a physical sweep. The RLC trace is qualitative and does not replace later higher-order mathematical analysis.

## 9. Results, interpretation and limitations

### 9.1 Required interpretation

Explain RC/RL exponential responses and time constants, capacitor-voltage/inductor-current continuity, the qualitative damping in the RLC simulation, and the RC magnitude/phase response across frequency. Connect each interpretation to its analytical prediction and netlist parameters.

### 9.2 Conclusion limits

The activity demonstrates ideal-model behaviour under the supplied assumptions. It does not determine real component values, tolerances, safety, thermal limits, physical frequency response or actual transient measurements. The qualitative RLC run does not establish an exact second-order response derivation.

### 9.3 Physical versus simulated evidence

All waveform and sweep outputs are simulated. Analytical values are calculated predictions; conclusions are inferences from the model. No physical circuit or measurement is used.

### 9.4 Failure and anomaly handling

If a netlist fails, preserve the full error text and check source syntax, element/node names, units, analysis command and simulation interval. If numerical outputs do not align with predictions, check the initial condition, steady-state assumption, time step, frequency scale and model values. Do not replace missing simulator output with analytical values without labelling the two differently.

## 10. Report, assessment and self-check

### 10.1 Required report or equivalent record

Retain the four netlists, ngspice version, commands, analytical time constants/cutoff frequency, generated data files, selected trace/frequency table, analytical/simulated comparisons, evidence classification and model limitations.

### 10.2 Assessment mapping

Ungraded Stage 6 computational practice only; supports LO-01/LO-02 and U02-LO-01/U02-LO-02. No marks or formal Assessment ID are created. Scored assessment belongs to Stage 7.

### 10.3 Self-check material

Check τRC = 10 ms, τRL = 0.1 ms, final RL current = 50 mA, fc ≈ 1.59 kHz, RC magnitude ratio ≈ 0.707 and phase ≈ −45° at fc. Confirm the RLC analysis remains qualitative. Preserve actual simulator outputs and distinguish them from calculated predictions. Learners self-check; AI does not grade.

### 10.4 Completion evidence

Retain DATA-01–DATA-06, all four netlist runs, generated output files, analytical calculations, comparison tables/plots and an explicit statement of simulation limitations.

---

**Laboratory acceptance check:** Another learner can run the four supplied ngspice netlists, reproduce the stated ideal analyses, compare simulator output with independent calculations and distinguish simulated waveforms from physical measurement without assembling a real circuit.
