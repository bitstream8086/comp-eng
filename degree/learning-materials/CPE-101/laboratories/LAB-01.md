# CPE-101 — LAB-01: Combinational logic construction and verification

**Template:** Approved Laboratory and Experimental-Work Template v1.0.0  
**Course code:** CPE-101  
**Course title:** Digital Logic and Digital Systems  
**Version and status:** 0.1.0 / planned  
**Unit ID:** U01  
**Session ID:** U01-S04–U01-S08  
**Laboratory ID:** LAB-01  
**Title:** Combinational logic construction and verification  
**Assessment ID:** Ungraded practice — no formal Assessment ID assigned

## 1. Purpose and activity identity

### 1.1 Purpose

Practise translation from a Boolean specification through truth table and minimisation to a gate-level combinational model, then verify the model with complete input coverage for the bounded example.

### 1.2 Activity type

Computational experiment using a digital-logic simulator. All observations and timing values are simulator-produced or explicitly configured model parameters; none is physical measurement.

### 1.3 Parent references

- Course outcomes: LO-01 and LO-02.
- Unit outcomes: U01-LO-01 and U01-LO-02.
- Parent unit/session: U01 / U01-S04–U01-S08.
- Knowledge nodes: CPE-01.2 and CPE-01.3.
- Assessment: ungraded Stage 6 practice; any scored instrument belongs to Stage 7.

## 2. Objectives and outcome mapping

| Laboratory objective ID | Measurable objective | Course/unit outcome IDs | Evidence expected |
|---|---|---|---|
| LAB-01-OBJ-01 | Build a bounded digital-logic model from a stated Boolean or state specification. | LO-02; U01-LO-02 | Reproducible simulator circuit file. |
| LAB-01-OBJ-02 | Apply specified test vectors or state sequences and compare expected with observed simulator outputs. | LO-01; LO-02; U01-LO-01; U01-LO-02 | Test table and simulation trace. |
| LAB-01-OBJ-03 | Explain the model assumptions and distinguish simulated behaviour from physical hardware evidence. | LO-01; U01-LO-01 | Limitations statement. |

**Coverage check:** This activity supports the mapped computational/design evidence. It does not replace theoretical instruction, formal assessment or physical validation in later courses.

## 3. Preparation and entry requirements

### 3.1 Required prior knowledge

Review Boolean identities, truth tables, Karnaugh maps, gate behaviour and the combinational circuit analysis/design method in U01-S02–S06.

### 3.2 Pre-laboratory preparation

Review the linked session(s), read the Logisim-evolution project release instructions and open the official release page. Record the installed version. The programme tool version target is 5.1.0 (released 2026-11-26); later compatible releases may be used only after the course resource record is updated.

### 3.3 Entry check

No separate scored entry assessment. Before beginning, the learner should be able to state the expected truth table or state-transition sequence independently of the simulator.

## 4. Equipment, software and materials

| Item ID | Equipment/component/material/software | Purpose | Version/specification/range | Required or alternative | Availability/acquisition route |
|---|---|---|---|---|---|
| EQ-01 | Logisim-evolution | Digital logic construction and simulation | 5.1.0 target; GPL-3.0 project | Required | Official release page: https://github.com/logisim-evolution/logisim-evolution/releases |
| EQ-02 | Linux-compatible computer and text editor | Run simulator and retain design/test records | Project's current system requirements | Required | Existing system; no paid software |
| EQ-03 | Learner-created specification and test table | Preserve expected behaviour and results | Plain text/Markdown/table | Required | Learner-created |

## 5. Safety requirements and operating limits

### 5.1 Hazard and control record

| Hazard/source | Applicable operating limit | Control or prohibition | Stop condition | Supervision or location requirement |
|---|---|---|---|---|
| Software-only digital logic simulation; no physical electrical connection | No voltage/current exposure; no physical circuit is assembled | Keep the activity virtual; do not reproduce circuit diagrams as physical wiring | Stop if physical components or electrical construction appear necessary | Ordinary computer use; no physical laboratory required |

### 5.2 Programme safety constraints

- This is a software-only computational experiment.
- No physical wiring, powered breadboards, batteries, bench supplies or mains connections are used.
- Do not infer physical voltage/current limits or real-device performance from the simulator.
- Simulation output must not be labelled physical measurement.

### 5.3 Emergency and stop procedure

No physical emergency procedure applies to the software-only activity. Stop the task if it would require physical construction or unverified hardware.

## 6. Setup and reproducible procedure

### 6.1 Setup and configuration

Obtain Logisim-evolution only from the official project release page. Use the Linux-compatible release. The portable JAR requires a compatible Java runtime (Java 21 or newer is stated by the current project documentation); use the official platform installer if it provides a bundled runtime. Record application and runtime versions. Start a new design and save the native project file before building the circuit.

### 6.2 Procedure

