# SYS-201 — LAB-03: Linux Processes, Files and File Descriptors

**Template:** Approved Laboratory and Experimental-Work Template v1.0.0  
**Course:** SYS-201 — Systems Programming and the Machine Interface  
**Version and status:** 0.1.0 / planned  
**Unit:** U01; **Sessions:** U01-S13–S17  
**Laboratory ID:** LAB-03  
**Assessment:** Ungraded Stage 6 computational practice; no Assessment ID or marks

## 1. Purpose and activity identity

### 1.1 Purpose

Explore command-line arguments, one named environment variable, process creation and waiting, C standard streams, POSIX file descriptors and basic system-call handling. All file I/O operates on a small text fixture created inside a dedicated exercise directory.

### 1.2 Activity type

Software-only user-space programming on Linux/POSIX. The activity reads and writes only the supplied local fixture and files created in the exercise folder. It does not access system configuration, personal files, network resources or unrelated processes.

### 1.3 Parent references

Course outcomes LO-01/LO-02; unit outcomes U01-LO-01/U01-LO-02; sessions U01-S13–S17. Ungraded Stage 6 practice only; no scored Assessment ID exists.

## 2. Objectives and outcome mapping

| Laboratory objective ID | Measurable objective | Course/unit outcome ID(s) | Evidence expected |
|---|---|---|---|
| LAB-03-OBJ-01 | Validate command-line arguments and inspect one named environment variable. | LO-01/LO-02; U01-LO-01/U01-LO-02 | argv/exit-status test table |
| LAB-03-OBJ-02 | Explain a parent-child process relationship and collect one child's exit status. | LO-01/LO-02; U01-LO-01/U01-LO-02 | Process timeline and wait status |
| LAB-03-OBJ-03 | Read a supplied local text fixture using C standard I/O. | LO-01/LO-02; U01-LO-01/U01-LO-02 | Stream/error/EOF record |
| LAB-03-OBJ-04 | Copy the same controlled fixture using POSIX file descriptors. | LO-01/LO-02; U01-LO-01/U01-LO-02 | open/read/write/close trace and output comparison |

**Coverage check:** The process/file demonstrations run as one local unprivileged user. The descriptor-copy source uses fixed local names and exclusive output creation to avoid overwriting an existing output file.

## 3. Preparation and entry requirements

### 3.1 Required prior knowledge

U01-S13–S17 command-line arguments, process lifecycle, C streams, descriptors, POSIX system calls, return values and error handling.

### 3.2 Pre-laboratory preparation

Use:

- `degree/learning-materials/SYS-201/code/process/argv_env.c`
- `degree/learning-materials/SYS-201/code/process/process_demo.c`
- `degree/learning-materials/SYS-201/code/process/stdio_file.c`
- `degree/learning-materials/SYS-201/code/process/fd_copy.c`

Create a fresh exercise directory, copy the source examples and copy the supplied `process/input.txt` fixture into it as `input.txt`. Its three lines are shorter than the 128-character line buffer used by the stdio example. All outputs remain in that directory.

### 3.3 Entry check

No separate scored entry assessment. Explain argc/argv, getenv, process ID, standard streams, file descriptor 0/1/2 and the meaning of a read return value of zero.

## 4. Equipment, software and materials

| Item ID | Equipment/component/material/software | Purpose | Version/specification/range | Required or alternative | Availability/acquisition route |
|---|---|---|---|---|---|
| EQ-01 | Linux computer/user account | Run local C programs | Ordinary unprivileged account | Required | Existing Linux environment |
| EQ-02 | GCC or compatible C17 compiler | Compile C and POSIX examples | C17 plus POSIX.1-2008 feature declarations | Required | Linux distribution or official GCC |
| EQ-03 | Local exercise folder and text fixture | Controlled file input/output | Short text file named input.txt | Required | Supplied `process/input.txt` copied into exercise folder |
| EQ-04 | Linux/POSIX manual pages | Reference process and file APIs | Distribution-supported man pages | Required reference | Linux man-pages project |
| EQ-05 | strace | Optional observation of own program's system calls | Distribution-supported version | Supplementary; used in LAB-04 | Linux distribution |

