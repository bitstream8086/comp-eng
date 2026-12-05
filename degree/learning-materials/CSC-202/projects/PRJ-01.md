# CSC-202 — PRJ-01: Maintainable Modular Reading Register

**Template:** Approved Design and Project Template v1.0.0  
**Course:** CSC-202 — Software Construction, Testing and Maintenance  
**Version and status:** 0.1.0 / planned  
**Unit:** U01; **Sessions:** U01-S01–S12  
**Project ID:** PRJ-01  
**Project title:** Maintainable Modular Reading Register  
**Assessment:** Ungraded Stage 6 design activity; no Assessment ID or marks  
**Project classification:** Bounded design activity, not a major project. The scope is a single-user, local, in-memory command-line application. It does not require a multi-month build, external service, database or major-project rubric.

## 1. Project purpose and outcome mapping

### 1.1 Purpose

Integrate the course's five knowledge nodes by designing and implementing a small C++17 application with a clear domain interface, separated implementation and command-line boundary, reproducible build, automated tests, version history, debugging/analysis evidence and maintainable documentation.

### 1.2 Learning outcomes

| Project objective ID | Measurable objective | Course/unit outcome ID(s) | Evidence required |
|---|---|---|---|
| PRJ-01-OBJ-01 | Decompose the reading-register requirement into cohesive components and specify their public contracts. | LO-01; U01-LO-01; LO-02; U01-LO-02 | Requirements, component diagram and API contract |
| PRJ-01-OBJ-02 | Implement the application in separate C++17 compilation units and build it through a declared CMake configuration. | LO-02; U01-LO-02 | Source tree, CMake target configuration and successful build record |
| PRJ-01-OBJ-03 | Design unit and integration/system checks for normal, boundary and invalid cases. | LO-01; LO-02; U01-LO-01; U01-LO-02 | Test plan, test data, actual test output and coverage limitations |
| PRJ-01-OBJ-04 | Use Git to retain a traceable change history and document a reviewed maintenance change. | LO-01; LO-02; U01-LO-01; U01-LO-02 | Repository history, diffs, review note and regression test |
| PRJ-01-OBJ-05 | Document the API, build/test procedure, known limitations and maintenance decisions. | LO-01; LO-02; U01-LO-01; U01-LO-02 | README/API documentation and evaluation record |

### 1.3 Project success statement

The project succeeds as a design-learning activity when another learner can inspect the requirements, understand the module/API boundaries, build the program from a clean source checkout, run the stated tests, reproduce one documented command-line scenario and identify the evidence and limits of the verification. The program's visible functions alone do not establish success.

## 2. Problem statement and context

### 2.1 Problem or need

Design a small command-line reading register. During one program run, a user can add a reading entry, list current entries, mark an entry as finished and remove an entry. Each entry has a unique identifier, a non-empty title and a completion state. The application is an exercise in maintainable software construction, not a complete personal library product.

### 2.2 Intended users or operating context

One user interacts with a local terminal. All entries exist only in program memory for the current run. The application does not store personal reading history or other data between runs.

### 2.3 Scope boundary

**Included:** C++17; modular headers/source files; one domain library; command-line interface; CMake build; Git history; automated unit tests; a small integration/system test; documented debugging and analysis; API and user/build documentation; one reviewed maintenance change.

**Excluded:** file/database persistence, network or cloud services, authentication, multiple users, graphical interface, package distribution, platform installers, concurrent access, external third-party runtime libraries and advanced search/recommendation functions. No database schema, storage format or deployment pipeline is required.

## 3. Requirements and acceptance criteria

| Requirement ID | Requirement statement | Priority | Verification method | Acceptance criterion | Outcome ID(s) |
|---|---|---|---|---|---|
| REQ-01 | A user can add a reading entry with a non-empty title. | Required | Unit and command-line test | A valid title creates one entry; blank/whitespace-only input is rejected without changing the collection. | LO-01; LO-02 |
| REQ-02 | Each accepted entry receives a unique identifier during the current run. | Required | Unit test | IDs are not duplicated among entries created in one run. | LO-02 |
| REQ-03 | The user can list entries in a documented, deterministic order. | Required | Unit/integration test | Every current entry is displayed with its ID, title and state in insertion order. | LO-01; LO-02 |
| REQ-04 | The user can mark an existing entry as finished. | Required | Unit and command-line test | A valid ID changes only the selected entry's state; an unknown ID is reported and changes nothing. | LO-02 |
| REQ-05 | The user can remove an existing entry. | Required | Unit and command-line test | A valid ID removes exactly one entry; an unknown ID is reported and changes nothing. | LO-02 |
| REQ-06 | Invalid commands or malformed identifiers are handled without an unhandled failure. | Required | System/negative test | The application reports the invalid input, preserves valid state and remains usable or exits through a documented path. | LO-01; LO-02 |
| REQ-07 | The domain operations are callable without terminal input/output. | Required | Interface inspection and unit test | The domain library has no dependency on the CLI or terminal streams. | LO-01; LO-02 |
| REQ-08 | The application builds from declared source files and dependencies using CMake and C++17. | Required | Clean configure/build | The documented commands configure and build CLI and test targets with no undocumented local file. | LO-02 |
| REQ-09 | Automated tests cover core success, boundary and invalid-input behaviour. | Required | CTest and test review | Test list maps to requirements and includes an oracle for each asserted behaviour. | LO-01; LO-02 |
| REQ-10 | The source repository and documentation support a repeatable maintenance change. | Required | Git history/review inspection | A focused change is committed, reviewed, tested, and its documentation is updated. | LO-01; LO-02 |

