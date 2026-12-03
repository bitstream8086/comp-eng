# Laboratory and experimental-work template

**Template status:** Approved 2026-12-03 — Prompt 5; programme-owner approval recorded.  
**Template revision:** 1.0.0  
**Governing authority:** governance/01-curriculum-architecture.md §8, especially §8.2; governance/02-course-generation-standard.md §§5, 7–9 and 11–13.  
**Use:** One record per laboratory or experimental activity. Attach it to a course and, where applicable, a learning unit/session and assessment. A simulation is not physical measurement.

## Shared record and linkage

**Course code:** [REQUIRED: parent course code]  
**Course title:** [REQUIRED: exact parent course title]  
**Version and status:** [REQUIRED: same course version and lifecycle status as parent course]  
**Unit ID:** [Unit ID or “Not applicable” with reason]  
**Session ID:** [Session ID or “Not applicable” with reason]  
**Laboratory ID:** [REQUIRED: stable ID, e.g. LAB-01]  
**Title:** [REQUIRED: precise activity title]  
**Assessment ID:** [Assessment ID if formally assessed; otherwise “Ungraded practice”]

## 1. Purpose and activity identity

### 1.1 Purpose
[REQUIRED: explain why this practical activity is included and how it serves the course/unit outcomes.]

### 1.2 Activity type
[REQUIRED: identify the activity as physical experiment, physical construction/measurement, computational experiment, simulation or a justified combination. Do not use the label “physical measurement” for simulator output.]

### 1.3 Parent references
[REQUIRED: identify the parent unit/session, course outcome IDs, unit outcome IDs and assessment reference where applicable.]

## 2. Objectives and outcome mapping

State measurable objectives that define what the learner will do and what evidence will demonstrate it.

| Laboratory objective ID | Measurable objective | Course/unit outcome ID(s) | Evidence expected |
|---|---|---|---|
| LAB-01-OBJ-01 | [Observable performance] | [LO-IDs] | [Measurement, record, analysis or artefact] |

**Coverage check:** [Explain how the activity contributes to each mapped outcome and why its evidence is suitable.]

## 3. Preparation and entry requirements

### 3.1 Required prior knowledge
[REQUIRED: identify the knowledge, skills and safety preparation necessary before beginning.]

### 3.2 Pre-laboratory preparation
[REQUIRED: list required reading, calculations, setup preparation, software installation or readiness demonstrations. Reference Resource IDs.]

### 3.3 Entry check
[REQUIRED: identify any readiness/entry assessment or state “No separate entry assessment” with reason and the method for confirming readiness.]

## 4. Equipment, software and materials

List all items required to reproduce the activity. Identify alternatives and any limitations.

| Item ID | Equipment/component/material/software | Purpose | Version/specification/range | Required or alternative | Availability/acquisition route |
|---|---|---|---|---|---|
| EQ-01 | [Exact item] | [Use] | [Version, rating or specification] | [Required/alternative] | [Available source or owner-provided item] |

Include, where relevant: instruments and probes, components, power sources, protective equipment, software, simulator version, operating system, libraries, datasets and configuration files. Do not invent supplier, price or availability information.

## 5. Safety requirements and operating limits

### 5.1 Hazard and control record
[REQUIRED: identify relevant electrical, chemical, mechanical, thermal, optical, environmental or other hazards. Use only hazards relevant to the actual activity.]

| Hazard/source | Applicable operating limit | Control or prohibition | Stop condition | Supervision or location requirement |
|---|---|---|---|---|
| [Hazard or “None identified” with basis] | [Voltage/current/temperature/force/chemical limit or N/A] | [Specific control] | [Condition requiring stop] | [Requirement] |

### 5.2 Programme safety constraints
- No mains-voltage activities.
- No unsafe home experiments.
- Do not use equipment or materials whose safe limits, condition or operation cannot be established.
- Do not proceed when a required control, protective measure or safe operating limit is missing.
- State voltage, current, chemical, mechanical and thermal limits where relevant; “be careful” is not a safety procedure.

### 5.3 Emergency and stop procedure
[REQUIRED where a hazard exists: state safe stop conditions and the appropriate response. Do not instruct the learner to improvise hazardous repairs.]

