# EEE-201 — LAB-01: DC Network Laws and Equivalent Models (Simulation Only)

**Template:** Approved Laboratory and Experimental-Work Template v1.0.0  
**Course:** EEE-201 — Circuit Theory and Analysis  
**Version and status:** 0.1.0 / planned  
**Unit:** U02; **Sessions:** U02-S02–S07  
**Laboratory ID:** LAB-01  
**Assessment:** Ungraded Stage 6 computational practice; no Assessment ID or marks

## 1. Purpose and activity identity

### 1.1 Purpose

Use ngspice netlists to explore ideal resistive-network behaviour and compare analytical predictions with simulator outputs. The activity reinforces Ohm's law, KCL/KVL, series/parallel equivalents, superposition/source transformations and Thévenin/Norton thinking within EEE-01.1–EEE-01.3.

### 1.2 Activity type

Software-only computational experiment using ngspice 47 or a compatible release. No physical circuit is assembled, wired, connected, measured or tested. The netlists are simulated models and are not construction instructions. No electrical source, resistor, breadboard, measuring instrument or hardware is required or authorised by this activity.

### 1.3 Parent references

Course outcomes LO-01/LO-02; unit outcomes U02-LO-01/U02-LO-02; sessions U02-S02–S07. Ungraded Stage 6 practice only; no scored Assessment ID exists.

## 2. Objectives and outcome mapping

| Laboratory objective ID | Measurable objective | Course/unit outcome ID(s) | Evidence expected |
|---|---|---|---|
| LAB-01-OBJ-01 | Predict a resistive network's node voltage and branch currents using Ohm's law and KCL. | LO-01; U02-LO-01; LO-02; U02-LO-02 | Hand calculations and labelled netlist results |
| LAB-01-OBJ-02 | Compare the original network with an equivalent loaded network using terminal behaviour. | LO-01/LO-02; U02-LO-01/U02-LO-02 | Thévenin calculation, load calculation and simulator output |
| LAB-01-OBJ-03 | Explain the role of reference directions and simulator current signs. | LO-01; U02-LO-01 | Sign-convention interpretation |
| LAB-01-OBJ-04 | Distinguish calculated predictions, simulator output and inferred conclusions. | LO-02; U02-LO-02 | Evidence classification and limitations |

**Coverage check:** The netlists test only the stated ideal models. The activity supports understanding of equations, node/branch relationships and equivalent terminal behaviour; it does not establish real-component tolerances or physical measurements.

## 3. Preparation and entry requirements

### 3.1 Required prior knowledge

Circuit quantities and units; Ohm's law; KCL/KVL; series/parallel resistances; reference voltage/current directions; linear-system solution; U02-S02–S07.

### 3.2 Pre-laboratory preparation

Use the course files:

- `degree/learning-materials/EEE-201/code/dc_network.cir`
- `degree/learning-materials/EEE-201/code/thevenin_load.cir`

Use ngspice 47 or a compatible ngspice release. Record the installed version and execution environment. The supplied files are netlists for local software simulation only. No schematic-to-hardware conversion, electrical assembly or physical measurement is part of the activity.

### 3.3 Entry check

No separate scored entry assessment. Before running a netlist, calculate the predicted node voltage and branch currents from the ideal values and identify the chosen reference directions.

## 4. Equipment, software and materials

| Item ID | Equipment/component/material/software | Purpose | Version/specification/range | Required or alternative | Availability/acquisition route |
|---|---|---|---|---|---|
| EQ-01 | Linux-compatible computer and terminal | Run local simulation software | Existing system | Required | Existing computer |
| EQ-02 | ngspice | Solve the supplied ideal netlists | Reference ngspice 47; compatible release acceptable | Required | Official ngspice source/download page or Linux distribution package |
| EQ-03 | dc_network.cir | Resistive-network simulation | Supplied course netlist | Required | Repository path above |
| EQ-04 | thevenin_load.cir | Loaded-divider/equivalent comparison | Supplied course netlist | Required | Repository path above |
| EQ-05 | GNU Octave | Optional independent arithmetic/table/plot check | Reference 11.3.0 | Optional | Official GNU Octave download or Linux distribution package |

No physical circuit equipment or measuring instrument is required. The only required executable tool is the local simulator.

## 5. Safety requirements and operating limits

