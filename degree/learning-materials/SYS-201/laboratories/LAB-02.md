# SYS-201 — LAB-02: C Compilation, Linking, Object Files and ABI Inspection

**Template:** Approved Laboratory and Experimental-Work Template v1.0.0  
**Course:** SYS-201 — Systems Programming and the Machine Interface  
**Version and status:** 0.1.0 / planned  
**Unit:** U01; **Sessions:** U01-S09–S12  
**Laboratory ID:** LAB-02  
**Assessment:** Ungraded Stage 6 computational practice; no Assessment ID or marks

## 1. Purpose and activity identity

### 1.1 Purpose

Follow a small multi-file C program through preprocessing, compilation, assembly, object generation and linking. Inspect the resulting object metadata, symbol table and target assembly, then connect a C function call with the host's ABI.

### 1.2 Activity type

Software-only compiler/build and object-file inspection. All commands operate on the supplied course source files and produce local outputs in the dedicated working directory. No physical processor, executable outside the learner's own exercise or privileged process is modified.

### 1.3 Parent references

Course outcomes LO-01/LO-02; unit outcomes U01-LO-01/U01-LO-02; sessions U01-S09–S12. Ungraded Stage 6 practice only; no scored Assessment ID exists.

## 2. Objectives and outcome mapping

| Laboratory objective ID | Measurable objective | Course/unit outcome ID(s) | Evidence expected |
|---|---|---|---|
| LAB-02-OBJ-01 | Produce and distinguish preprocessed, assembly, object and linked outputs. | LO-01/LO-02; U01-LO-01/U01-LO-02 | Compiler command/output inventory |
| LAB-02-OBJ-02 | Build and link a multi-file C program using declarations and definitions. | LO-01/LO-02; U01-LO-01/U01-LO-02 | Header/source structure and successful build |
| LAB-02-OBJ-03 | Inspect sections, symbols, relocations and generated instructions. | LO-01/LO-02; U01-LO-01/U01-LO-02 | readelf/nm/objdump records |
| LAB-02-OBJ-04 | Explain the ABI and calling-convention observations as target-specific. | LO-01; U01-LO-01 | Function-call interpretation and evidence limits |

**Coverage check:** C language rules are separated from target-specific ELF, assembly, linker and ABI observations. No fixed instruction sequence is prescribed.

## 3. Preparation and entry requirements

### 3.1 Required prior knowledge

U01-S01–S12: C function declarations/definitions, headers, translation units, compiler stages, linker symbols and introductory ABI concepts; CPE-201 machine/instruction/register context.

### 3.2 Pre-laboratory preparation

Use:

- `degree/learning-materials/SYS-201/code/modules/main.c`
- `degree/learning-materials/SYS-201/code/modules/stats.c`
- `degree/learning-materials/SYS-201/code/modules/stats.h`

Use GCC or a compatible C17 compiler, GNU Binutils (or compatible ELF inspection tools) and a Linux environment. Record compiler version/target and tool versions.

### 3.3 Entry check

No separate scored entry assessment. Explain the roles of a header, source file, object file and executable. Identify a function declaration and its definition.

## 4. Equipment, software and materials

| Item ID | Equipment/component/material/software | Purpose | Version/specification/range | Required or alternative | Availability/acquisition route |
|---|---|---|---|---|---|
| EQ-01 | Linux-compatible computer | Run compiler and inspect files | Existing Linux desktop | Required | Existing computer |
| EQ-02 | GCC or compatible C17 compiler | Preprocess/compile/link | C17 mode; record actual version and target | Required | Linux distribution or official GCC |
| EQ-03 | GNU Binutils or compatible ELF tools | Inspect object and executable | nm, readelf, objdump | Required | Linux distribution or official GNU project |
| EQ-04 | Course multi-file example | Separate compilation and symbol inspection | C17 source/header trio | Required | Course repository path above |
| EQ-05 | GDB | Optional ABI/source cross-check | Distribution-supported version | Supplementary | Linux distribution/GNU project |

No physical equipment, paid tool or remote build service is required.

## 5. Safety requirements and operating limits

### 5.1 Hazard and control record

| Hazard/source | Applicable operating limit | Control or prohibition | Stop condition | Supervision or location requirement |
|---|---|---|---|---|
| Build/inspection commands | Operate only on the course source and generated output in the exercise folder | Do not overwrite system binaries or inspect unrelated processes/files | Stop if a command requires elevated privilege or targets an external path | Ordinary computer study |

### 5.2 Programme safety constraints

- Use only the supplied course files and the dedicated output directory.
- Do not run a linker manually with privileged paths or replace system executables.
- Do not use elevated permissions or install unverified compiler plug-ins.
- Assembly/object inspection is read-only and target-specific.

### 5.3 Emergency and stop procedure

No physical experiment occurs. If a command targets an unexpected path or attempts to overwrite an unrelated file, do not run it. Return to the supplied command and verify the current working directory and output names.

## 6. Setup and reproducible procedure

### 6.1 Setup and configuration

Record:

- `gcc --version`
- `gcc -dumpmachine`
- `as --version`
- `ld --version`
- `objdump --version`
- `readelf --version`

Compile using C17 mode, strict warnings and debug information. The exact output architecture and ABI depend on the installed toolchain.

### 6.2 Procedure

