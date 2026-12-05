# CPE-201 — LAB-01: RISC-V Instruction Execution and Processor Datapaths

**Template:** Approved Laboratory and Experimental-Work Template v1.0.0  
**Course:** CPE-201 — Computer Organisation and Architecture  
**Version and status:** 0.1.0 / planned  
**Unit:** U01; **Sessions:** U01-S03–S13  
**Laboratory ID:** LAB-01  
**Assessment:** Ungraded Stage 6 computational practice; no Assessment ID or marks

## 1. Purpose and activity identity

### 1.1 Purpose

Use Ripes to explore how RV32I assembly is translated into instruction encodings and how instructions move through register, ALU, memory and control components in single-cycle and multi-cycle/pipelined processor models. Inspect a program's architectural state, datapath signals, instruction sequence and pipeline stages.

### 1.2 Activity type

Software-only processor simulation. The supplied RV32I assembly files are executed in Ripes models; no physical processor, circuit, peripheral, development board or electronic instrument is connected. The work is simulation/model inspection, not a hardware measurement or a production CPU implementation.

### 1.3 Parent references

Course outcomes LO-01/LO-02; unit outcomes U01-LO-01/U01-LO-02; sessions U01-S03–S13. Ungraded Stage 6 practice only; no scored Assessment ID exists.

## 2. Objectives and outcome mapping

| Laboratory objective ID | Measurable objective | Course/unit outcome ID(s) | Evidence expected |
|---|---|---|---|
| LAB-01-OBJ-01 | Read a short RV32I program and relate source statements to assembled instructions and architectural state. | LO-01; U01-LO-01; LO-02; U01-LO-02 | Assembly/disassembly and register/memory trace |
| LAB-01-OBJ-02 | Trace the datapath and control selections for arithmetic, load, store and branch instructions. | LO-01/LO-02; U01-LO-01/U01-LO-02 | Annotated datapath and instruction-specific signal record |
| LAB-01-OBJ-03 | Compare a single-cycle implementation with a multicycle/pipelined implementation. | LO-01; U01-LO-01 | State/processor-model comparison |
| LAB-01-OBJ-04 | Identify forwarding, stalls and control-flow effects in a pipeline model. | LO-01/LO-02; U01-LO-01/U01-LO-02 | Cycle/stage table and hazard explanation |

**Coverage check:** The activity illustrates the RV32I architectural contract through a specific teaching simulator. Processor timing, component layout, supported peripherals and signal names are properties of the selected Ripes model, not universal properties of the RISC-V ISA.

## 3. Preparation and entry requirements

### 3.1 Required prior knowledge

CPE-101 binary/hexadecimal representation, Boolean logic, combinational circuits, registers and sequential state; U01-S01–S06 abstraction, machine representation, register model, instruction formats, addressing and assembly.

### 3.2 Pre-laboratory preparation

Use the course files:

- `degree/learning-materials/CPE-201/code/register_trace.s`
- `degree/learning-materials/CPE-201/code/array_sum.s`
- `degree/learning-materials/CPE-201/code/pipeline_dependencies.s`

Use Ripes v2.3.1 or a compatible release. In the processor selection dialog, choose an RV32-compatible model and use the RV32I base-integer subset; disable optional M and C extensions where the selected model supports this setting. The supplied source uses base RV32I instructions plus assembler conveniences such as `li` and `la`, which expand into base instructions. Record the actual Ripes version, selected processor model and enabled extensions.

### 3.3 Entry check

No separate scored entry assessment. Identify x0, PC, one source register and one destination register; convert one supplied binary value to hexadecimal; and explain what a load and store do.

## 4. Equipment, software and materials

| Item ID | Equipment/component/material/software | Purpose | Version/specification/range | Required or alternative | Availability/acquisition route |
|---|---|---|---|---|---|
| EQ-01 | Linux-compatible desktop computer | Run local processor simulator | Existing desktop environment | Required | Existing computer |
| EQ-02 | Ripes visual RISC-V simulator | Assembly editor, processor and pipeline model | Reference v2.3.1; compatible release acceptable | Required | Official GitHub release page; Linux AppImage available |
| EQ-03 | RISC-V Unprivileged Architecture specification | Authoritative ISA reference | Ratified snapshot v20260120; RV32I v2.1 | Required reference | Official RISC-V specifications library |
| EQ-04 | Three supplied assembly files | Instruction, register and pipeline examples | Course-authored RV32I base subset | Required | Repository path above |
| EQ-05 | RISC-V Assembly Programmer's Manual | Assembly syntax/directive reference | Development draft; supplementary only | Supplementary | Official RISC-V non-ISA repository |

