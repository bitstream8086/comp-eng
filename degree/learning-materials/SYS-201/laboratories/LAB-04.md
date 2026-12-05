# SYS-201 — LAB-04: Debugging, Sanitizers, Memory Diagnostics and Syscall Tracing

**Template:** Approved Laboratory and Experimental-Work Template v1.0.0  
**Course:** SYS-201 — Systems Programming and the Machine Interface  
**Version and status:** 0.1.0 / planned  
**Unit:** U01; **Sessions:** U01-S18–S22  
**Laboratory ID:** LAB-04  
**Assessment:** Ungraded Stage 6 computational practice; no Assessment ID or marks

## 1. Purpose and activity identity

### 1.1 Purpose

Use GDB to isolate a safe logic defect; compile a correct bounded program with sanitizers; use Valgrind Memcheck to compare correct allocation release with one bounded leak-only demonstration; and use strace to inspect system calls made by the learner's own course program.

### 1.2 Activity type

Software-only debugging and diagnostic-tool practice. The programs are small, local and run with an ordinary user account. No exploit, kernel code, privileged operation, other-user process, system-file modification or physical measurement is involved.

### 1.3 Parent references

Course outcomes LO-01/LO-02; unit outcomes U01-LO-01/U01-LO-02; sessions U01-S18–S22. Ungraded Stage 6 practice only; no scored Assessment ID exists.

## 2. Objectives and outcome mapping

| Laboratory objective ID | Measurable objective | Course/unit outcome ID(s) | Evidence expected |
|---|---|---|---|
| LAB-04-OBJ-01 | Use GDB to locate and correct a bounded logic defect. | LO-01/LO-02; U01-LO-01/U01-LO-02 | Breakpoint/step/local-variable/backtrace record |
| LAB-04-OBJ-02 | Use warning and sanitizer builds on a correct bounded program. | LO-01/LO-02; U01-LO-01/U01-LO-02 | Build options and actual diagnostics/output |
| LAB-04-OBJ-03 | Interpret Valgrind Memcheck output for a correct program and a controlled leak-only demonstration. | LO-01/LO-02; U01-LO-01/U01-LO-02 | Leak category and allocation record |
| LAB-04-OBJ-04 | Trace selected syscalls from a local course program and relate the trace to C interfaces. | LO-01/LO-02; U01-LO-01/U01-LO-02 | strace record and interface explanation |

**Coverage check:** The GDB fixture contains a logic defect but no invalid memory access. The leak fixture allocates one small block and intentionally omits one free; it exits normally. Sanitizer runs use the correct bounded allocation program. strace is limited to the learner's own exercise process.

## 3. Preparation and entry requirements

### 3.1 Required prior knowledge

U01-S18–S22 GDB, warnings, ASan/UBSan, Valgrind/Memcheck, system-call tracing and layered fault isolation.

### 3.2 Pre-laboratory preparation

Use:

- `degree/learning-materials/SYS-201/code/debug/debug_fixture.c`
- `degree/learning-materials/SYS-201/code/debug/bounded_leak_demo.c`
- `degree/learning-materials/SYS-201/code/memory/owned_buffer.c`
- `degree/learning-materials/SYS-201/code/process/fd_copy.c`

Record GCC, GDB, Valgrind and strace versions where installed. Valgrind availability depends on Linux architecture/distribution support. The supported alternative for an unavailable tool is a documented warning/sanitizer/GDB route, without claiming an unavailable Memcheck result.

### 3.3 Entry check

No separate scored entry assessment. Explain the difference between a compiler warning, a runtime sanitizer finding, a debugger observation, a Memcheck report and a syscall trace.

## 4. Equipment, software and materials

| Item ID | Equipment/component/material/software | Purpose | Version/specification/range | Required or alternative | Availability/acquisition route |
|---|---|---|---|---|---|
| EQ-01 | Linux computer and ordinary user account | Run bounded examples | Existing desktop environment | Required | Existing computer |
| EQ-02 | GCC or compatible compiler | Warning and sanitizer builds | C17; record version/target | Required | Distribution or official GCC |
| EQ-03 | GDB | Source debugging | Distribution-supported version | Required | Distribution/GNU project |
| EQ-04 | Valgrind Memcheck | Memory diagnostic | Reference 3.28.0; compatible supported version | Required where architecture supports it | Distribution or official Valgrind project |
| EQ-05 | strace | Syscall tracing | Distribution-supported version | Required where installed | Linux distribution |
| EQ-06 | Course source files | Controlled debug/diagnostic targets | Supplied C17/POSIX code | Required | Course repository paths above |

