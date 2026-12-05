# CPE-201 — LAB-02: Cache Locality and Pipeline Hazard Analysis

**Template:** Approved Laboratory and Experimental-Work Template v1.0.0  
**Course:** CPE-201 — Computer Organisation and Architecture  
**Version and status:** 0.1.0 / planned  
**Unit:** U01; **Sessions:** U01-S14–S16, U01-S20–S22  
**Laboratory ID:** LAB-02  
**Assessment:** Ungraded Stage 6 computational practice; no Assessment ID or marks

## 1. Purpose and activity identity

### 1.1 Purpose

Use Ripes to study how sequential and strided memory-access patterns interact with a configurable cache model, then separately inspect pipeline hazards using an instruction sequence with data dependencies and a conditional branch. The activity connects memory locality, cache mapping, hazard handling and the interpretation of performance evidence.

### 1.2 Activity type

Software-only cache and processor simulation. The assembly programs run within Ripes; the cache simulator analyses their memory-access traces. No physical CPU, RAM module, cache chip, peripheral, circuit or measurement instrument is involved.

### 1.3 Parent references

Course outcomes LO-01/LO-02; unit outcomes U01-LO-01/U01-LO-02; sessions U01-S14–S16 and U01-S20–S22. Ungraded Stage 6 practice only; no scored Assessment ID exists.

## 2. Objectives and outcome mapping

| Laboratory objective ID | Measurable objective | Course/unit outcome ID(s) | Evidence expected |
|---|---|---|---|
| LAB-02-OBJ-01 | Explain temporal/spatial locality using sequential and strided memory traces. | LO-01; U01-LO-01; LO-02; U01-LO-02 | Access-pattern tables and program traces |
| LAB-02-OBJ-02 | Compare cache hit/miss behaviour under stated cache settings. | LO-01/LO-02; U01-LO-01/U01-LO-02 | Cache configuration and actual hit/miss statistics |
| LAB-02-OBJ-03 | Identify data/control hazards in the five-stage processor model. | LO-01/LO-02; U01-LO-01/U01-LO-02 | Pipeline-stage chart with forwarding/stall/flush explanation |
| LAB-02-OBJ-04 | Interpret cache and pipeline results without claiming simulated cache latency or universal CPU execution time. | LO-01; U01-LO-01 | Limitations analysis and evidence classification |

**Coverage check:** Cache results are access-pattern statistics only. The Ripes cache simulator does not model cache access latency; the pipeline model is a separate activity and must not be combined with cache-hit statistics to claim total CPU time.

## 3. Preparation and entry requirements

### 3.1 Required prior knowledge

Memory hierarchy, locality, cache blocks/tags/indices/offsets, hit/miss and mapping; basic CPU-time/CPI concepts; five-stage pipeline; data and control hazards; U01-S14–S16 and U01-S20–S22.

### 3.2 Pre-laboratory preparation

Use the course files:

- `degree/learning-materials/CPE-201/code/cache_sequential.s`
- `degree/learning-materials/CPE-201/code/cache_stride.s`
- `degree/learning-materials/CPE-201/code/pipeline_dependencies.s`

Use Ripes v2.3.1 or a compatible release. For cache experiments, select the single-cycle processor model, configure the cache and record all settings. For pipeline hazard investigation, use the five-stage processor model separately. Do not use the pipelined processor model for cache statistics, because the Ripes documentation warns that pipeline memory-stage stalls can affect the recorded access trace.

### 3.3 Entry check

No separate scored entry assessment. Calculate the expected number of word loads in each program and identify which pattern is sequential versus strided. Explain what a cache hit and miss mean.

## 4. Equipment, software and materials

| Item ID | Equipment/component/material/software | Purpose | Version/specification/range | Required or alternative | Availability/acquisition route |
|---|---|---|---|---|---|
| EQ-01 | Linux-compatible computer | Run local simulator | Existing desktop environment | Required | Existing computer |
| EQ-02 | Ripes | Processor and cache simulation | Reference v2.3.1; compatible release acceptable | Required | Official Ripes GitHub releases; Linux AppImage |
| EQ-03 | RISC-V assembly reference files | Generate memory and pipeline traces | Supplied RV32I base-integer programs | Required | Course repository paths above |
| EQ-04 | RISC-V Unprivileged Architecture specification | ISA reference | Ratified snapshot v20260120 | Required reference | Official RISC-V specifications library |
| EQ-05 | Ripes cache simulation documentation | Configure and interpret cache model | Current project documentation; checked 2026-12-05 | Required reference | Official Ripes repository docs |

No physical equipment or measurement instrument is used. No external service or paid tool is required.

## 5. Safety requirements and operating limits

### 5.1 Hazard and control record