| Step | Action and conditions | Expected observation/check | Record produced |
|---:|---|---|---|
| 1 | Run the compiler preprocessor on stats.c using -E and retain the result locally. | Header declarations and macros are expanded into the translation unit. | Preprocessed output |
| 2 | Compile stats.c using -S. | Compiler emits target-specific assembly text. | Assembly output |
| 3 | Compile stats.c using -c. | An object file is produced without a final executable link. | Object file |
| 4 | Compile main.c and stats.c separately with the modules include path. | Each translation unit produces its own object file. | Two object files and exact commands |
| 5 | Link both objects with the compiler driver. | The executable resolves the stats_sum_i32 symbol and runs with the expected count/sum. | Link command and program output |
| 6 | Use nm on stats.o and main.o. | The defining object and referencing object show the relevant symbol roles. | Symbol table extract |
| 7 | Use readelf -h -S -s on stats.o. | ELF header, sections and symbol table are visible for this host target. | Object metadata |
| 8 | Use objdump -d on stats.o. | Target instruction code can be inspected; instruction names depend on the host. | Disassembly extract |
| 9 | Compare a debug-friendly build with an optimised build of the same sources. | Assembly/object differences may occur while defined program output remains the same. | Option/assembly comparison |
| 10 | Explain how the observed function call follows the host ABI. | Argument/return and preserved-state conventions are labelled as target-specific. | ABI interpretation note |

### 6.3 Reproducibility limits

Compiler, assembler, linker, target, ABI, optimisation settings and object format affect the outputs. Do not compare exact addresses or instructions across different toolchains as if they were language requirements. The exercise's executable should be built locally from the supplied source; no prebuilt binary is treated as authoritative.

## 7. Data collection and records

### 7.1 Data to collect

| Data ID | Quantity/output | Source (instrument/software/model) | Unit or format | Collection method/conditions | Precision or sampling requirement |
|---|---|---|---|---|---|
| DATA-01 | Tool versions and target | GCC/Binutils | Version/target strings | Record before build | Exact text |
| DATA-02 | Preprocessed source | GCC -E | Text file | stats.c | Preserve generated output |
| DATA-03 | Assembly output | GCC -S | Target assembly text | stats.c | Preserve compiler options |
| DATA-04 | Object and executable metadata | readelf | ELF header/sections/symbols | stats.o/main.o | Record target-specific fields |
| DATA-05 | Symbols/disassembly | nm/objdump | Symbol table/instructions | Object files | Identify relevant symbol and code |
| DATA-06 | Link/run output | GCC/linker/runtime | Command, status and text | Two translation units | Exact command/output |

### 7.2 Raw record

Retain the three source files, exact compiler target/options, preprocessor output, assembly output, object files if available, link command, nm/readelf/objdump excerpts and program output. Keep the generated files distinct from original source.

### 7.3 Measurement/evidence classification

All outputs are build-tool and object-file observations. The expected sum is calculated independently and compared with program output. ABI interpretation is an inference from target documentation and generated code. No hardware measurement occurs.

## 8. Calculations, analysis and uncertainty

### 8.1 Required calculations

Calculate 14 + (-2) + 31 + 7 = 50. Identify which object defines stats_sum_i32 and which object references it. Explain the relationship among a C declaration, external symbol, relocation and final link resolution.

### 8.2 Analysis procedure

Explain which phase produced each file and what it contains. Interpret the symbol's defined/undefined status, identify executable/object sections and describe the assembly only to the level justified by the target. Relate a C function call to ABI argument, return and register/stack conventions.

### 8.3 Uncertainty and error

No physical uncertainty is estimated. Results vary with compiler release, target triple, ABI, linker, optimisation and distribution tool versions. Optimised code may inline or remove operations, and a source variable may not have a stable memory location.

### 8.4 Simulation and numerical limitations

This is a software toolchain inspection, not a simulation of a universal processor. ELF and GNU Binutils details are platform-specific. A disassembly does not reveal every runtime behaviour and cannot prove correctness.

## 9. Results, interpretation and limitations

### 9.1 Required interpretation

Explain the progression from preprocessed C through assembly and object code to the linked executable. Identify header/source responsibilities, symbol resolution and one target-specific calling-convention observation.

### 9.2 Conclusion limits

The activity demonstrates one build pipeline and one host ABI. It does not claim that all C compilers use GCC, all systems use ELF, or all processors use the observed register/stack convention.

### 9.3 Physical versus simulated evidence

All records are compiler/linker/inspection-tool outputs and learner analysis. No hardware timing or physical processor behaviour is measured.

### 9.4 Failure and anomaly handling

For compilation errors, inspect the diagnostic and source file. For link errors, verify that both objects are included and declarations match definitions. For missing symbols, inspect the correct object with nm. For unexpected instruction output, verify the target and options before interpretation. Do not repair a host toolchain by changing system directories or using elevated permissions.

## 10. Report, assessment and self-check

### 10.1 Required report or equivalent record

Retain the tool/version list, exact commands, preprocessed and assembly outputs, two object-file build records, symbol/ELF inspection, disassembly extract, successful program output and ABI-specific interpretation.

### 10.2 Assessment mapping

Ungraded Stage 6 practice only; supports LO-01/LO-02 and U01-LO-01/U01-LO-02. No marks or Assessment ID are created. Scored assessment belongs to Stage 7.

### 10.3 Self-check material

Check that each translation unit compiles independently, the link includes both object files, the output matches the calculated sum, the symbol definition/reference is correctly identified and assembly claims are target-qualified. Learners self-check; AI does not grade.

### 10.4 Completion evidence

Retain DATA-01–DATA-06, source files, build commands, inspection output and a short distinction among ISO C, ELF and host ABI behaviour.

---

**Laboratory acceptance check:** Another learner can compile the two source files separately, link and run the program, inspect the resulting symbols/object code and describe the host ABI without physical hardware.