No physical apparatus, external process, network service or paid software is required.

## 5. Safety requirements and operating limits

### 5.1 Hazard and control record

| Hazard/source | Applicable operating limit | Control or prohibition | Stop condition | Supervision or location requirement |
|---|---|---|---|---|
| Diagnostic/debug tools | Only the supplied bounded course processes | Ordinary user account; no sudo; no process attach to others; no unrelated files | Stop if a tool requests elevated access or targets an unrelated process/path | Ordinary computer study |

### 5.2 Programme safety constraints

- GDB is used only on debug_fixture or another supplied course executable.
- The GDB fixture's logic defect does not access memory outside the array.
- Sanitizers run on owned_buffer.c, which uses valid bounded accesses and frees its allocation.
- bounded_leak_demo.c intentionally omits one free for one small allocation; it is a disposable teaching example, not a recommended programming pattern.
- strace is used only on the learner's own fd_copy process and local fixture.
- Never run the examples with elevated privileges or attach to another person's process.

### 5.3 Emergency and stop procedure

No physical experiment occurs. Stop the run if a tool targets an unrelated process, requires sudo or accesses an unexpected path. Preserve the command, program output and diagnostic record; do not attempt to create additional faults to intensify the result.

## 6. Setup and reproducible procedure

### 6.1 Setup and configuration

Use a fresh directory for the exercise. Record tool versions. Compile:

```sh
gcc -std=c17 -g -O0 -Wall -Wextra -Wpedantic debug/debug_fixture.c -o debug_fixture
gcc -std=c17 -g -O0 -Wall -Wextra -Wpedantic memory/owned_buffer.c -o owned_buffer
gcc -std=c17 -g -O1 -Wall -Wextra -Wpedantic -fsanitize=address,undefined -fno-omit-frame-pointer memory/owned_buffer.c -o owned_buffer_san
gcc -std=c17 -g -O0 debug/bounded_leak_demo.c -o bounded_leak_demo
```

Compile fd_copy.c as in LAB-03 and prepare the same local input.txt fixture. If Valgrind or strace is unavailable, record that fact and use the supported alternative evidence path.

### 6.2 Procedure

| Step | Action and conditions | Expected observation/check | Record produced |
|---:|---|---|---|
| 1 | Start GDB on debug_fixture and set a breakpoint in main. | The debugger stops at the selected source location. | GDB command/stop record |
| 2 | Step into maximum_value and inspect values/indices. | The logic defect is isolated: initialisation skips the first array element. | Before-fix state trace |
| 3 | Make the correction in a working copy, recompile and repeat the bounded test. | The maximum value is now 91 and the array remains within bounds. | After-fix trace |
| 4 | Run the ordinary owned_buffer executable. | Program reports eight values and sum 36. | Baseline output |
| 5 | Run owned_buffer_san built with ASan/UBSan. | The correct bounded program completes under the selected instrumentation. | Sanitizer build/run evidence |
| 6 | Run owned_buffer under Valgrind Memcheck if supported. | A correct-path run should release the allocated object; record the actual report. | Memcheck baseline |
| 7 | Run bounded_leak_demo under Memcheck. | The tool should identify the deliberately unreleased small allocation, subject to target/tool support. | Leak category/allocation trace |
| 8 | Inspect Memcheck's categories and allocation stack. | Distinguish definitely lost, indirectly lost, possibly lost and still reachable. | Interpretation record |
| 9 | Run fd_copy under strace in the exercise folder. | Selected openat/read/write/close calls correspond to the local input/output operations. | Syscall trace excerpt |
| 10 | Write a layered diagnosis explaining what each tool observes and what it cannot establish. | No single diagnostic is represented as proof of total correctness. | Integrated evidence-limit report |

### 6.3 Reproducibility limits

Tool diagnostics differ by compiler/runtime version, target architecture, operating-system release, optimisation options and executed path. A sanitizer-clean run does not prove all inputs correct. Valgrind may not support every processor/OS combination. Syscall sequences vary with library and kernel implementations.

## 7. Data collection and records

### 7.1 Data to collect

