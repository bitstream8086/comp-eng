# CSC-202 — LAB-01: Reproducible Build, Test and Debug Workflow

**Template:** Approved Laboratory and Experimental-Work Template v1.0.0  
**Course:** CSC-202 — Software Construction, Testing and Maintenance  
**Version and status:** 0.1.0 / planned  
**Unit:** U01; **Sessions:** U01-S04–S10  
**Laboratory ID:** LAB-01  
**Assessment:** Ungraded Stage 6 computational practice; no Assessment ID or marks

## 1. Purpose and activity identity

### 1.1 Purpose

Use the course-authored multi-file C++17 reference project to inspect modular boundaries, configure a CMake build, compile and link separate targets, run CTest, examine Git history, reproduce a controlled logical fault, debug it, and compare static/dynamic analysis evidence. The activity provides a reproducible route through CSC-05.2–CSC-05.4 and reinforces CSC-05.1 interfaces.

### 1.2 Activity type

Software-only computational laboratory using local Linux tools and deterministic program tests. No physical apparatus, measurement, external service or third-party runtime package is involved. The reference code is a bounded teaching example, not a production library or a solution to PRJ-01.

### 1.3 Parent references

Course outcomes LO-01/LO-02; unit outcomes U01-LO-01/U01-LO-02; sessions U01-S04–S10. Ungraded Stage 6 practice only; no scored Assessment ID is created.

## 2. Objectives and outcome mapping

| Laboratory objective ID | Measurable objective | Course/unit outcome ID(s) | Evidence expected |
|---|---|---|---|
| LAB-01-OBJ-01 | Explain the separate CMake targets and trace source files through compilation and linking. | LO-01; U01-LO-01; LO-02; U01-LO-02 | Target map, configure/build log and source layout |
| LAB-01-OBJ-02 | Record a reproducible Git/build/test workflow and run the automated checks. | LO-01/LO-02; U01-LO-01/U01-LO-02 | Git history/diff, tool versions, build and CTest output |
| LAB-01-OBJ-03 | Reproduce a harmless logical failure and isolate it with a debugger and regression test. | LO-02; U01-LO-02 | Minimal input, GDB trace, correction and regression test |
| LAB-01-OBJ-04 | Compare static-analysis, sanitizer, debugger and test evidence, identifying the limits of each. | LO-01/LO-02; U01-LO-01/U01-LO-02 | Tool logs, finding classification and limitations statement |

**Coverage check:** The reference project demonstrates a library, executable and test target with separate source files. Its deterministic tests exercise selected API behaviour. The activity's debugging and analysis tasks add evidence about the workflow; none of these tools proves the program correct for all inputs.

## 3. Preparation and entry requirements

### 3.1 Required prior knowledge

CSC-101 C++17 functions, classes, headers/source files and compilation; ability to use a Linux terminal; U01-S01–S03 modularity and interfaces. Read the reference project's README before beginning.

### 3.2 Pre-laboratory preparation

Use the course-authored project at:

`degree/learning-materials/CSC-202/code/reference-project/`

Required: C++17-capable GCC or compatible compiler, CMake 3.20 or later, Git and CTest (provided with CMake). GDB is the required source-level debugging tool. Clang Static Analyzer/clang-tidy are supplementary static-analysis tools and may be used where a compatible local package is available. No external library or online download is required to build the reference project.

### 3.3 Entry check

No separate scored entry assessment. Confirm that a simple C++17 file can be compiled and that the learner can identify a header declaration, source definition and function call. Revisit CSC-101 if not.

## 4. Equipment, software and materials

| Item ID | Equipment/component/material/software | Purpose | Version/specification/range | Required or alternative | Availability/acquisition route |
|---|---|---|---|---|---|
| EQ-01 | Linux-compatible computer and terminal | Local build, Git and test commands | Existing Linux environment | Required | Existing computer |
| EQ-02 | GCC or compatible C++ compiler | Compile/link C++17 source | C++17 support; reference GCC 16.2 | Required | Linux distribution package/official compiler source |
| EQ-03 | CMake and CTest | Generate build files and run tests | CMake 3.20+; reference 4.5.1 | Required | Linux distribution package/official CMake release |
| EQ-04 | Git | Record versions and inspect history | Reference 2.56.1; use compatible distro version | Required | Linux distribution package/official Git release |
| EQ-05 | GDB | Source-level debugging | Reference 18.1; use a compatible packaged version | Required | Linux distribution package/official GNU debugger |
| EQ-06 | Clang Static Analyzer / clang-tidy | Optional C++ static analysis | Use compatible package and record actual version | Supplementary | LLVM/Clang package source |
| EQ-07 | Course reference project | Source, CMake file, tests and README | Repository revision under this course package | Required | Repository path above |

The project uses C++17 and the standard library only. Configure, build and test using:

```sh
cmake -S . -B build -DCMAKE_BUILD_TYPE=Debug -DCMAKE_EXPORT_COMPILE_COMMANDS=ON
cmake --build build --parallel
ctest --test-dir build --output-on-failure
./build/summary_cli 4 -2 8 2
```

Record the versions actually present on the learner's machine. The reference versions listed in the course §11 are snapshots checked on 2026-12-05, not a requirement to install the newest release.

## 5. Safety requirements and operating limits

### 5.1 Hazard and control record

| Hazard/source | Applicable operating limit | Control or prohibition | Stop condition | Supervision or location requirement |
|---|---|---|---|---|
| Ordinary local software execution | No physical apparatus or external-system access | Run the supplied local project and tools only | Stop if an instruction appears to require hardware connection or unknown binary execution | Ordinary self-study |

### 5.2 Programme safety constraints

- Software-only work; no electrical construction, physical measurement or hardware control.
- Use trusted local compiler/debugger packages and the supplied source.
- Do not place passwords, access tokens or private personal data in the repository or Git history.
- Do not suppress diagnostics or delete tests merely to obtain a passing result.
- A sanitizer or debugger run is a software observation, not a physical measurement.

### 5.3 Emergency and stop procedure

No physical experiment occurs. If the program behaves unexpectedly, stop execution, preserve the command and diagnostic output, and inspect the source/input. Do not attempt system-level modification or install unreviewed binaries as a workaround.

## 6. Setup and reproducible procedure

### 6.1 Setup and configuration

Copy or check out the reference-project directory into a clean working location. Record operating system, compiler, CMake, Git and GDB versions; source revision; generator; and exact commands. Inspect CMakeLists.txt before running configuration. Build output belongs in the ignored build/ directory, not in the source tree.

### 6.2 Procedure

| Step | Action and conditions | Expected observation/check | Record produced |
|---:|---|---|---|
| 1 | Inspect include/, src/, tests/ and CMakeLists.txt. | The public header, implementation, CLI, tests and build targets have distinct responsibilities. | Component/target map |
| 2 | Record compiler, CMake, Git and GDB versions and the source revision. | Another learner can identify the toolchain/configuration used. | Environment record |
| 3 | Configure into an empty build directory using the command in §4. | CMake generates the build system and compile_commands.json. | Configure log |
| 4 | Build with verbose output enabled for one run. | The library, CLI and test executable are compiled/linked as separate targets. | Build log and translation-unit map |
| 5 | Run CTest with output on failure. | The reference tests run and report their actual result. Do not assume success before observing it. | Test log |
| 6 | Run the CLI with the sample integer arguments and with a malformed argument. | The valid case prints the expected summary; invalid input follows the documented error path. | Command transcript |
| 7 | Initialise a local Git repository for a copy of the project, commit the source baseline and inspect status/log/diff. | Source files are tracked; build output is ignored; the commit contains no generated binary. | Git status/log and baseline commit |
| 8 | Create a feature branch and make one small documentation or test change. Inspect staged and unstaged diffs, commit it and merge after review. | The branch history shows a focused change and a reviewable integration. | Branch/commit/diff record |
| 9 | In a temporary copy only, introduce a harmless logical defect in the summary calculation so an existing multi-value test fails. Rebuild and reproduce the failure. | A deterministic test reveals the altered behaviour; the submitted reference copy remains unchanged. | Defect description and failing test |
| 10 | Run the temporary failure under GDB. Set a breakpoint, step through the calculation, inspect values and call stack, then correct the defect and retain the regression test. | The first divergence from expected behaviour is identified and explained. | GDB command/output and correction |
| 11 | Run Clang Static Analyzer/clang-tidy where available. In a separate compatible build, enable AddressSanitizer/UndefinedBehaviorSanitizer if supported. | Findings and tool limits are recorded. An empty report is not treated as proof of correctness. | Tool versions, commands and actual output or unavailability reason |
| 12 | Remove the build directory and perform a clean configure/build/test. Update the README/tool record and review the final diff. | The complete workflow is reproducible from the source tree, and documentation matches the final state. | Clean-build record and final review |

### 6.3 Reproducibility limits

The reference project has no third-party runtime dependency, but compiler, CMake, debugger, operating-system and generator versions can affect diagnostics and output formatting. Test results apply only to the source revision and inputs used. The controlled fault exercise must occur in a temporary copy or disposable branch and must not be committed as the final reference state.

## 7. Data collection and records

### 7.1 Data to collect

