# SYS-201 Linux C and machine-interface examples

These original examples support SYS-201. They use ISO C17 for language
examples and explicitly labelled POSIX/Linux interfaces for process and
file-descriptor examples. All programs are ordinary user-space processes.

## Entry requirements and scope

CPE-201 is the only hard course prerequisite. This folder supplies the small
C examples and command-line workflow needed for the SYS-201 exercises.
CSC-202 is recommended preparation, not a requirement. The examples do not
assume a prior course in C, a particular CPU register set or a particular ABI.

Use a Linux user account without elevated privileges. Work in a new, dedicated
course directory and use only the included fixtures. Do not run the examples
with sudo or against system files, personal documents or unrelated processes.
No physical device or network connection is required.

## Toolchain and language mode

The course baseline is ISO C17. GCC documents explicit C17 selection using
`-std=c17`; C17 is the 2018 revision with technical corrections to C11.
GCC 16.2 was the latest supported stable release found on the official GCC
site on 2026-12-05. The course does not require that exact compiler version:
use a distribution-supported GCC or compatible C17 compiler and record its
version and target.

Common strict build options:

```sh
gcc -std=c17 -Wall -Wextra -Wpedantic -g -O0 source.c -o program
```

Do not suppress warnings simply to obtain a clean-looking build. Where an
example uses POSIX interfaces, it defines the required feature-test macro in
the source and must be built on a compatible Linux/POSIX environment.

## Example files

- `memory/objects_layout.c`: sizes, alignment, structure member offsets and
  object representation for the current host.
- `memory/array_walk.c`: bounded array traversal and pointer arithmetic.
- `memory/owned_buffer.c`: checked allocation, initialisation and release.
- `modules/stats.h`, `modules/stats.c`, `modules/main.c`: declarations,
  definitions, separate translation units and linking.
- `process/argv_env.c`: validated command-line input and one named environment
  variable; it does not print the whole environment.
- `process/input.txt`: three-line text fixture for the local file exercises.
- `process/stdio_file.c`: C stream I/O using a copy of the local fixture as
  `input.txt` and creating `summary.txt` in the working directory.
- `process/fd_copy.c`: POSIX open/read/write/close using fixed names
  `input.txt` and `output.txt`; the output is created exclusively and is not
  overwritten.
- `process/process_demo.c`: one forked child and a parent wait; no repeated
  process creation or shell invocation.
- `debug/debug_fixture.c`: bounded logic defect for a source-level GDB trace;
  it performs no invalid memory access.
- `debug/bounded_leak_demo.c`: one deliberately unreleased small allocation
  to demonstrate a Memcheck leak report; do not copy this pattern into real
  programs.

## Build and run

Create a fresh folder for one exercise and copy only the relevant source file
and the supplied `process/input.txt` fixture into it under the name `input.txt`.
The fixture contains three short lines, each shorter than the stdio example's
line buffer. Keep generated outputs in that exercise folder. Example commands:

```sh
gcc -std=c17 -Wall -Wextra -Wpedantic -g -O0 memory/objects_layout.c -o objects_layout
./objects_layout

gcc -std=c17 -Wall -Wextra -Wpedantic -g -O0 memory/array_walk.c -o array_walk
./array_walk

gcc -std=c17 -Wall -Wextra -Wpedantic -g -O0 memory/owned_buffer.c -o owned_buffer
./owned_buffer

gcc -std=c17 -Wall -Wextra -Wpedantic -g -O0 -Imodules \
    modules/main.c modules/stats.c -o stats_demo
./stats_demo

gcc -std=c17 -Wall -Wextra -Wpedantic -g -O0 process/argv_env.c -o argv_env
COURSE_MODE=demo ./argv_env 42

gcc -std=c17 -Wall -Wextra -Wpedantic -g -O0 process/stdio_file.c -o stdio_file
./stdio_file

gcc -std=c17 -Wall -Wextra -Wpedantic -g -O0 process/fd_copy.c -o fd_copy
./fd_copy
```

For the file exercises, copy `process/input.txt` into the dedicated exercise
folder as `input.txt` before running the programs. The stdio example writes
`summary.txt`; the descriptor example creates `output.txt` only if that name
does not already exist. Use a fresh folder for a repeat run, or move/rename
only the course-created output within that folder. Do not run either program
with arbitrary paths or against personal or system files.

The process demonstration may be built and run with:

```sh
gcc -std=c17 -Wall -Wextra -Wpedantic -g -O0 process/process_demo.c -o process_demo
./process_demo
```

## Separate compilation and object inspection

```sh
gcc -std=c17 -Wall -Wextra -Wpedantic -g -O0 -Imodules -c modules/main.c -o main.o
gcc -std=c17 -Wall -Wextra -Wpedantic -g -O0 -Imodules -c modules/stats.c -o stats.o
gcc main.o stats.o -o stats_demo
nm stats.o
readelf -h -S -s stats.o
objdump -d stats.o
```

The object format, instruction set, symbols and generated assembly depend on
the current host compiler target and ABI. Record `gcc -dumpmachine`, the
compiler version and options. Do not treat one disassembly as a universal C
or CPU rule.

## Debugging and memory diagnostics

GDB source-level debugging:

```sh
gcc -std=c17 -g -O0 -Wall -Wextra -Wpedantic debug/debug_fixture.c -o debug_fixture
gdb ./debug_fixture
```

Within GDB, set a breakpoint at main, run, step through maximum_value, inspect
the parameter/local values with print, and inspect the call stack with
backtrace. The fixture's defect is a logic error that skips the first element;
it is intentionally bounded and does not access memory out of bounds.

AddressSanitizer and UndefinedBehaviorSanitizer on the correct allocation
example:

```sh
gcc -std=c17 -g -O1 -Wall -Wextra -Wpedantic \
    -fsanitize=address,undefined -fno-omit-frame-pointer \
    memory/owned_buffer.c -o owned_buffer_san
./owned_buffer_san
```

Memcheck examples:

```sh
valgrind --leak-check=full --show-leak-kinds=all ./owned_buffer
gcc -std=c17 -g -O0 debug/bounded_leak_demo.c -o bounded_leak_demo
valgrind --leak-check=full --show-leak-kinds=all ./bounded_leak_demo
```

The leak demonstration intentionally omits one free() call and allocates
only a small fixed block. It is a disposable teaching example. The operating
system reclaims process memory at exit; the exercise is not a pattern for
real software.

System-call tracing of the learner's own local fixture:

```sh
strace -o trace.log -e trace=open,openat,read,write,close ./fd_copy
```

Run this only in the dedicated folder with the supplied `input.txt` fixture.
Do not use sudo, attach to another process or trace unrelated programs.

## Interpretation limits

- Compiler warnings and a successful link do not prove correctness.
- GDB shows one selected execution; optimisation can change source-level
  correspondence.
- AddressSanitizer, UndefinedBehaviorSanitizer and Memcheck detect selected
  classes of problems on exercised paths; no clean report proves all inputs
  correct or the program universally safe.
- A system-call trace records one run under one OS/library configuration.
- C storage duration is a language concept; stack/heap/segment layouts and
  calling conventions are ABI/OS/compiler properties.
- POSIX/Linux calls, ELF metadata and GNU tool output are not portable ISO C.
- No example is a security exploit, kernel program, driver, privileged tool
  or physical device controller.