### 5.1 Hazard and control record

| Hazard/source | Applicable operating limit | Control or prohibition | Stop condition | Supervision or location requirement |
|---|---|---|---|---|
| No physical electrical apparatus is used | Software simulation only | Run the supplied netlists locally; do not build, wire or connect a real circuit | Stop if an instruction or interpretation appears to require physical electrical activity | Ordinary self-study on a computer |

### 5.2 Programme safety constraints

- This is a software-only activity. There is no physical circuit assembly, wiring, power supply or measurement.
- Do not use the netlists as directions for constructing a physical circuit.
- Do not connect the simulator to external hardware or measurement instruments.
- Treat all voltage/current values as ideal-model variables and simulator output, not physical evidence.

### 5.3 Emergency and stop procedure

No physical experiment occurs. If the software behaves unexpectedly, stop the simulation, preserve the output/error message, inspect the netlist and check the stated model assumptions. Do not attempt physical testing as a workaround.

## 6. Setup and reproducible procedure

### 6.1 Setup and configuration

Place the two netlists in a working directory. Record operating system, ngspice version, source revision and exact commands. Run one netlist at a time. Preserve the original netlist and generated output separately. The calculations below are analytical predictions, not recorded simulator results.

### 6.2 Procedure

| Step | Action and conditions | Expected observation/check | Record produced |
|---:|---|---|---|
| 1 | Read dc_network.cir and identify the ideal source, series resistor, parallel branches, reference node and output node. | Each node and element has a stated role; no physical build is implied. | Annotated netlist map |
| 2 | Calculate R2 parallel R3, total resistance, source current, output voltage and branch currents by hand. | R2||R3 = 2 kΩ; total = 4 kΩ; ideal prediction V(out) = 6 V. | Analytical working |
| 3 | Run `ngspice -b dc_network.cir`. | ngspice reports the operating-point result for the supplied ideal network. | Actual console output and simulator version |
| 4 | Compare simulator node voltage/current signs with the hand calculations. | Magnitudes agree within numerical tolerance; current sign depends on the simulator's reference direction. | Comparison table |
| 5 | Check KCL at the output node and verify resistor voltage/current relationships. | The branch-current sum and element relations agree within displayed precision. | KCL/Ohm verification |
| 6 | Read thevenin_load.cir and calculate the open-circuit Thévenin voltage and resistance for its stated terminal pair. | Vth = 6 V and Rth = 1 kΩ for the divider model. | Thévenin derivation |
| 7 | Calculate the loaded terminal voltage/current for Rload = 2 kΩ and verify the same result using the equivalent source. | Ideal prediction Vload = 4 V and Iload = 2 mA. | Equivalent-network comparison |
| 8 | Run `ngspice -b thevenin_load.cir`. | Simulator output reflects the loaded-divider operating point. | Actual console output |
| 9 | Compare original and equivalent predictions, and record any differences in sign, precision or display format. | Terminal voltage/current are the comparison quantities; internal nodes need not match. | Requirement/evidence table |
| 10 | Write a conclusion distinguishing analytical calculation, simulator output and inferred model behaviour. | No result is labelled physically measured. | Evidence classification and limitations |

### 6.3 Reproducibility limits

The supplied models use ideal voltage sources and ideal resistors. Real source resistance, resistor tolerance, temperature, parasitic effects and instrument loading are not represented except where deliberately included as explicit model elements. Simulator version, solver tolerance and output formatting can affect displayed precision. No measurement accuracy is inferred.

## 7. Data collection and records

### 7.1 Data to collect

| Data ID | Quantity/output | Source (instrument/software/model) | Unit or format | Collection method/conditions | Precision or sampling requirement |
|---|---|---|---|---|---|
| DATA-01 | Source and resistor values | Supplied netlist | V, Ω | Transcribe model inputs | Preserve stated values |
| DATA-02 | Equivalent resistance and predicted node voltage | Hand calculation | Ω, V | Reduce network algebraically | Show intermediate steps |
| DATA-03 | Branch currents and KCL sum | Hand calculation | A | Apply Ohm's law/KCL | State reference directions |
| DATA-04 | Operating-point node voltage/currents | ngspice | Simulator variables | Run .op netlist | Preserve actual output/signs |
| DATA-05 | Thévenin values and loaded terminal result | Hand calculation | V, Ω, A | Derive from the stated terminal pair | State load value |
| DATA-06 | Equivalent-network operating point | ngspice | Simulator variables | Run loaded netlist | Preserve actual output |

