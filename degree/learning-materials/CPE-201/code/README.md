# CPE-201 Ripes reference assembly files

These small RISC-V assembly examples support CPE-201 computer-architecture
sessions and the two computational laboratory records. They are teaching
inputs for the Ripes simulator, not firmware, production code or hardware
control instructions.

## Architecture selection

Use Ripes v2.3.1 or a compatible release. Select a processor that supports
RV32I and, in the processor-selection settings, disable optional M and C
extensions where the selected model allows it. The examples use only the
RV32I base-integer instruction subset; assembler conveniences such as
`li` and `la` expand into base instructions. Do not enable or assume
multiply/divide or compressed encodings for these examples.

The RV32I base integer ISA is 32-bit, with XLEN=32. The official ratified
specification snapshot recorded in the course resource register is
20260120; RV32I is version 2.1.

## Files

- `register_trace.s`: basic integer and logical register operations.
- `array_sum.s`: load/store, register updates, loop and branch trace.
- `pipeline_dependencies.s`: load-use and ALU dependencies followed by
  a conditional branch.
- `cache_sequential.s`: two sequential scans over a 16-word array.
- `cache_stride.s`: two scans that visit every fourth word.

## Ripes workflow

1. Open a source file in the editor and confirm that the assembled instruction
   view shows only supported instructions.
2. Select the single-cycle processor and an extended layout to inspect datapath
   components and control signals.
3. Use the five-stage processor model for pipeline stage charts, dependencies,
   stalls, forwarding and branch behaviour.
4. Use the cache simulator with the single-cycle processor for cache traces.
   The Ripes cache documentation recommends this model for cache simulation.
5. Record the processor model, enabled extensions, cache settings, source file
   and actual output for each run.

Set a breakpoint at the relevant completion label or stop execution manually;
the examples use a final self-loop rather than relying on environment-specific
system-call conventions.

## Important interpretation limits

Ripes models RV32IMC/RV64IMC-based processor implementations and allows the
supported ISA extensions to be configured. The course restricts the examples
to RV32I base instructions. Ripes can illustrate instruction execution,
processor signals, pipeline stages, caches and simulated memory-mapped I/O.

The cache simulator records access-pattern statistics such as hits and misses.
It does **not** simulate cache access latency and does not provide an estimate
of actual CPU execution time. Use it to compare cache behaviour only. Do not
convert its hit/miss chart into a CPU-time result. The cache documentation
also recommends the single-cycle processor model for cache simulation because
of limitations in how pipelined memory-stage stalls are counted.

All results are simulated software-model outputs. They are not physical
processor measurements and do not establish the behaviour of every RISC-V
implementation.