| Step | Action and conditions | Expected observation/check | Record produced |
|---:|---|---|---|
| 1 | Open Logisim-evolution and record application/runtime version. | Version is available for later reproduction. | Toolchain note. |
| 2 | Create a new project and define named input/output pins matching the specification. | Signal names and widths match the written design. | Saved initial project. |
| 3 | Build the required gates/components without adding unrequested functionality. | Circuit structure corresponds to the derived equation or state model. | Circuit file and annotated screenshot/diagram. |
| 4 | Enter the expected test vectors or state sequence independently derived before simulation. | Each test case is traceable to the specification. | Expected-output table. |
| 5 | Run each input combination or state step and record the displayed output. | Observed model outputs can be compared with expected outputs. | Simulator-output table. |
| 6 | Investigate any mismatch by checking signal polarity, component configuration, state initialisation and connections. | A defect is corrected or documented. | Debugging record and revised circuit. |
| 7 | Repeat selected cases after correction and save the final model. | The final simulator project reproduces the recorded behaviour. | Final project file and test record. |

### 6.3 Reproducibility limits

Record application version, operating environment, circuit file, component properties, initial states and test vectors. Component timing features vary by model and settings. A reproducible simulation is not a physical circuit measurement or proof of operation on real hardware.

## 7. Data collection and records

### 7.1 Data to collect

| Data ID | Quantity/output | Source | Unit or format | Collection method/conditions | Precision or sampling requirement |
|---|---|---|---|---|---|
| DATA-01 | Application/runtime version | Software | Version strings | Record before use | Exact version |
| DATA-02 | Circuit specification and configuration | Learner/model | Native file and diagram | Save after construction | Preserve project file |
| DATA-03 | Input/test vectors or state sequence | Learner-created | Binary values/table | Derive from specification | Complete relevant cases |
| DATA-04 | Expected outputs | Learner-derived from theory | Binary/table | Before simulation | Full relevant truth/state table |
| DATA-05 | Observed outputs/traces | Simulator | Binary/table/trace | Run saved tests | Preserve unedited output record |
| DATA-06 | Differences and corrections | Learner analysis | Notes/table | Compare expected and observed | Explain each mismatch |

### 7.2 Raw record

Retain the native project file, version note, component settings, specification, complete test vectors, expected values, raw simulator outputs and debugging changes. Keep expected and observed results in separate columns.

### 7.3 Measurement/evidence classification

The project file is a constructed digital model; output states and traces are simulator-produced; expected truth-table values and any derived expressions are calculated. None is physically measured.

## 8. Calculations, analysis and uncertainty

### 8.1 Required calculations

Derive the Boolean function from its truth table; simplify it algebraically or with a Karnaugh map; calculate the expected output for each input combination. Do not claim measurement uncertainty for simulated Boolean results.

### 8.2 Analysis procedure

Compare every relevant test case with its expected output. Trace intermediate signals or states to localise a mismatch. Explain why the circuit matches or fails the specification. Use timing outputs only if the simulator exposes an appropriate model and the chosen settings are recorded.

### 8.3 Uncertainty and error

Physical measurement uncertainty is not applicable because no physical instrument or circuit is used. Logical errors, incomplete test coverage, incorrect model configuration and simulator limitations must be documented instead.

### 8.4 Simulation and numerical limitations

The simulator represents digital logic according to configured component models. It cannot establish actual electrical voltage levels, current, noise margins, physical propagation delay, setup/hold compliance or signal integrity of a real device. Timing values are model parameters, not measurements.

## 9. Results, interpretation and limitations

### 9.1 Required interpretation

Explain whether every observed output matches the independently derived truth table; identify any polarity, wiring or expression defect; compare the original and minimised representations.

### 9.2 Conclusion limits

Conclusions apply to the saved digital model, its component configuration and the recorded test set. They do not demonstrate physical hardware operation, real-world timing margins or electrical safety.

### 9.3 Physical versus simulated evidence

All circuit outputs and traces are simulated; expected truth tables and state sequences are calculated from the specification. No physical measurement is made.

### 9.4 Failure and anomaly handling

Record invalid or missing outputs and the test case that caused them. Re-check signal names, polarity, widths, component properties and initial state. Do not attempt physical construction to investigate a simulator failure.

## 10. Report, assessment and self-check

### 10.1 Required report or equivalent record

Retain objective, tool/runtime version, specification, circuit file, settings, test vectors, expected and observed outputs, debugging record, interpretation and limitations.

### 10.2 Assessment mapping

Ungraded Stage 6 practice only. Supports LO-01/LO-02 and U01-LO-01/U01-LO-02. No marks, weighting or formal Assessment ID is assigned. Any scored task must be designed with the approved assessment template in Stage 7.

### 10.3 Self-check material

Check that every test case is tied to the independent specification, expected results are determined before simulation, all relevant cases are covered, initial state and active signal levels are recorded, and no simulator result is described as physical measurement.

### 10.4 Completion evidence

Retain the native project file, version/settings record, specification, complete test table, expected-versus-observed results, debug notes and limitations statement.

---

**Laboratory acceptance check:** Another learner can identify the exact tool/version, reproduce the model and test set, compare expected with simulated output, inspect defects and understand the model's limits.