No physical device, external drive, remote server or paid service is required.

## 5. Safety requirements and operating limits

### 5.1 Hazard and control record

| Hazard/source | Applicable operating limit | Control or prohibition | Stop condition | Supervision or location requirement |
|---|---|---|---|---|
| File and process operations | One bounded process demonstration and two fixed local output files | Use only the dedicated exercise folder; fd_copy uses O_EXCL and fixed filenames; ordinary user account only | Stop if a path leaves the exercise folder or a program requests elevated privileges | Ordinary computer study |

### 5.2 Programme safety constraints

- Do not run the programs with sudo or against system, personal or unrelated files.
- Do not modify the fixed paths in fd_copy.c for this lab.
- The output.txt demonstration refuses to overwrite an existing file; use a fresh exercise folder for a repeat.
- process_demo creates exactly one child process and waits for it.
- No shell command is passed to system() and no external shell is spawned by the course code.

### 5.3 Emergency and stop procedure

No physical experiment occurs. If the output name already exists, stop and use a new empty exercise folder. If any program attempts an unexpected path or privileged operation, do not proceed; preserve the source and inspect the command/working directory.

## 6. Setup and reproducible procedure

### 6.1 Setup and configuration

Build all examples in a dedicated folder with:

```sh
gcc -std=c17 -Wall -Wextra -Wpedantic -g -O0 process/argv_env.c -o argv_env
gcc -std=c17 -Wall -Wextra -Wpedantic -g -O0 process/process_demo.c -o process_demo
gcc -std=c17 -Wall -Wextra -Wpedantic -g -O0 process/stdio_file.c -o stdio_file
gcc -std=c17 -Wall -Wextra -Wpedantic -g -O0 process/fd_copy.c -o fd_copy
```

Copy the supplied three-line `process/input.txt` fixture into the fresh folder as `input.txt`. Ensure `summary.txt` and `output.txt` do not already exist.

### 6.2 Procedure

| Step | Action and conditions | Expected observation/check | Record produced |
|---:|---|---|---|
| 1 | Run argv_env with one valid integer and COURSE_MODE=demo. | The value and only the named environment variable are reported. | Argument/environment record |
| 2 | Run argv_env with no argument and with a non-integer argument. | Usage/validation errors are written to stderr and the program returns failure. | Exit-status/error table |
| 3 | Run process_demo once. | Exactly one child process prints its ID and the parent collects exit status 7. | Parent-child timeline |
| 4 | Run stdio_file with the supplied short-line input.txt. | The program reads the stream and creates summary.txt in the exercise folder. | Stream/EOF and output record |
| 5 | Open summary.txt and compare its record count with the fixture. | The count matches the known number of short lines. | Expected-versus-observed table |
| 6 | In a fresh empty folder, run fd_copy with input.txt already present. | The program creates output.txt exclusively and copies the fixture. | Descriptor operation record |
| 7 | Compare input.txt and output.txt using a text comparison tool in the same folder. | The two file contents match. | Local file comparison result |
| 8 | Read the fd_copy source and annotate open/read/write/close return paths. | Partial writes and EINTR are handled; descriptors are closed. | Error-path annotation |
| 9 | Inspect the distinction between FILE* streams and integer file descriptors. | The report correctly separates C stdio buffering from POSIX descriptor calls. | Interface comparison |
| 10 | Document what is Linux/POSIX-specific and what belongs to ISO C. | fork/waitpid/open/read/write are not claimed as ISO C functions. | Portability note |

### 6.3 Reproducibility limits

Process output order, process IDs, filesystem details and syscall sequences vary between runs and systems. The fixture's line lengths are deliberately bounded to the example's buffer. A process ID is an observation, not a stable expected value. The descriptor-copy example is POSIX-specific.

## 7. Data collection and records

### 7.1 Data to collect

