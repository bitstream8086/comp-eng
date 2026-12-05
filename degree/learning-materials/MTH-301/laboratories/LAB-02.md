# MTH-301 — LAB-02: State-space response, eigenstructure and transfer function

**Template:** Approved Laboratory Specification Template v1.0.0  
**Course:** MTH-301 — Differential Equations and Dynamical Systems  
**Version and status:** 0.1.0 / developing  
**Laboratory ID:** LAB-02  
**Activity title:** Numerical state-space response and transform-domain cross-check  
**Unit/session:** U01-S06–S07 and U02-S04–S05  
**Assessment linkage:** Stage 7 assessment IDs to be added; this laboratory is not scored until an assessment instrument explicitly assigns marks.

## 1. Purpose and activity identity

### 1.1 Purpose
Connect a second-order ODE, a two-state model, eigenvalues/phase-plane behaviour and a transfer-function step response. Compare computational results with analytical expressions.

### 1.2 Activity type
Virtual/computational laboratory.

### 1.3 Parent references
MTH-301 U01/U02; U01-LO-01/02; U02-LO-02; RES-03; source files state_space_response_ode45.m and transfer_function_response.m.

## 2. Objectives and outcome mapping
- Convert y''+3y'+2y=0 to a state-space system.
- Compute eigenvalues and relate their real parts to asymptotic stability.
- Simulate the zero-input response from a stated initial condition.
- Derive the transfer function of y''+3y'+2y=2u(t) under zero initial conditions.
- Compare its unit-step response with an analytical expression and explain pole/response implications.

| Objective | Performance | Outcome | Evidence |
|---|---|---|---|
| LAB02-OBJ-01 | Form A matrix and compute eigenpairs | U01-LO-01 | Matrix/eigenvalue working |
| LAB02-OBJ-02 | Simulate and check state response | U01-LO-02 | Octave output and phase portrait |
| LAB02-OBJ-03 | Derive transfer function and poles | U02-LO-02 | Algebraic derivation |
| LAB02-OBJ-04 | Compare computed and analytical step response | U02-LO-02 | Plot/error and interpretation |

## 3. Preparation and entry requirements

### 3.1 Required prior knowledge
Second-order constant-coefficient ODEs, two-state representation, 2×2 eigenvalues and transfer-function definition/zero-state assumption.

### 3.2 Pre-laboratory preparation
Review U01-S04/S06/S07 and U02-S04. Read RES-03 and identify the ode45 function signature.

### 3.3 Entry check
Write the state definition and transfer-function denominator before running the scripts. Revisit unit notes if state ordering or zero-initial-condition meaning is unclear.

## 4. Equipment, software and materials
GNU Octave 11.3.0; source files state_space_response_ode45.m and transfer_function_response.m; Octave core matrix/eigenvalue, ODE and plotting functions; no external package.

## 5. Safety requirements and operating limits

### 5.1 Hazard and control record
Not applicable: no physical apparatus or external system is used.

### 5.2 Programme safety constraints
No hardware is tested. Numerical trajectories are not physical oscilloscope measurements.

### 5.3 Emergency and stop procedure
Stop if scripts differ from the published source or unexpectedly request external access. The supplied scripts are local mathematical computations.

## 6. Setup and reproducible procedure

### 6.1 Setup and configuration
1. Run the Octave version command and record its output.
2. Save both source files in the same working directory.
3. Read the equations/state ordering before running.

### 6.2 Procedure
1. Run state_space_response_ode45.
2. Record eigenvalues; check that they are −1 and −2.
3. Compare numerical trajectories with exact state expressions; inspect phase portrait.
4. Run transfer_function_response.
5. Record poles, transfer-function denominator and unit-step response/error.
6. Explain the relationship between ODE, state-space matrix and transfer function; state the zero-initial-condition assumption for the transfer ratio.

### 6.3 Reproducibility limits
Octave version, tolerance and floating-point platform may cause small numeric differences. Exact analytical forms provide the comparison reference.

## 7. Data collection and records

### 7.1 Data to collect
Octave version, solver tolerance, solver completion/error message, eigenvalues, initial state, sampled trajectory, transfer function/poles, maximum absolute error and plots.

### 7.2 Raw record

| Item | Expected analytical result | Learner-recorded value | Evidence |
|---|---|---|---|
| Eigenvalues of A | −1, −2 | Record actual output | Console |
| Zero-input y(t) | 2e^(-t)−e^(-2t) | Record solver comparison | Script/output |
| Zero-input y'(t) | −2e^(-t)+2e^(-2t) | Record solver comparison | Script/output |
| Transfer function | 2/(s²+3s+2) | Re-derive | Working |
| Unit-step response | 1−2e^(-t)+e^(-2t) | Compare numerical/analytical | Plot/error |

### 7.3 Measurement/evidence classification
All results are model-based numerical output or analytical calculations, not physical measurements.

## 8. Calculations, analysis and uncertainty

### 8.1 Required calculations
With x1=y and x2=y', x'=Ax for A=[[0,1],[-2,-3]]. Its eigenvalues are −1 and −2. For y''+3y'+2y=2u(t), zero-state G(s)=2/(s²+3s+2).

### 8.2 Analysis procedure
Relate negative eigenvalue real parts to decaying trajectories. Explain why the transfer function assumes zero initial state; a nonzero initial-state response is included in the full output but not in the zero-state transfer ratio.

### 8.3 Uncertainty and error
Report numerical error relative to exact expressions; it is numerical solver error, not physical measurement uncertainty.

### 8.4 Simulation and numerical limitations
The models are linear and constant coefficient. The scripts do not represent unmodelled nonlinearities, parameter uncertainty or measured physical system behaviour.

## 9. Results, interpretation and limitations

### 9.1 Required interpretation
State whether numerical output agrees with exact solution within the recorded tolerance; connect eigenvalues/poles to response.

### 9.2 Conclusion limits
Do not claim that a physical circuit or mechanical system has been verified.

### 9.3 Physical versus simulated evidence
All results are simulated/calculated; no physical measurements.

### 9.4 Failure and anomaly handling
If execution fails, retain the error and inspect initial-state dimensions, function signature, time vector and matrix orientation. Do not edit the analytical reference to fit the computed output.

## 10. Report, assessment and self-check

### 10.1 Required report
Record model, derivation, Octave version, solver status, eigenvalues, transfer function, poles, analytical/numerical comparison, error and limitations.

### 10.2 Assessment mapping
Stage 7 will link LAB-02 to LO-01/LO-02/LO-04 and related unit/cumulative tasks. It remains practice until explicitly assessed.

### 10.3 Self-check material
A=[[0,1],[-2,-3]], characteristic polynomial r²+3r+2=(r+1)(r+2). Zero-input first state 2e^(-t)−e^(-2t). For forced system G(s)=2/[(s+1)(s+2)]; unit-step response 1−2e^(-t)+e^(-2t), starting at 0 and tending to 1.

### 10.4 Completion evidence
Both source files, Octave version, actual solver/output records, eigenvalue report, analytical derivations, plots, error values and limitations.

---

**Laboratory acceptance check:** Computational only; no physical measurement or hardware verification is claimed.