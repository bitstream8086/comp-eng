# SYS-201 — LAB-01: C Objects, Pointers and Dynamic Memory

**Template:** Approved Laboratory and Experimental-Work Template v1.0.0  
**Course:** SYS-201 — Systems Programming and the Machine Interface  
**Version and status:** 0.1.0 / planned  
**Unit:** U01; **Sessions:** U01-S02–S08  
**Laboratory ID:** LAB-01  
**Assessment:** Ungraded Stage 6 computational practice; no Assessment ID or marks

## 1. Purpose and activity identity

### 1.1 Purpose

Study C objects, pointer/array relationships, structure representation, alignment, dynamic allocation and object lifetime using small C17 programs. Compare language-level guarantees with target-specific observations from the Linux host.

### 1.2 Activity type

Software-only C programming and runtime inspection. The programs use ordinary user-space memory and local console output. No physical device, hardware measurement, network access, external file or privileged operation is involved.

### 1.3 Parent references

Course outcomes LO-01/LO-02; unit outcomes U01-LO-01/U01-LO-02; sessions U01-S02–S08. Ungraded Stage 6 practice only; no scored Assessment ID exists.

## 2. Objectives and outcome mapping

| Laboratory objective ID | Measurable objective | Course/unit outcome ID(s) | Evidence expected |
|---|---|---|---|
| LAB-01-OBJ-01 | Distinguish C objects, sizes, arrays and pointer values. | LO-01; U01-LO-01 | Type/size report and bounded pointer trace |
| LAB-01-OBJ-02 | Inspect structure layout, member offsets and alignment on the current target. | LO-01/LO-02; U01-LO-01/U01-LO-02 | sizeof/_Alignof/offsetof record and interpretation |
| LAB-01-OBJ-03 | Allocate, initialise, use and release dynamic storage with explicit ownership. | LO-01/LO-02; U01-LO-01/U01-LO-02 | Safe source code, execution output and ownership trace |
| LAB-01-OBJ-04 | Use compiler warnings and sanitizers and state their detection limits. | LO-02; U01-LO-02 | Compiler commands/output and evidence-limit note |

**Coverage check:** All programs use defined C17 operations on bounded input. Structure offsets and printed addresses are observations of the selected compiler/ABI/host, not universal C rules.

## 3. Preparation and entry requirements

### 3.1 Required prior knowledge

CPE-201 binary/hexadecimal values, machine addresses and stored-program concepts; U01-S01–S08 C objects/types, pointer validity, arrays, structures, allocation and lifetime.

### 3.2 Pre-laboratory preparation

Use the course files:

- `degree/learning-materials/SYS-201/code/memory/objects_layout.c`
- `degree/learning-materials/SYS-201/code/memory/array_walk.c`
- `degree/learning-materials/SYS-201/code/memory/owned_buffer.c`

Compile in C17 mode with strict warnings. Record the compiler version, target and options. All programs are intended for a dedicated course working directory and use no external input files.

### 3.3 Entry check

No separate scored entry assessment. Explain the distinction between an array and a pointer; identify a valid and one-past pointer for a four-element array; state the purpose of malloc and free; and identify which function owns an allocated object.

## 4. Equipment, software and materials

| Item ID | Equipment/component/material/software | Purpose | Version/specification/range | Required or alternative | Availability/acquisition route |
|---|---|---|---|---|---|
| EQ-01 | Linux-compatible computer | Compile and run user-space C examples | Existing Linux desktop | Required | Existing computer |
| EQ-02 | GCC or compatible C17 compiler | Compile with warnings and sanitizers | C17 mode; record actual version/target | Required | Distribution package or official GCC project |
| EQ-03 | AddressSanitizer/UndefinedBehaviorSanitizer | Instrument the correct bounded program | Compiler/runtime-supported target | Required where supported | Compiler toolchain |
| EQ-04 | Course C source files | Reproducible object/pointer/allocation examples | C17 source | Required | Course repository paths above |

No external board, measuring instrument, physical memory module or paid service is used.

## 5. Safety requirements and operating limits

### 5.1 Hazard and control record