| Data ID | Quantity/output | Source (instrument/software/model) | Unit or format | Collection method/conditions | Precision or sampling requirement |
|---|---|---|---|---|---|
| DATA-01 | Tool versions/build options | GCC/GDB/Valgrind/strace | Version/command text | Before run | Exact text |
| DATA-02 | GDB state and stack | GDB | Breakpoint, values, backtrace | debug_fixture | Preserve relevant output |
| DATA-03 | Program before/after output | C executable | Values/status | Fixed source/input | Exact output |
| DATA-04 | Sanitizer report | ASan/UBSan | Diagnostic/status | owned_buffer_san | Record clean/failure state accurately |
| DATA-05 | Memcheck summary | Valgrind | Leak categories/bytes | Correct program and bounded leak fixture | Preserve full relevant summary |
| DATA-06 | System-call trace | strace | Call names/arguments/returns | Own fd_copy program | Preserve selected calls only |

### 7.2 Raw record

Retain source revision, tool versions, exact build/run commands, GDB transcript excerpt, before/after logic output, sanitizer result, Memcheck summary and strace excerpt. Do not invent missing tool output.

### 7.3 Measurement/evidence classification

All records are software tool outputs and learner analyses. The GDB record is an observation of one execution; sanitizer/Memcheck/strace output is diagnostic evidence for selected program paths. No physical measurement occurs.

## 8. Calculations, analysis and uncertainty

### 8.1 Required calculations

The maximum of {91, 4, 12, 7, 23} is 91. The correct allocation program contains eight integers and sums to 36. The leak-only program requests four int elements; calculate the requested byte count using sizeof(int) on the current target rather than assuming a fixed size.

### 8.2 Analysis procedure

Explain why the debug fixture's initial element choice causes a logical error; how GDB exposes the divergence; what the sanitizer build instruments; what Memcheck's leak category means; and how traced file operations correspond to the source-level interface.

### 8.3 Uncertainty and error

No physical uncertainty is estimated. Debugger and diagnostic output depend on tool/runtime support and executed paths. Leak categories are not equivalent to proof of a harmful runtime condition; the course's small leak is a deliberately controlled resource-management defect.

### 8.4 Simulation and numerical limitations

The programs are actual bounded user-space executions on the current machine, but diagnostic tools provide partial evidence. They do not prove program correctness, security, absence of every memory defect or portability to all systems.

## 9. Results, interpretation and limitations

### 9.1 Required interpretation

Separate logic debugging, compiler diagnostics, dynamic sanitization, leak analysis and kernel-interface tracing. For each tool, state the target, observation, relevant input and limitation. Explain why debugging only the tested branch does not prove all-case correctness.

### 9.2 Conclusion limits

The activity demonstrates a small selection of diagnostic methods on a specific Linux host. It does not teach exploit development, kernel tracing of other processes, system administration, performance profiling of a production service or security certification.

### 9.3 Physical versus simulated evidence

All results are actual software-tool outputs from the course processes. No hardware simulation or physical measurement occurs.

### 9.4 Failure and anomaly handling

If GDB symbols are unavailable, rebuild with -g and a low optimisation level. If sanitizers fail to link/start, record the compiler/runtime limitation. If Valgrind is unsupported on the host, do not substitute a fabricated report; retain the warning/sanitizer route. If strace is missing, record it and use the source-level interface trace. Never run as root to force unsupported tooling.

## 10. Report, assessment and self-check

### 10.1 Required report or equivalent record

Retain tool versions, commands, GDB before/after values, corrected output, sanitizer record, Memcheck results for both programs, syscall trace excerpt and an explanation of evidence limits.

### 10.2 Assessment mapping

Ungraded Stage 6 practice only; supports LO-01/LO-02 and U01-LO-01/U01-LO-02. No marks or Assessment ID are created. Scored assessment belongs to Stage 7.

### 10.3 Self-check material

Confirm the logic fix includes the first array element, the corrected result is 91, the valid allocation program frees its block, the leak fixture is clearly labelled and isolated, and the traced file operations belong only to the learner's process. Learners self-check; AI does not grade.

### 10.4 Completion evidence

Retain DATA-01–DATA-06 and a layered diagnosis table connecting symptom, relevant tool, observation, correction and evidence limitation.

---

**Laboratory acceptance check:** Another learner can reproduce the debugger, sanitizer, Memcheck and syscall-tracing exercises in a fresh local folder without privileged access, invalid memory access or unrelated process/file inspection.
