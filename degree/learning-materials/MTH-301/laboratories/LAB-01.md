# MTH-301 — LAB-01: Numerical solution, error and stability of an ODE

**Template:** Approved Laboratory Specification Template v1.0.0  
**Course:** MTH-301 — Differential Equations and Dynamical Systems  
**Version and status:** 0.1.0 / developing  
**Laboratory ID:** LAB-01  
**Activity title:** Numerical solution, error and stability of a scalar ODE  
**Unit/session:** U01; U01-S08  
**Assessment linkage:** Stage 7 assessment IDs to be added. This laboratory is not scored until an assessment instrument explicitly assigns marks.

## 1. Purpose and activity identity

### 1.1 Purpose
Compare an explicit Euler approximation and an adaptive ODE solver with an analytical reference solution. Investigate how step size affects Euler stability.

### 1.2 Activity type
Virtual/computational laboratory. No physical experiment or measurement is performed.

### 1.3 Parent references
MTH-301 U01; U01-LO-02; RES-03 GNU Octave 11.3.0 ODE manual; source file degree/learning-materials/MTH-301/code/ode_scalar_euler_ode45.m.

## 2. Objectives and outcome mapping
- Derive and apply the Euler update for y'=-2y, y(0)=1.
- Explain the amplification factor and its stability condition.
- Run GNU Octave's ode45 solver and compare values with y(t)=e^(-2t).
- Report the maximum absolute numerical error on the requested output grid.
- Distinguish numerical error from model/parameter error.

| Objective | Measurable performance | Outcome | Evidence |
|---|---|---|---|
| LAB01-OBJ-01 | Derive Euler recurrence/stability bound | U01-LO-02 | Derivation |
| LAB01-OBJ-02 | Run Euler and ode45 models | U01-LO-02 | Source, version and output |
| LAB01-OBJ-03 | Compare with analytical solution | U01-LO-02 | Error table and interpretation |

## 3. Preparation and entry requirements

### 3.1 Required prior knowledge
Scalar IVP, exponential solution of y'=-2y, Euler recurrence and absolute error.

### 3.2 Pre-laboratory preparation
Read U01-S08 and RES-03. Ensure GNU Octave 11.3.0 is installed and record the output of the version command.

### 3.3 Entry check
Before execution, derive the analytical solution and Euler amplification factor. Revisit U01-S01/S03/S08 if needed. No external hardware is required.

## 4. Equipment, software and materials
- GNU Octave 11.3.0 reference environment; GNU/Linux supported.
- Source: degree/learning-materials/MTH-301/code/ode_scalar_euler_ode45.m.
- Octave core ODE and plotting functions; no external package.
- Text editor and local output capture.

## 5. Safety requirements and operating limits

### 5.1 Hazard and control record
Not applicable: computation-only work, no physical apparatus, chemicals, mains electricity or moving machinery. Run only the supplied local source file.

### 5.2 Programme safety constraints
No hardware activity. Do not present numerical output as measured physical data.

### 5.3 Emergency and stop procedure
Stop if the source differs from the published file or unexpectedly requests external access. The supplied script is local numerical computation.

## 6. Setup and reproducible procedure

### 6.1 Setup and configuration
1. Save the supplied source file in a local working directory.
2. Start GNU Octave 11.3.0 and record the version.
3. Change to the directory containing the script.
4. Run the script by its filename.

### 6.2 Procedure
1. Confirm model y'=-2y with y(0)=1 and exact solution e^(-2t).
2. Derive y(n+1)=(1-2h)y(n).
3. Derive |1-2h|<1 and hence 0<h<1 for decay of this scalar mode under explicit Euler.
4. Run Euler for h=0.25, 0.75 and 1.25, with eight steps each.
5. Run ode45 on 0≤t≤2 with the stated tolerances; compare to the analytical reference.
6. Record the numerical error table and explain the stable/unstable behaviours separately from accuracy.

### 6.3 Reproducibility limits
Solver output may vary slightly with Octave version, floating-point platform and tolerances. The script specifies relative and absolute tolerances. Output-grid points are not necessarily the solver's internal step sequence.

## 7. Data collection and records

### 7.1 Data to collect
- Octave version.
- Relative/absolute tolerance used.
- For each Euler h: final time, Euler final value, exact final value and absolute error.
- ode45 maximum absolute error on the output grid.
- Plot and any runtime/error message.

### 7.2 Raw record

| Method | Step/tolerance | Final time | Numerical value | Exact value | Absolute error |
|---|---|---:|---:|---:|---:|
| Euler | h=0.25, 8 steps | 2 | Learner record | e^(-4) | Learner calculation |
| Euler | h=0.75, 8 steps | 6 | Learner record | e^(-12) | Learner calculation |
| Euler | h=1.25, 8 steps | 10 | Learner record | e^(-20) | Learner calculation |
| ode45 | RelTol=1e-8, AbsTol=1e-10 | 0–2 | Learner record | e^(-2t) | Script maximum-error output |

### 7.3 Measurement/evidence classification
All outputs are simulated numerical computations or analytical values. None is a physical measurement.

## 8. Calculations, analysis and uncertainty

### 8.1 Required calculations
Analytical solution y=e^(-2t); Euler recurrence and amplification factor; stability interval; absolute error.

### 8.2 Analysis procedure
Explain why h=0.25 decays monotonically, h=0.75 decays with sign alternation, and h=1.25 is unstable. Compare stability separately from accuracy. Inspect solver completion and error before interpreting output.

### 8.3 Uncertainty and error
Report numerical error relative to the analytical solution. It is truncation/rounding/solver error, not physical measurement uncertainty, and it does not quantify model inadequacy.

### 8.4 Simulation and numerical limitations
The scalar test equation illustrates one stability condition only. It does not provide a universal step-size rule for every ODE or numerical method. ode45 is an adaptive method; output-grid spacing is not its internal step size.

## 9. Results, interpretation and limitations

### 9.1 Required interpretation
Explain stability/accuracy differences, tolerance role and why an analytical comparison is possible for this model.

### 9.2 Conclusion limits
Do not claim validation of a real physical system or parameter values.

### 9.3 Physical versus simulated evidence
Entirely simulated/calculated; no measured data.

### 9.4 Failure and anomaly handling
If execution fails, record the error, check function signature, time vector and options, and consult RES-03. Do not silently remove failed results.

## 10. Report, assessment and self-check

### 10.1 Required report
Record objective, model/equation, analytical derivation, Euler recurrence, software/version, tolerances, raw table, plot, error and limitations.

### 10.2 Assessment mapping
Stage 7 will link LAB-01 to MTH-301 LO-02/U01-LO-02 and corresponding unit/cumulative tasks. It remains practice until explicitly scored.

### 10.3 Self-check material
Euler stability requires 0<h<1. Amplification factors: h=0.25 gives 0.5; h=0.75 gives −0.5; h=1.25 gives −1.5. For h=0.25, four steps to t=1 are 1, 0.5, 0.25, 0.125, 0.0625; exact e^(-2)≈0.1353. Use the script for additional comparisons.

### 10.4 Completion evidence
Source file; actual Octave version/output; tolerance; Euler table; solver error; plot and written interpretation.

---

**Laboratory acceptance check:** Computational only; no physical measurements or real-world model validation are claimed.