| Hazard/source | Applicable operating limit | Control or prohibition | Stop condition | Supervision or location requirement |
|---|---|---|---|---|
| Local program allocation/diagnostics | Small bounded arrays and one short-lived process | Run only the supplied examples in the user's ordinary account; do not use sudo or system data | Stop if code requests access outside the working folder or requires privileged access | Ordinary supervised or independent computer study; no physical lab |

### 5.2 Programme safety constraints

- All work occurs in ordinary user space and uses only the supplied source.
- The main examples do not intentionally dereference invalid pointers, access outside arrays, use freed storage or rely on undefined behaviour.
- Do not translate an invalid pointer example from the explanatory notes into a running test.
- Do not run with elevated privileges or against unrelated processes/files.

### 5.3 Emergency and stop procedure

No physical experiment occurs. If a program behaves unexpectedly, terminate that program normally, preserve the source and compiler output, and inspect the error. Do not attempt to reproduce the problem by accessing system memory or external files.

## 6. Setup and reproducible procedure

### 6.1 Setup and configuration

Create a dedicated folder for the exercise. Record `gcc --version` and `gcc -dumpmachine`. Compile each source separately using:

```sh
gcc -std=c17 -Wall -Wextra -Wpedantic -g -O0 memory/objects_layout.c -o objects_layout
gcc -std=c17 -Wall -Wextra -Wpedantic -g -O0 memory/array_walk.c -o array_walk
gcc -std=c17 -Wall -Wextra -Wpedantic -g -O0 memory/owned_buffer.c -o owned_buffer
```

If using another C17 compiler, record the equivalent language and warning options.

### 6.2 Procedure

| Step | Action and conditions | Expected observation/check | Record produced |
|---:|---|---|---|
| 1 | Compile and run objects_layout.c. | The program reports sizes, alignment, member offsets and object-representation bytes for this host. | Target layout report |
| 2 | Compare sizeof(struct Record) with the sum of member sizes. | Any extra space is explained as target/compiler padding; no universal offsets are asserted. | Padding explanation |
| 3 | Run array_walk.c. | Four elements are visited within the array bounds and the sum is 24. | Index/pointer trace |
| 4 | Compare the output address of element 0 and element 1. | Pointer arithmetic advances by one int element, not one raw byte. | Pointer-address observation |
| 5 | Inspect the source and ownership flow in owned_buffer.c. | It checks size arithmetic and allocation, uses the allocation and releases it on the successful path. | Allocation/lifetime table |
| 6 | Compile owned_buffer.c with strict warnings and run it. | Eight values are initialised and the sum is 36. | Actual execution output |
| 7 | Compile owned_buffer.c with ASan/UBSan using the commands in the code README. | The correct bounded example completes; the instrumentation setup is recorded. | Sanitizer build/run record |
| 8 | Review the language rules for one-past pointers, object lifetime and invalid dereference without executing invalid code. | The learner can identify which operations are prohibited by C semantics. | Defined/undefined classification |
| 9 | Review each return/error path in the allocation example. | Successful allocation is released; failed allocation is not dereferenced. | Ownership audit |
| 10 | Write a conclusion separating C guarantees from host observations and tool results. | The report does not generalise the target layout or claim a clean sanitizer run proves correctness. | Evidence-limit note |

### 6.3 Reproducibility limits

Structure padding, sizes, pointer values and alignment depend on the host compiler/ABI/architecture. The same source can produce different legitimate layout output on another target. Sanitizer availability depends on the toolchain/runtime and only checks selected classes of faults on executed paths.

## 7. Data collection and records

### 7.1 Data to collect

| Data ID | Quantity/output | Source (instrument/software/model) | Unit or format | Collection method/conditions | Precision or sampling requirement |
|---|---|---|---|---|---|
| DATA-01 | Compiler version and target | GCC/compatible compiler | Version and target string | Record before compiling | Exact text |
| DATA-02 | sizeof and _Alignof output | Program/compiler | C bytes | Run objects_layout.c | Exact output |
| DATA-03 | Member offsets | offsetof and compiler | C bytes from object start | Run objects_layout.c | Exact output |
| DATA-04 | Pointer/array trace | Program/compiler | Indices and displayed addresses | Run array_walk.c | Record target-specific values |
| DATA-05 | Allocation and program output | Program | Element count/sum | Run owned_buffer.c | Exact output |
| DATA-06 | Warning/sanitizer output | Compiler/runtime | Diagnostic text/status | Build and run the correct program | Record tool/version/options |