| Data ID | Quantity/output | Source (instrument/software/model) | Unit or format | Collection method/conditions | Precision or sampling requirement |
|---|---|---|---|---|---|
| DATA-01 | Toolchain versions and source revision | Local tools/Git | Version strings and commit ID | Record exact command output | Exact text |
| DATA-02 | CMake configure/build output | CMake/compiler/linker | Text log | Clean Debug build | Preserve warnings and errors |
| DATA-03 | CTest output | CTest/test executable | Test names and exit status | Run as documented | Preserve actual output |
| DATA-04 | Git history/diff | Git | Commit IDs, status and diff | Baseline plus one feature branch | Preserve commands and change scope |
| DATA-05 | Debugger trace | GDB | Commands, source locations and inspected values | Temporary controlled logical fault | Preserve the first divergent state |
| DATA-06 | Static/dynamic analysis output | Clang tools/sanitizers | Diagnostics or no-finding record | Record tool/version/options | Do not infer proof from no diagnostics |
| DATA-07 | Clean build evidence | CMake/compiler/CTest | Logs and exit status | Rebuild from empty build directory | Retain exact command and source revision |

### 7.2 Raw record

Retain complete command transcripts, compiler/CMake/Git/GDB versions, CMake configure/build logs, CTest output, Git status/log/diff, debugger output, static/dynamic analysis reports and final clean-build output. Keep raw tool output separate from interpretation. Redact no evidence silently; do not place secrets in logs in the first place.

### 7.3 Measurement/evidence classification

All results are software-generated build/test/debug/analysis records or learner calculations/inferences. No item is physically measured. A test failure is a program observation; a sanitizer report is a diagnostic; a static-analysis warning is a source-analysis result. These evidence types must not be conflated.

## 8. Calculations, analysis and uncertainty

### 8.1 Required calculations

No physical measurement calculation is required. Compare expected and actual summary values for the stated sample input. For build/test analysis, record target-to-source relationships, number of tests and their outcomes. Do not treat code coverage percentages, warning counts or a successful build as a numerical correctness guarantee.

### 8.2 Analysis procedure

Explain which files form the library, executable and test target; compare staged and committed Git changes; identify the first divergence in the controlled fault; and classify diagnostics by source: compiler, test, debugger, static analyzer or sanitizer. Link each finding to the affected contract/requirement, correction and regression evidence.

### 8.3 Uncertainty and error

Physical measurement uncertainty is not applicable. Tool outputs can vary with versions, platform, generator and compiler/runtime. Static analysis may produce false positives/negatives; sanitizers detect only certain classes of error on executed paths; tests cover only selected cases. Record exact environment and distinguish unresolved findings from confirmed defects.

### 8.4 Simulation and numerical limitations

No simulation is used. The example performs a simple integer summary; it is not a benchmark, numerical library or production service. No elapsed-time or scalability claim is required. A clean build and successful tests do not establish portability to all compilers or correctness for all inputs.

## 9. Results, interpretation and limitations

### 9.1 Required interpretation

Explain the target graph, how compilation units are linked, how CTest discovers tests, what the Git history records, how GDB localised the controlled defect, and what the selected analysis tools detected or could not establish. Compare the clean-build result with the earlier run and describe any environment-dependent difference.

### 9.2 Conclusion limits

The activity demonstrates a local C++17 build/test/debug workflow and selected checks on a small codebase. It does not establish production readiness, exhaustive test coverage, all-path correctness, security approval, cross-platform reproducibility or physical behaviour.

### 9.3 Physical versus simulated evidence

All evidence is software-generated or inferred from the source/test workflow. No simulator or physical measurement is used. Build, test, debugger and analysis outputs must be labelled as software evidence.

### 9.4 Failure and anomaly handling

If configuration or build fails, preserve the full output and identify the first relevant diagnostic. If a test fails, retain the failing input and oracle, then isolate the fault. If an analysis tool is unavailable, record the actual missing tool/version and use code review plus available compiler diagnostics; do not claim an analysis run that did not occur. If a tool reports a warning, record whether it was confirmed, unresolved or judged a false positive with a reason.

## 10. Report, assessment and self-check

### 10.1 Required report or equivalent record

Retain the component/target map, toolchain versions, source revision, configure/build/test commands and outputs, Git history/diff, controlled fault and regression test, GDB trace, static/dynamic analysis record, clean-build evidence and limitations statement.

### 10.2 Assessment mapping

Ungraded Stage 6 computational practice only; supports LO-01/LO-02 and U01-LO-01/U01-LO-02. No formal Assessment ID, marks or rubric are created. Scored assessment belongs to Stage 7.

### 10.3 Self-check material

Check that the library can be built/tested without the CLI; CMake declares targets and source dependencies; build output is excluded from Git; tests have explicit oracles; the invalid-argument route is checked; the controlled defect is isolated in a temporary copy; GDB evidence identifies the divergence; static/dynamic diagnostics are interpreted within their limits; and the final clean build matches the README. Learners self-check; AI does not grade.

### 10.4 Completion evidence

Retain DATA-01–DATA-07, the component/target map, final review note and a concise statement of the workflow's verified and unverified properties.

---

**Laboratory acceptance check:** Another learner can build the reference project from the stated source and commands, run its tests, inspect its Git/build structure, reproduce the controlled logical fault in a temporary copy, and distinguish test/debug/analysis evidence from a proof of correctness.