The simulator is FOSS; Ripes is identified as MIT-licensed. Linux releases are distributed as AppImages. If using an AppImage, follow the official publisher's download instructions and verify the downloaded release. No physical hardware or paid service is required.

## 5. Safety requirements and operating limits

### 5.1 Hazard and control record

| Hazard/source | Applicable operating limit | Control or prohibition | Stop condition | Supervision or location requirement |
|---|---|---|---|---|
| No physical equipment is used | Local software simulation only | Use the supplied source and selected Ripes processor models; do not connect external hardware | Stop if an instruction appears to require a physical circuit, device or board | Ordinary self-study on a computer |

### 5.2 Programme safety constraints

- Software-only activity; no physical processor, board, circuit, power supply or peripheral is connected.
- Do not use Ripes memory-mapped I/O examples as instructions for connecting real external devices.
- Use only the supplied local assembly examples and simulator features.
- Preserve actual simulator output and label it as simulated/model output.

### 5.3 Emergency and stop procedure

No physical experiment occurs. If the simulator behaves unexpectedly, stop execution, preserve the source/version/model configuration and inspect the assembly and selected ISA extensions. Do not attempt a hardware workaround.

## 6. Setup and reproducible procedure

### 6.1 Setup and configuration

Open Ripes and record its version. Select an RV32-compatible processor, the RV32I base subset and the standard/extended layout as the task requires. Open one source file at a time. The assembled instruction view should be used to confirm that pseudo-instructions have been expanded and optional extensions are not being relied on. Configure a breakpoint at the named completion label or stop the program manually.

### 6.2 Procedure

| Step | Action and conditions | Expected observation/check | Record produced |
|---:|---|---|---|
| 1 | Open register_trace.s and inspect the source and assembled program views. | Mnemonics map to assembled instructions; each instruction has an address and encoding. | Source/disassembly comparison |
| 2 | Select the single-cycle processor with the extended layout. Reset and step through the first arithmetic instructions. | Register values, PC, ALU and datapath signal changes are visible. | Register/PC trace |
| 3 | Trace one add, one addi and one logical instruction. | The selected ALU operation and destination-register write agree with the ISA semantics. | Instruction-to-datapath table |
| 4 | Open array_sum.s. Inspect its data section, labels, loads, additions, pointer updates, loop branch and final store. | The program sums the four words and writes the result to sum_result. | Source/data-flow annotation |
| 5 | Step through one loop iteration and inspect the memory/register views. | A word is loaded, the accumulator changes, the pointer advances by four and the count decreases. | Memory/register trace |
| 6 | Inspect the load instruction in the processor view. | Effective address is calculated before the data-memory value is written to the destination register. | Load datapath trace |
| 7 | Compare the single-cycle model with the available multicycle or five-stage model using the same source file. | The architectural result should agree, while model timing/stage behaviour may differ. | Model comparison |
| 8 | Open pipeline_dependencies.s in a five-stage processor model. Inspect the load-use and dependent arithmetic sequence. | The stage chart shows model-specific forwarding/stall behaviour. | Pipeline stage chart |
| 9 | Compare the branch-taken and branch-not-taken paths by changing the input_value word and resetting the processor between runs. | The PC path and wrong-path instruction treatment differ between outcomes. | Branch/hazard comparison |
| 10 | Write a conclusion distinguishing ISA-level state, datapath/control observations and model-specific cycle timing. | No simulator timing result is represented as a universal processor fact. | Evidence classification and limitations |

### 6.3 Reproducibility limits

Ripes processor models are educational implementations. Register state and instruction results can be compared at the ISA level, but pipeline stages, forwarding, number of stalls, cycle counts and datapath layout depend on the selected model. Optional ISA extensions, simulator version, initial state and source file must be recorded. A simulator observation is not a measurement of a commercial CPU.

## 7. Data collection and records

### 7.1 Data to collect

| Data ID | Quantity/output | Source (instrument/software/model) | Unit or format | Collection method/conditions | Precision or sampling requirement |
|---|---|---|---|---|---|
| DATA-01 | Simulator version and processor configuration | Ripes UI/release information | Version string and model/extension names | Record before each activity | Exact text |
| DATA-02 | Source and assembled instruction sequence | Ripes editor/program viewer | Assembly/disassembly | Inspect register_trace.s and array_sum.s | Retain relevant instructions |
| DATA-03 | Register/PC/memory values | Ripes processor/memory views | Hexadecimal/decimal words and byte addresses | Step through selected instructions | Record initial/final state and selected intermediate steps |
| DATA-04 | Datapath/control selection | Ripes extended processor view | Diagram/signal labels | Pause at selected instructions | Label model and instruction |
| DATA-05 | Pipeline stage occupancy | Ripes stage table | Cycle-by-stage chart | Run pipeline_dependencies.s | Preserve stalls/flushes as displayed |
| DATA-06 | Branch outcome and path | Ripes PC/instruction view | Addresses and branch decision | Run taken/not-taken input cases | Retain the exact input word |