| Data ID | Quantity/output | Source (instrument/software/model) | Unit or format | Collection method/conditions | Precision or sampling requirement |
|---|---|---|---|---|---|
| DATA-01 | argc/argv/environment output | argv_env | Text and exit status | Valid/invalid argument runs | Exact inputs/output |
| DATA-02 | Parent/child IDs and child status | process_demo | Process IDs/status | One fork/wait run | IDs as observed, status exact |
| DATA-03 | Stream read and summary count | stdio_file | Lines/records and output file | Controlled short-line fixture | Exact fixture/output |
| DATA-04 | Descriptor operations | fd_copy source and observed status | open/read/write/close result classes | Single local file copy | Record return classes and errors |
| DATA-05 | Input/output comparison | Local comparison tool | Equal/different result | Same exercise folder | Preserve the comparison result |

### 7.2 Raw record

Retain the source files, exact compile commands, input fixture, argument/environment test cases, program outputs/exit statuses, child status, summary.txt and output.txt created within the exercise folder, and the file comparison result.

### 7.3 Measurement/evidence classification

All data are software outputs or manually calculated expectations. Process IDs and syscall behaviour are observations from one Linux run. No physical device or network is measured.

## 8. Calculations, analysis and uncertainty

### 8.1 Required calculations

Count the known short lines in input.txt and compare with the stdio summary. Verify the copied output is byte-for-byte equal to the fixture. Trace the child exit value and explain how waitpid returns the child's status to the parent.

### 8.2 Analysis procedure

Compare standard I/O streams with file descriptors; identify where buffering can occur; explain why read and write may transfer fewer bytes than requested; and distinguish a C library wrapper from a Linux system call. Explain how argv, a named environment variable and the current working directory affect one invocation.

### 8.3 Uncertainty and error

No physical measurement uncertainty is estimated. Process IDs, syscall order and file metadata are run-specific. Library buffering, kernel version and runtime environment can change the observed trace without changing the essential interface contracts.

### 8.4 Simulation and numerical limitations

The programs are real user-space processes on the current operating system, but the lab does not measure kernel performance or generalise behaviour across every POSIX platform. No shell or system-wide configuration is modified.

## 9. Results, interpretation and limitations

### 9.1 Required interpretation

Explain arguments/environment, one parent-child relationship, exit status, C stream operations, descriptor operations, partial I/O and the user/kernel interface boundary.

### 9.2 Conclusion limits

The exercise demonstrates selected Linux/POSIX interfaces under one environment. It does not teach process scheduling, privileged system administration, kernel development, network programming or all filesystem semantics.

### 9.3 Physical versus simulated evidence

Outputs are observations from actual local software runs. There is no hardware simulation or physical measurement.

### 9.4 Failure and anomaly handling

If a file cannot be opened, check that the expected fixture exists in the current exercise folder. If output.txt already exists, do not remove or overwrite it; repeat in a new empty folder. If fork fails, preserve the error message and do not retry in a loop. If the fixture uses lines longer than the stated buffer, replace it with the prescribed short-line test fixture.

## 10. Report, assessment and self-check

### 10.1 Required report or equivalent record

Retain command lines, inputs, environment setting, exit statuses, process timeline, fixture contents, output files, local equality result, descriptor/error-path trace and C/POSIX portability distinction.

### 10.2 Assessment mapping

Ungraded Stage 6 practice only; supports LO-01/LO-02 and U01-LO-01/U01-LO-02. No marks or Assessment ID are created. Scored assessment belongs to Stage 7.

### 10.3 Self-check material

Verify argv bounds, whole-string numeric conversion, named-only environment inspection, fork failure handling, waitpid status handling, stream error/EOF handling, descriptor partial-I/O handling and exclusive output-file creation. Learners self-check; AI does not grade.

### 10.4 Completion evidence

Retain DATA-01–DATA-05, the source files, controlled fixture, output comparison and platform-boundary explanation.

---

**Laboratory acceptance check:** Another learner can repeat the argument, process, stream and descriptor demonstrations in a fresh local exercise folder without elevated privileges or access to unrelated files.