| Hazard/source | Applicable operating limit | Control or prohibition | Stop condition | Supervision or location requirement |
|---|---|---|---|---|
| No physical apparatus is used | Local software simulation only | Use supplied programs and Ripes cache/processor models | Stop if an instruction appears to require a physical computer component, board or peripheral | Ordinary self-study on a computer |

### 5.2 Programme safety constraints

- Software-only simulation; no hardware modifications or external connections.
- Do not interpret a cache configuration as a specification for modifying a real computer.
- Do not treat model statistics as physical measurement or actual CPU-time results.
- Keep the processor model used for cache analysis separate from the model used for pipeline analysis.

### 5.3 Emergency and stop procedure

No physical experiment occurs. If the simulator produces unexpected output or fails to complete, stop the run, preserve the version/configuration and inspect the assembly source and cache settings. Do not attempt hardware testing.

## 6. Setup and reproducible procedure

### 6.1 Setup and configuration

Record the Ripes release and processor model. Select an RV32-compatible processor and the RV32I base-integer subset. For the cache experiment, use the single-cycle processor model. Record cache type (instruction/data), capacity/configuration, sets, associativity/ways, words per line, replacement policy and write policies. Reset the cache state between independent program/configuration runs. For pipeline analysis, select the five-stage model and record its forwarding/hazard configuration. Use the stage table rather than the fast Run command when cycle-by-cycle stage occupancy is needed.

### 6.2 Procedure

| Step | Action and conditions | Expected observation/check | Record produced |
|---:|---|---|---|
| 1 | Open cache_sequential.s and inspect the 16-word array and two sequential scans. | Each scan reads 16 consecutive words; the second scan repeats the same address range. | Source/access-pattern table |
| 2 | Select the single-cycle processor and configure a small data cache. Record capacity, block/line size, sets, ways and policies. | The configuration is explicit and can be reproduced. | Cache-configuration record |
| 3 | Run cache_sequential.s using the cache simulator and preserve its data-cache statistics. | The first scan creates compulsory accesses; the second scan can reuse cached blocks if they remain resident. | Actual hit/miss trace/statistics |
| 4 | Reset the cache and run cache_stride.s with the same settings. | The program accesses every fourth word (16-byte stride) and may touch a different number of blocks than the sequential scan. | Actual hit/miss trace/statistics |
| 5 | Compare the address patterns and hit/miss results. | Differences are interpreted in relation to block size, capacity, mapping and working-set fit. | Comparison table |
| 6 | Change one cache setting only, reset and repeat one trace. | The effect of that single configuration change is distinguishable from other changes. | Controlled comparison |
| 7 | Open pipeline_dependencies.s and choose the five-stage processor model. Do not use the cache simulator for this part. | A load-use dependency, dependent ALU operation and branch path are visible in the stage chart. | Pipeline stage chart |
| 8 | Change input_value between zero and a nonzero value, reset and rerun. | Branch-taken and branch-not-taken paths differ; stage occupancy may include a flush/stall specific to the model. | Branch comparison |
| 9 | Record the observed stage/cycle counts and compare them with a simple ideal-pipeline timing chart. | Fill, drain and hazard penalties are identified; model settings are preserved. | Pipeline-performance record |
| 10 | Write a conclusion stating what the cache data and pipeline model do and do not show. | Cache statistics are not converted into CPU execution time; simulated output is not called physical measurement. | Limitations/evidence classification |

### 6.3 Reproducibility limits

Cache simulation must use the single-cycle processor model. Ripes documentation states that pipeline-stage memory stalls can otherwise be counted as additional memory accesses and that its cache simulator does not simulate cache access latency. Cache statistics can support hit/miss/locality comparisons only. Pipeline timing observations come from the separate five-stage model. Neither experiment yields real-device CPU time.

## 7. Data collection and records

### 7.1 Data to collect

| Data ID | Quantity/output | Source (instrument/software/model) | Unit or format | Collection method/conditions | Precision or sampling requirement |
|---|---|---|---|---|---|
| DATA-01 | Cache configuration | Ripes cache settings | Capacity, sets, ways, words/line and policies | Record before each trace | Exact setting labels/values |
| DATA-02 | Sequential memory trace | Ripes cache simulator | Address sequence/hit/miss result | cache_sequential.s | Preserve actual trace/statistics |
| DATA-03 | Strided memory trace | Ripes cache simulator | Address sequence/hit/miss result | cache_stride.s | Preserve actual trace/statistics |
| DATA-04 | Hit/miss counts and rates | Ripes cache simulator | Counts and percentage | Calculate from actual recorded accesses | State denominator and cache level |
| DATA-05 | Pipeline stage occupancy | Ripes five-stage processor model | Cycle-by-stage table | pipeline_dependencies.s | Preserve model/configuration |
| DATA-06 | Branch path and final result | Ripes processor/memory view | Register/memory values and branch outcome | Run zero and nonzero input variants | Record initial value and final state |