### 7.2 Raw record

Retain the three assembly files, Ripes version, processor model and extension settings, source/disassembly, register/PC/memory observations, annotated processor-view records, pipeline charts and the input values used for branch comparisons. Do not replace actual output with an expected value.

### 7.3 Measurement/evidence classification

All outputs are simulator-generated computational results or learner interpretations of the model. Hand calculations of register values are calculated predictions. Datapath/hazard explanations are inferences from the selected model. No physical processor timing, electrical signal or hardware behaviour is measured.

## 8. Calculations, analysis and uncertainty

### 8.1 Required calculations

Verify register results from register_trace.s by hand. For array_sum.s, calculate 3 + 5 + 7 + 9 = 24 and predict the final stored result. Determine effective addresses using base plus byte offset. For the pipeline program, identify source/destination dependencies and the branch condition. Record cycle counts only as Ripes-model observations; no universal cycle count is prescribed.

### 8.2 Analysis procedure

For each selected instruction, connect its ISA semantics to the visible datapath/control actions. For the pipeline case, identify the dependency, value-availability point and model response (forwarding, stall or flush). Explain how the same architectural result can be produced by different microarchitectures.

### 8.3 Uncertainty and error

There is no physical measurement uncertainty. Model scope, simulator implementation, selected extensions, initial-state setup and interpretation of pipeline counters are limitations. Small differences between model cycle counts do not establish that one real processor is faster without a comparable hardware/workload/timing basis.

### 8.4 Simulation and numerical limitations

The Ripes model is not a cycle-accurate model of every RISC-V processor. The base ISA describes programmer-visible behaviour; the simulator's datapath and timing are one implementation. No physical timing, power, area, thermal, signal-integrity or device reliability conclusion is made.

## 9. Results, interpretation and limitations

### 9.1 Required interpretation

Explain the source-to-encoding relationship, register/PC state changes, datapath path for a load and arithmetic operation, the controller's instruction-class selections, and the pipeline model's forwarding/stall/branch behaviour. State why the architectural result should remain consistent across valid processor models.

### 9.2 Conclusion limits

The activity demonstrates selected ISA and processor-model behaviour for small RV32I programs. It does not establish that all real RISC-V processors share the same datapath, cycle count, hazard response or peripheral interface.

### 9.3 Physical versus simulated evidence

All observations are simulation outputs. Hand calculations are predictions. The interpretation of processor stages and signals is an inference about the selected Ripes implementation. No physical measurement occurs.

### 9.4 Failure and anomaly handling

If the program does not assemble, check instruction spellings, operand order, labels, offsets and enabled ISA extensions. If a register result differs from the prediction, reset and re-run from a known initial state; inspect the assembled program and data layout. If a pipeline result differs, verify the exact processor model, extension settings and whether the stage chart was captured using step/clock execution rather than fast Run.

## 10. Report, assessment and self-check

### 10.1 Required report or equivalent record

Retain the Ripes version/model settings, source/disassembly comparison, register and memory trace, at least two datapath explanations, single-cycle/multicycle/pipeline comparison, hazard/stage chart and a short statement of simulator limitations.

### 10.2 Assessment mapping

Ungraded Stage 6 computational practice only; supports LO-01/LO-02 and U01-LO-01/U01-LO-02. No marks or Assessment ID are created. Scored assessment belongs to Stage 7.

### 10.3 Self-check material

Check that register_trace.s produces the predicted register values; array_sum.s stores 24; load/store effective addresses are correct; the load-use dependency is identified; and branch outcomes agree with the selected input. Verify that a change in model timing is not reported as a change in ISA semantics. Learners self-check; AI does not grade.

### 10.4 Completion evidence

Retain DATA-01–DATA-06, the Ripes configuration, source/disassembly evidence, register/memory trace, datapath annotations, pipeline chart and an explicit statement of what the selected model does not establish.

---

**Laboratory acceptance check:** Another learner can load the supplied RV32I examples in Ripes, inspect instruction state and datapath signals, compare processor models, observe pipeline behaviour and reproduce the calculations without physical hardware.