### 3.1 Functional requirements

Provide add, list, mark-finished, remove and exit operations. Identifiers must be displayed and accepted by mark/remove commands. Invalid user input must not silently corrupt the collection. The exact menu or command syntax is a design choice but must be documented and tested.

### 3.2 Non-functional requirements

Use a clear component boundary, explicit API contracts, readable C++17 source, compiler warnings, reproducible build instructions, deterministic tests, traceable version history and documentation that matches the current implementation. The application should remain small enough that a learner can inspect the complete source and tests.

### 3.3 Acceptance boundary

Persistence, GUI, network access, multi-user behaviour and deployment are not acceptance requirements. A demonstration that only compiles is insufficient; requirements, contracts, tests and self-checkable evidence must also be supplied. Do not claim that a single test suite proves all behaviour or that one local build establishes portability to every environment.

## 4. Constraints, assumptions and resources

### 4.1 Constraints

- Use C++17 and a Linux-compatible FOSS toolchain.
- Use CMake for the build configuration and CTest for test discovery/execution.
- Use Git for local version history.
- No paid service, cloud account, database or third-party runtime library is required.
- Do not assign fixed time limits or fabricate workload hours.

### 4.2 Assumptions

The user operates one process at a time. Entries are in-memory and disappear when the program exits. The learner already knows introductory C++ from CSC-101; this project teaches project-specific modularisation, build, testing, debugging, documentation and maintenance practices. A future persistent version would need a separately designed storage format, error model and test strategy.

### 4.3 Required resources

Use RES-01–RES-06 from CSC-202 §11 as needed: C++ Core Guidelines, Pro Git, GCC, CMake/CTest, GDB and LLVM Clang analysis documentation. The required local toolchain is a C++17-capable GCC or compatible compiler, CMake, Git and the standard library. GDB/Clang analysis tools are used where available and must be version-recorded. No external package is needed by the application itself.

### 4.4 Safety

This is software-only work. No physical experiment, electrical construction, hardware connection or external-system control is involved. Do not include credentials, private information or personal data in the repository or test logs.

## 5. Alternatives, design rationale and trade-offs

### 5.1 Alternatives considered

| Alternative ID | Approach | Advantages | Limitations | Why selected or rejected |
|---|---|---|---|---|
| ALT-01 | One source file with all logic | Small initial file set | CLI, validation and domain rules become entangled; boundaries are harder to test | Rejected as the final design; useful only as a contrast |
| ALT-02 | Separate domain library and CLI executable, with tests linked to the library | Domain rules can be tested independently; clear dependency direction; multiple targets teach compilation/linking | Requires explicit interfaces and build configuration | Selected |
| ALT-03 | Add persistent file/database storage | Entries could survive restart | Introduces serialization/storage failure cases and dependencies outside this course's intended bounded scope | Rejected as unnecessary scope expansion |

### 5.2 Selected design rationale

Use a domain component to own reading records and their rules, a command-line component to parse commands and present results, and a program entry point to connect them. A test executable links the same domain component without depending on the interactive CLI. CMake describes the library and executable targets; Git records the development history.

### 5.3 Trade-off analysis

The in-memory design keeps the project bounded and avoids persistence complexity, but entries are lost on exit. Separating the CLI and domain library creates more files but reduces coupling and permits isolated tests. A small standard-library-only solution improves build portability and avoids dependency acquisition, but limits functionality. These trade-offs must be stated rather than hidden.

## 6. System design and architecture

### 6.1 Design representation

Recommended dependency structure:

```text
main
  |
  v
command-line interface
  |
  v
reading-list domain API
  |
  v
in-memory collection of reading entries

reading-list unit tests ------> reading-list domain API
```

The domain module must not include terminal input/output code. The executable is the composition point; the test executable uses the same domain library.

### 6.2 Component and interface breakdown

