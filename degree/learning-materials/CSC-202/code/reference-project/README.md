# CSC-202 modular summary reference project

A small, course-authored C++17 example used to study component boundaries,
multi-file compilation, linking, CMake, CTest and test oracles. It is not
the PRJ-01 Reading Register solution.

## Components

- `include/summary.hpp`: public API and result type.
- `src/summary.cpp`: implementation of the summary operation.
- `src/main.cpp`: command-line adapter.
- `tests/summary_tests.cpp`: deterministic unit-test checks.
- `CMakeLists.txt`: library, executable and test targets.

The domain library has no terminal input/output dependency. The CLI and tests
both link the same library target.

## Requirements

- C++17-capable compiler (GCC 12+ is the recommended baseline).
- CMake 3.20 or later.
- CTest, supplied by CMake.
- No third-party runtime library or network access is required.

Record the actual compiler, CMake, generator and operating-system versions used.

## Configure and build

From this directory:

```sh
cmake -S . -B build -DCMAKE_BUILD_TYPE=Debug -DCMAKE_EXPORT_COMPILE_COMMANDS=ON
cmake --build build --parallel
```

## Run the tests

```sh
ctest --test-dir build --output-on-failure
```

Preserve the output from the actual run. This repository does not claim a test
result merely because the test source is present.

## Run the demonstration

```sh
./build/summary_cli 4 -2 8 2
```

The expected values for this input are minimum -2, maximum 8 and mean 3.

## Debugging and analysis exercises

Use a Debug build and retain the exact command and tool version. A learner may
make a temporary copy of the source, introduce a harmless logical defect in
the summary calculation, reproduce it with a test, inspect execution with GDB,
then correct it and add a regression test. Do not remove or weaken an existing
test to make a run pass.

Where available, use Clang Static Analyzer or clang-tidy with the generated
`build/compile_commands.json`. Sanitizers may be enabled in a separate build
configuration when the compiler/runtime supports them. Static analysis,
sanitizers, tests and debugging have different limits; none proves correctness.

## Scope and limitations

This example calculates the minimum, maximum and arithmetic mean of a list of
integers. It does not persist data, handle arbitrary numeric types or provide a
general numerical-analysis library. It is a teaching example, not production
software. The source is original for this course package; no third-party code
is included.