## 6. Setup and reproducible procedure

### 6.1 Setup and configuration
[REQUIRED: specify the physical arrangement or software environment, connections, settings, initial conditions, calibration/configuration and checks needed before the activity.]

### 6.2 Procedure
[REQUIRED: provide numbered, reproducible steps. Each step must identify the action, relevant settings/conditions and what the learner records or verifies.]

| Step | Action and conditions | Expected observation/check | Record produced |
|---:|---|---|---|
| 1 | [Precise action] | [Check] | [Data/record] |

### 6.3 Reproducibility limits
[REQUIRED: identify factors that affect repeatability, permitted tolerances and conditions the procedure does not control.]

## 7. Data collection and records

### 7.1 Data to collect
[REQUIRED: identify every observation, reading, test case, software output, calculated input or model variable required.]

| Data ID | Quantity/output | Source (instrument/software/model) | Unit or format | Collection method/conditions | Precision or sampling requirement |
|---|---|---|---|---|---|
| DATA-01 | [Quantity/output] | [Instrument, software or model] | [Unit/format] | [Method and conditions] | [Precision/sampling] |

For computational work, data includes test cases, expected-versus-observed results, benchmark timings, profiling traces and log outputs. State the relevant recording format and precision requirements.

### 7.2 Raw record
[REQUIRED: specify the table, file, log, notebook or report in which raw data and run conditions are retained. Preserve raw observations separately from processed results.]

### 7.3 Measurement/evidence classification
[REQUIRED: label each result as physically measured, simulator-produced, calculated, inferred or externally sourced. A simulation result is not physical measurement.]

**Format illustration only:** DATA-01: source = [instrument/software/model]; classification = [measured/simulated/calculated/inferred]. This is the expected recording form, not a real result.

## 8. Calculations, analysis and uncertainty

### 8.1 Required calculations
[REQUIRED: list equations, data transformations, statistical operations or computational analyses. Define inputs, units, assumptions and method references.]

### 8.2 Analysis procedure
[REQUIRED: state how collected data is processed, compared, plotted or otherwise analysed.]

### 8.3 Uncertainty and error
[REQUIRED where measurement uncertainty or experimental error is meaningful: identify relevant sources, method of estimation, precision, uncertainty propagation where appropriate, and limits on conclusions. If not relevant, state why.]

### 8.4 Simulation and numerical limitations
[For simulation: discuss model assumptions, numerical limitations, parameter sensitivity and what the model can or cannot establish. Do not describe numerical error as physical measurement uncertainty.]

## 9. Results, interpretation and limitations

### 9.1 Required interpretation
[REQUIRED: specify the questions the learner must answer about the results, including comparison with predictions or expected behaviour.]

### 9.2 Conclusion limits
[REQUIRED: identify what conclusions the data can support and what it cannot establish.]

### 9.3 Physical versus simulated evidence
[REQUIRED: state clearly whether the activity establishes physical behaviour, model behaviour, calculated behaviour or an inference. Never claim a physical result from a simulator alone.]

### 9.4 Failure and anomaly handling
[REQUIRED: state how unexpected, invalid, missing or out-of-range data is reported and checked. Do not direct unsafe repetition.]

## 10. Report, assessment and self-check

### 10.1 Required report or equivalent record
[REQUIRED: state the expected output and its necessary parts: objective, method, setup, raw data, calculations, analysis, uncertainty/error where relevant, interpretation, limitations and sources.]

### 10.2 Assessment mapping
[REQUIRED: cite Assessment ID(s), mapped outcomes, evidence, marks and evaluation criteria. Use the canonical Assessment template for scored assessment.]

### 10.3 Self-check material
[REQUIRED: provide expected observations/ranges or a reasoned evaluation rubric where appropriate. Do not present unverified results as authoritative. The learner checks their own work; AI does not grade it.]

### 10.4 Completion evidence
[REQUIRED: list the retained raw data, analysis, report, code/configuration files and any artefact that demonstrate the activity objectives.]

---

**Laboratory acceptance check:** Another learner must be able to identify the equipment/software and versions, understand the limits and controls, reproduce the procedure, collect the specified data, perform the required analysis and interpret the results using the published instructions. The activity must not claim more than the instruments or model can establish.