| Component | Responsibility | Public boundary/evidence |
|---|---|---|
| ReadingEntry / domain model | Entry identifier, title and completion state | Value type and documented invariants |
| ReadingList | Add, list, mark-finished and remove operations | Header/API contract; validation and error behaviour |
| CLI adapter | Parse commands/arguments and render results | User instructions and deterministic output |
| Main | Construct the application and start the CLI | Minimal entry point |
| Unit tests | Verify domain operations and edge cases | Test source, named cases and actual output |
| Build configuration | Declare library, CLI and test targets | CMakeLists.txt and CTest registration |

### 6.3 Design decisions and traceability

The domain collection owns its state. The CLI calls domain operations but does not access the underlying container. Tests call the same public API. Each public operation must document valid input, invalid input behaviour, state changes and any identifier guarantees. Link interface decisions to REQ-01–REQ-10.

## 7. Implementation or prototype

### 7.1 Implementation plan

| Stage ID | Implementation activity | Inputs/dependencies | Output/artefact | Relevant requirement IDs |
|---|---|---|---|---|
| IMP-01 | Translate requirements into a component diagram and API contract. | REQ-01–REQ-10 | Requirements/architecture note and header design | REQ-07; REQ-10 |
| IMP-02 | Implement the ReadingEntry/ReadingList domain component. | IMP-01; C++17 | Domain header and source file | REQ-01–REQ-05; REQ-07 |
| IMP-03 | Implement the CLI adapter and main entry point. | IMP-02 | CLI source file and documented command syntax | REQ-01–REQ-06 |
| IMP-04 | Add CMake library, executable and test targets. | Source layout; GCC/CMake | CMakeLists.txt and clean build | REQ-08 |
| IMP-05 | Add unit and integration/system tests. | API contract; CLI behaviour | Test sources, test data and CTest results | REQ-01–REQ-09 |
| IMP-06 | Use Git branches/commits, review a change and update documentation. | Working implementation and tests | Traceable history, review record and README/API docs | REQ-08–REQ-10 |

### 7.2 Build and configuration record

Use a separate `build/` directory and record the compiler, CMake, generator, C++ standard, source revision and configuration. A reference command sequence is:

```sh
cmake -S . -B build -DCMAKE_BUILD_TYPE=Debug -DCMAKE_EXPORT_COMPILE_COMMANDS=ON
cmake --build build --parallel
ctest --test-dir build --output-on-failure
```

The final project must record the actual commands and tool versions used. These commands are a reproducible starting point, not evidence that an unbuilt learner implementation already passes.

### 7.3 Simulation or prototype boundary

No simulation or physical prototype is required. The executable is a local software artefact. Its behaviour is established only for the specified inputs and test evidence. No persistence, deployment or production-service claim is made.

## 8. Verification and test plan

### 8.1 Verification strategy

| Test ID | Requirement ID(s) | Method and conditions | Input/setup | Expected result or acceptance range | Evidence to retain |
|---|---|---|---|---|---|
| TEST-01 | REQ-01 | Unit test | Valid non-empty title | One new entry is created | Test name/output |
| TEST-02 | REQ-01 | Unit test | Empty and whitespace-only titles | Rejected; collection size unchanged | Test data/result |
| TEST-03 | REQ-02 | Unit test | Add multiple entries | IDs are unique during the run | Returned IDs and assertion |
| TEST-04 | REQ-03 | Unit/integration test | Several entries | Listing includes all entries in documented order | Expected/actual list |
| TEST-05 | REQ-04 | Unit test | Existing and unknown IDs | Existing entry changes; unknown ID returns documented failure and leaves state unchanged | State before/after |
| TEST-06 | REQ-05 | Unit test | Existing and unknown IDs | Correct removal; unknown ID does not remove another entry | State before/after |
| TEST-07 | REQ-06 | System test | Invalid command/identifier | Error is displayed; program follows documented recovery/exit behaviour | Command transcript |
| TEST-08 | REQ-07 | Inspection/unit test | Build the domain test target without CLI | Domain tests run without terminal input/output dependency | Target build and code review |
| TEST-09 | REQ-08 | Clean build test | Fresh checkout, empty build directory | Configure and build complete using recorded tools/configuration | Build log and versions |
| TEST-10 | REQ-09 | Test review | All test sources and CTest output | Every required behaviour has a test oracle; gaps are listed | Test map and output |
| TEST-11 | REQ-10 | Repository/review inspection | Feature branch and maintenance change | Diff, focused commit, review note, regression test and documentation update are present | Git log/diff/review record |

### 8.2 Edge cases and failure conditions

Test an empty collection, whitespace-only title, one entry, several entries, repeated listing, unknown identifier, repeated mark-finished operation, removing the first/last/only entry, malformed identifier and invalid command. Specify whether marking an already-finished record is idempotent. Ensure a failed operation does not partially change the collection.

### 8.3 Reproducibility

Another learner needs the source repository, declared C++17 compiler, CMake, build commands, test commands, expected test behaviour, source revision and any recorded environment configuration. Generated build files are not required in version control. No online dependency download is required.