### 7.2 Raw record

Retain the original netlists, simulator version, execution commands, complete console output, analytical calculations and comparison table. Do not overwrite simulator output with rounded values. Label the analytical calculation and simulator data as separate records.

### 7.3 Measurement/evidence classification

- DATA-01: supplied model parameters.
- DATA-02, DATA-03, DATA-05: calculated predictions.
- DATA-04 and DATA-06: simulator-produced computational results.
- Explanations and model comparisons: inferences from the ideal network.
- No value is physically measured.

## 8. Calculations, analysis and uncertainty

### 8.1 Required calculations

For the first netlist, calculate R23 = (3 kΩ × 6 kΩ)/(3 kΩ + 6 kΩ) = 2 kΩ; RT = 2 kΩ + 2 kΩ = 4 kΩ; source current = 12 V/4 kΩ = 3 mA; output voltage = 6 V; branch currents = 2 mA and 1 mA. For the loaded-divider example, calculate Vth = 6 V and Rth = 2 kΩ || 2 kΩ = 1 kΩ; with a 2 kΩ load, Vload = 4 V and Iload = 2 mA.

### 8.2 Analysis procedure

Check the operating point against the analytical model. Explain why a negative source-current sign can coexist with positive current delivered to the network under the simulator's source reference convention. Compare the original and Thévenin-equivalent networks only at their external terminals.

### 8.3 Uncertainty and error

No physical measurement uncertainty is estimated because the activity contains no physical measurement. Numerical solver tolerances, finite printed precision and model omissions are computational limitations, not experimental measurement uncertainty.

### 8.4 Simulation and numerical limitations

The netlists are ideal lumped resistive models. They omit physical resistor tolerance, temperature coefficients, wiring resistance, source loading and measuring-instrument effects. Simulator output is not a physical measurement and does not validate a built circuit.

## 9. Results, interpretation and limitations

### 9.1 Required interpretation

Explain the relation between KCL, branch current and node voltage; verify power consistency in the ideal model; identify the Thévenin terminal pair; and explain why an equivalent network preserves external terminal behaviour rather than internal structure.

### 9.2 Conclusion limits

The activity supports analysis of ideal linear resistive networks and equivalent models. It does not establish component accuracy, real source behaviour, actual heating, current capacity, physical safety or the performance of a hardware circuit.

### 9.3 Physical versus simulated evidence

The hand calculations are calculated predictions. ngspice output is computationally simulated. Written conclusions are inferences from the ideal circuit models. No physical measurement or construction occurs.

### 9.4 Failure and anomaly handling

If ngspice reports a parse or convergence error, preserve the complete error output and check element names, node names, units and control-block syntax. If a result differs from calculation, recheck reference directions, the selected output node, equivalent-resistance reduction and simulator assumptions. Do not invent missing output or replace it with a predicted value without labelling the distinction.

## 10. Report, assessment and self-check

### 10.1 Required report or equivalent record

Retain the model map, parameter table, hand calculations, KCL/Ohm checks, Thévenin derivation, ngspice version/commands/output, analytical-versus-simulated comparison and model limitations.

### 10.2 Assessment mapping

Ungraded Stage 6 computational practice only; supports LO-01/LO-02 and U02-LO-01/U02-LO-02. No marks or formal Assessment ID are created. Scored assessment belongs to Stage 7.

### 10.3 Self-check material

Check R2||R3 = 2 kΩ; total resistance = 4 kΩ; predicted output = 6 V; predicted branch currents = 2 mA and 1 mA; KCL sum = source current; Vth/Rth = 6 V/1 kΩ; loaded output = 4 V; and loaded current = 2 mA. Compare against actual simulator output and preserve signs/precision. Learners self-check; AI does not grade.

### 10.4 Completion evidence

Retain DATA-01–DATA-06, the actual netlist execution record, analytical calculations, equivalent-circuit comparison and a concise statement of what simulation cannot establish.

---

**Laboratory acceptance check:** Another learner can run the two supplied ngspice netlists, reproduce the stated model analyses, check them against independent calculations and distinguish calculated predictions from simulator outputs without assembling or measuring any physical circuit.