### 7.2 Raw record

Retain all three assembly files, Ripes release, selected processor model, ISA extensions, full cache configuration, actual hit/miss counts, address traces, pipeline stage charts, initial values and final architectural state. Keep raw simulator output separate from calculations and interpretation.

### 7.3 Measurement/evidence classification

All results are software-simulated access traces and processor-model stage observations. Hit/miss rates are calculated from simulator counts. Explanations of locality and hazards are inferences. Nothing is physically measured.

## 8. Calculations, analysis and uncertainty

### 8.1 Required calculations

For a trace with H hits and M misses, total accesses N = H + M; hit rate = H/N; miss rate = M/N. Calculate the sequential and strided program's access counts from the assembly before comparing the simulator results. For pipeline analysis, compare observed stage occupancy with the ideal fill/drain chart and identify any additional model-reported stall/flush cycles. Do not combine cache hit/miss counts with pipeline CPI to estimate total execution time.

### 8.2 Analysis procedure

Explain how the line size maps byte addresses into blocks and how mapping/associativity affects residency. Compare sequential and strided access patterns under the same configuration. In the pipeline experiment, identify the load-use dependency, forwarding path if enabled, and branch-control consequence. Keep the two models' evidence separate.

### 8.3 Uncertainty and error

No physical measurement uncertainty is estimated. The cache simulator is a teaching model with an explicit latency limitation; processor and stage behaviour are implementation-specific. Different versions, processor models, extension settings, cache policies and program traces can change the output.

### 8.4 Simulation and numerical limitations

Ripes cache simulation does not model cache access latency and does not provide an estimate of actual CPU execution time. The documentation also warns about memory-stage stall accounting when the pipeline model is used for cache simulation; this laboratory uses the recommended single-cycle model for cache traces. The five-stage pipeline experiment is separate. No universal real-CPU performance conclusion is justified.

## 9. Results, interpretation and limitations

### 9.1 Required interpretation

Compare the number and pattern of accessed blocks, identify temporal/spatial reuse, explain cache hits and misses using the selected configuration, and relate pipeline stage behaviour to data/control dependencies. Explain why hit rate and pipeline cycle counters are distinct evidence types.

### 9.2 Conclusion limits

The activity compares selected programs under one educational cache/processor model. It does not predict the performance of a commercial processor, prove the superiority of one real cache configuration, quantify cache latency, establish physical memory behaviour or estimate total execution time.

### 9.3 Physical versus simulated evidence

All cache and pipeline outputs are simulated software-model results. Hit/miss percentages and CPI-like calculations are derived from the actual selected model's output. Conclusions are inferences from the model. No physical measurement occurs.

### 9.4 Failure and anomaly handling

If no cache statistics appear, check that the cache simulator is enabled, the selected processor is the single-cycle model, the source performs actual loads/stores and the cache was reset before the run. If a trace differs, inspect array base, byte stride, loop count and data-cache selection. If pipeline charts differ, check the selected five-stage model, enabled forwarding/hazard options and the branch input. Preserve the settings; do not invent output.

## 10. Report, assessment and self-check

### 10.1 Required report or equivalent record

Retain the cache configuration, two assembly programs, predicted access counts, actual hit/miss traces, hit/miss calculations, pipeline model configuration, branch variants, stage charts and an explicit explanation of why cache statistics cannot be converted to CPU time.

### 10.2 Assessment mapping

Ungraded Stage 6 computational practice only; supports LO-01/LO-02 and U01-LO-01/U01-LO-02. No marks or Assessment ID are created. Scored assessment belongs to Stage 7.

### 10.3 Self-check material

Check that the sequential program makes 32 data-word loads across two scans and the strided program makes 8 data-word loads across two scans. Verify that all data accesses use the intended array and stride. Recalculate hit/miss rates from actual trace counts. Confirm the cache run used the single-cycle processor and the pipeline analysis used a separate five-stage model. Do not report cache latency or CPU-time estimates. Learners self-check; AI does not grade.

### 10.4 Completion evidence

Retain DATA-01–DATA-06, cache configuration, raw hit/miss output, access-pattern calculations, pipeline stage charts, branch-run records and a conclusion that explicitly states the cache-latency and model limitations.

---

**Laboratory acceptance check:** Another learner can reproduce the sequential/strided cache traces and pipeline hazard observations in Ripes, calculate hit/miss rates from actual data and distinguish cache statistics from processor timing without physical hardware.