## 9. Test evidence and evaluation

### 9.1 Results

No implementation or test result is pre-supplied by this brief. Populate this section only after the learner runs the relevant tests. Retain actual output and distinguish passed, failed, not run and inconclusive cases.

### 9.2 Requirement evaluation

For each REQ-01–REQ-10, link the implementation location, verification method and retained evidence. A requirement is not accepted merely because a related function exists. Record deviations and unmet acceptance criteria explicitly.

### 9.3 Limitations and defects

At minimum, record the deliberate in-memory limitation, the supported compiler/build configuration, any untested input combinations, known warnings or analysis findings, and any design compromise retained as technical debt. Do not claim universal portability or complete test coverage.

### 9.4 Overall evaluation

Explain whether another learner can reproduce the build and tests, understand the API and component boundaries, reproduce the command-line scenario and follow the maintenance history. State what the evidence does not establish, including production readiness, persistence, security review or scalability.

## 10. Deliverables and technical documentation

| Deliverable ID | Required deliverable | Format/location | Contents | Requirement/outcome IDs | Acceptance check |
|---|---|---|---|---|---|
| DEL-01 | Requirements and design record | Markdown | Requirements, component diagram, alternatives and decisions | REQ-07; LO-01 | Each required behaviour maps to an identifiable component |
| DEL-02 | C++17 source | Header/source files | Domain library, CLI and entry point | REQ-01–REQ-07; LO-02 | Responsibilities and contracts are inspectable |
| DEL-03 | Build configuration | CMakeLists.txt | Library, CLI and test targets; C++17 standard | REQ-08; LO-02 | Clean configure/build succeeds in the recorded environment |
| DEL-04 | Automated tests | Test source/CTest | Unit tests and relevant integration/system procedure | REQ-01–REQ-09; LO-02 | Test oracles cover the listed acceptance conditions |
| DEL-05 | Version-control record | Git repository | Focused commits, branch, reviewed diff and merge | REQ-10; LO-01/LO-02 | History is meaningful and reproducible |
| DEL-06 | Debug/analysis record | Markdown/logs | One reproduced fault, isolation evidence and selected analysis output | REQ-06; LO-02 | Actual commands/findings and limits are recorded |
| DEL-07 | Technical documentation | README/API notes | Purpose, commands, contracts, build, tests, limitations and maintenance note | REQ-10; LO-01 | Instructions match the final implementation |
| DEL-08 | Evaluation and maintenance note | Markdown | Requirement evidence map, one proposed/implemented maintenance change and remaining debt | REQ-10; LO-01/LO-02 | Passed/failed/not-tested evidence is distinguished |

### 10.1 Technical report or project record

The report includes project purpose, requirements, architecture, API contracts, alternatives, build/toolchain, tests and test data, debugging/analysis, repository history, requirement evaluation, limitations, sources and maintenance decisions.

### 10.2 Portfolio record

Retain the source repository revision, CMake configuration, tests, command transcripts, Git log/diff, design/API notes and evaluation report. The project must be buildable and inspectable from a clean checkout without hidden local files.

## 11. Assessment, rubric and self-check

### 11.1 Assessment reference

Ungraded Stage 6 bounded design activity. No Assessment ID, marks or weighting is assigned. Any scored project use must be separately defined in the Stage 7 assessment package.

### 11.2 Rubric

Not applicable as a major-project rubric because PRJ-01 is explicitly bounded and ungraded. The following self-check criteria guide independent review; they are not marks or performance bands.

| Self-check criterion | Evidence to inspect |
|---|---|
| Requirements and contracts | Each required behaviour is specific, testable and mapped to a public operation/component |
| Modularity | Domain rules are separate from CLI input/output; dependencies are one-directional |
| Build and version control | Clean build, declared dependencies, ignored generated files and meaningful Git history |
| Testing | Unit and system evidence includes normal, boundary and invalid cases with explicit oracles |
| Debugging and analysis | Fault is reproducible; diagnostic evidence, correction and regression test are linked |
| Documentation and maintenance | API/build instructions match the code; review findings and remaining debt are recorded |

### 11.3 Self-check and feedback

For every criterion, locate the named artefact and verify it against the acceptance statement. Re-run the documented build/tests from a clean checkout. A missing result must be recorded as not tested, not assumed. AI must not assign marks or grade the project.

### 11.4 Completion evidence

Retain DEL-01–DEL-08, actual build/test/debug records and a completed requirement-evidence map. The learner's evaluation must distinguish verified behaviour from untested claims.

---

**Project acceptance check:** PRJ-01 remains a bounded, ungraded software-construction activity. Its requirements, interfaces, modular design, C++17 implementation, build, tests, debugging/analysis, Git history, documentation and evaluation are all specified. No major-project rubric, external service or physical prototype is implied.