### 7.2 Raw record

Retain all three source files, compiler version and target, exact build commands, unmodified program output, sanitizer command/output, and the language-rule interpretation. Keep target observations separate from portable-C explanations.

### 7.3 Measurement/evidence classification

The programs produce computational observations. Size and offset values are host/compiler outputs; the expected sum is a hand-calculated result checked against program output; ownership/lifetime explanations are analytical evidence. No physical measurement occurs.

## 8. Calculations, analysis and uncertainty

### 8.1 Required calculations

For an array, calculate element count as sizeof(array)/sizeof(array[0]) while the expression still refers to the actual array object. For array_walk.c, calculate 3 + 5 + 7 + 9 = 24. For owned_buffer.c, calculate 1 + 2 + ... + 8 = 36. Compare the observed structure size with the sum of member sizes and use offsetof/_Alignof to explain the difference.

### 8.2 Analysis procedure

Identify each C object, its type, storage duration and lifetime; trace pointer arithmetic within array bounds; identify array-to-pointer conversion where it applies; and describe allocation ownership. Compare observed padding with the target alignment requirements without asserting that another compiler must give the same output.

### 8.3 Uncertainty and error

No physical measurement uncertainty is estimated. The main variability is implementation-specific layout, compiler options, target ABI and diagnostic-tool support. A clean run covers only the executed test path and the capabilities of the selected instrumentation.

### 8.4 Simulation and numerical limitations

No processor or memory hardware is modelled or measured. The compiler's host output is a software observation. Sanitizers do not prove the program correct, and no conclusion about all inputs follows from one sample execution.

## 9. Results, interpretation and limitations

### 9.1 Required interpretation

Explain why arrays and pointers differ, how pointer arithmetic uses element size, how structure padding/alignment appears on the selected target, how dynamic allocation lifetime is controlled, and what the sanitizer run establishes and cannot establish.

### 9.2 Conclusion limits

The activity demonstrates selected C17 object and memory semantics on one host toolchain. It does not establish universal structure layouts, pointer widths, stack/heap addresses, physical RAM behaviour or complete memory safety.

### 9.3 Physical versus simulated evidence

All results are software execution/compiler observations. No physical object layout, memory latency or hardware property is measured.

### 9.4 Failure and anomaly handling

If compilation fails, inspect diagnostics, include paths and C17 mode. If a sanitizer runtime is unavailable, record the exact failure and use strict warnings plus a supported alternative toolchain; do not claim sanitizer evidence. If output differs, check the exact source, compiler target and command before drawing a conclusion.

## 10. Report, assessment and self-check

### 10.1 Required report or equivalent record

Retain compiler/target information, sizeof/_Alignof/offsetof output, bounded pointer trace, allocation ownership diagram, expected-versus-observed arithmetic, warning/sanitizer record and explicit portability limits.

### 10.2 Assessment mapping

Ungraded Stage 6 practice only; supports LO-01/LO-02 and U01-LO-01/U01-LO-02. No marks or Assessment ID are created. Scored assessment belongs to Stage 7.

### 10.3 Self-check material

Verify that the array length is calculated before decay to a pointer, every dereference is within bounds, structure layout conclusions are target-qualified, allocation failure is checked, and the dynamic object is released exactly once. Learners self-check; AI does not grade.

### 10.4 Completion evidence

Retain DATA-01–DATA-06, source/build commands, program outputs, the allocation/lifetime audit and a paragraph distinguishing language guarantees from implementation observations.

---

**Laboratory acceptance check:** Another learner can compile and run the three C17 examples, reproduce the bounded pointer/allocation observations and explain layout variability without physical hardware or undefined-behaviour execution.
