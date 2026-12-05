# DES-101 — PRJ-01: Offline study-material catalogue design brief

**Template:** Approved Design and Project Template v1.0.0  
**Course code:** DES-101  
**Course title:** Requirements, Specification and Engineering Design  
**Version and status:** 0.1.0 / developing  
**Unit ID:** U02  
**Session ID:** U02-S02  
**Project ID:** PRJ-01  
**Project title:** Offline study-material catalogue — bounded design activity  
**Assessment ID:** A-DES-101-F-U02 — formative-feedback link only; this bounded activity itself remains ungraded.  
**Project classification:** Bounded design activity, not a major project. It develops requirements, architecture and trade-off reasoning; no implementation or major-project rubric is required.

## 1. Project purpose and outcome mapping

### 1.1 Purpose

Apply the course design process to a modest offline study-material catalogue. The learner frames the need, specifies verifiable requirements, produces an architecture view and compares alternatives. This is a practice design artefact, not a claim that a working system has been built.

### 1.2 Learning outcomes

| Project objective ID | Measurable objective | Course/unit outcome ID(s) | Evidence required |
|---|---|---|---|
| PRJ-01-OBJ-01 | Frame the need, operating context and system boundary. | LO-01; U01-LO-01 | Problem statement and stakeholder/context table. |
| PRJ-01-OBJ-02 | Write testable functional/non-functional requirements and traceability links. | LO-02, LO-03; U01-LO-02, U01-LO-03 | Requirement table and traceability matrix. |
| PRJ-01-OBJ-03 | Decompose the catalogue into components and labelled interfaces. | LO-04; U02-LO-01 | Context view, block diagram and interface table. |
| PRJ-01-OBJ-04 | Compare two feasible designs and justify a choice with limitations. | LO-04; U02-LO-02, U02-LO-03 | Alternatives comparison and decision record. |

### 1.3 Project success statement

The activity succeeds when the learner produces a coherent design brief whose boundary, requirements, architecture, alternatives and verification plan are mutually consistent and traceable. It does not require a prototype or measured software performance.

## 2. Problem statement and context

### 2.1 Problem or need

A learner has study materials stored in multiple local folders and needs a consistent way to locate a file by title, topic, course code or file type. The design must work offline and must not assume permission to inspect files outside the learner's accessible folders.

### 2.2 Intended users or operating context

Primary user: one learner on a personal Linux computer. The context is local, offline and single-user. The proposed catalogue application and local metadata index are inside the system boundary. The file system and operating-system permissions are external interfaces.

### 2.3 Scope boundary

Included: metadata registration, search/filter behaviour, result presentation, local storage assumptions, error reporting and a basic update path. Excluded: cloud synchronisation, network sharing, automatic access to restricted folders, multi-user accounts, full-text indexing of every file format, implementation and measured performance.

## 3. Requirements and acceptance criteria

| Requirement ID | Requirement statement | Priority | Verification method | Acceptance criterion | Outcome ID(s) |
|---|---|---|---|---|---|
| REQ-01 | The design shall accept a query over title, topic and course-code metadata. | Required | Inspect query/use-case specification | Each input field and matching rule is explicitly defined. | LO-04 |
| REQ-02 | The design shall return only catalogue records the user is permitted to access. | Required | Boundary/permission analysis | Permission handling and inaccessible-item behaviour are documented. | LO-01, LO-04 |
| REQ-03 | The design shall define how a record is added, edited and removed. | Required | State-transition inspection | Each operation has a defined input, effect and failure response. | LO-04 |
| REQ-04 | The design shall operate without network access. | Required | Architecture inspection | No required component depends on a remote service. | LO-04 |
| REQ-05 | The design shall state how search-result correctness would be checked. | Required | Test-plan inspection | Normal, empty-result and malformed-query cases are defined. | LO-02, LO-04 |
| REQ-06 | The design should identify a maintainable metadata representation. | Optional | Alternative comparison | At least two representations and their trade-offs are compared. | LO-04 |

### 3.1 Functional requirements

The catalogue accepts a query, selects matching metadata records, presents results and defines a record-maintenance path. The design states how duplicates and missing metadata are handled.

### 3.2 Non-functional requirements

Offline operation and permission-boundary compliance are mandatory. Usability, maintainability and responsiveness are discussed qualitatively unless a measurable acceptance target is justified by an actual need. No arbitrary timing or capacity threshold is imposed.

### 3.3 Acceptance boundary

A diagram or written claim is insufficient if requirements are untraceable. This activity does not claim to verify actual runtime performance, file-system compatibility or usability because no implementation or user test is part of the course task.

## 4. Constraints, assumptions and resources

### 4.1 Constraints

Use ordinary text/diagram tools available on Linux. No paid software, subscription, purchase or physical hardware is required. The design must not rely on network access or circumvent file permissions.

### 4.2 Assumptions

The user can identify folders they are authorised to catalogue. Metadata can be stored locally. A need for multi-device synchronisation or collaboration would require reconsidering the scope.

### 4.3 Required resources

No software package or hardware is required. Optional reference: DES-101 RES-01, NASA Systems Engineering Handbook, for requirements and architecture terminology; RES-02, Purdue OWL, for design-rationale organisation.

### 4.4 Safety

No physical experiment or electrical construction is involved. Do not attempt to access files or folders without permission.

## 5. Alternatives, design rationale and trade-offs

### 5.1 Alternatives considered

| Alternative ID | Approach | Advantages | Limitations | Why selected or rejected |
|---|---|---|---|---|
| ALT-01 | Plain structured metadata file, such as CSV or JSON | Simple, inspectable and easy to back up | Search may require scanning records; schema changes need care | Suitable when catalogue size and query complexity are modest. |
| ALT-02 | Local relational database with indexed fields | Structured queries and indexes; clearer constraints | More setup and migration complexity | Suitable when record count/query needs justify the extra component. |

### 5.2 Selected design rationale

The learner chooses only after comparing expected catalogue size, update frequency, query complexity and maintainability. Either approach may be justified; the brief does not force a universal winner.

### 5.3 Trade-off analysis

Simplicity versus query flexibility; human inspectability versus structured constraints; low setup cost versus indexing complexity; minimal functions versus extensibility. Numeric performance scores must not be invented without measurements.

## 6. System design and architecture

### 6.1 Design representation

```text
Learner
  |
  v
Search / Record Interface
  |
  v
Query and Validation Layer
  |
  v
Metadata Store
  |
  +----> Result Formatter
  |
  +----> Local File-System Reference (permission-governed)
```

The file-system reference is an external interface; the application does not override operating-system permissions.

### 6.2 Component and interface breakdown

| Component | Responsibility | Interface |
|---|---|---|
| Search/record interface | Accept query or metadata change | User input and displayed result |
| Query/validation layer | Validate query and select matching records | Structured query and result set |
| Metadata store | Retain catalogue records | Local read/write interface |
| Result formatter | Display matches and missing-data notices | Structured result records |
| File-system reference | Identify authorised file locations | Path/reference and access outcome |

### 6.3 Design decisions and traceability

The offline boundary supports REQ-04. Explicit permission handling supports REQ-02. A query/validation layer supports REQ-01 and REQ-05. The metadata-store decision remains open until the learner compares the options in §5.

## 7. Implementation or prototype

### 7.1 Implementation plan

| Stage ID | Implementation activity | Inputs/dependencies | Output/artefact | Relevant requirement IDs |
|---|---|---|---|---|
| IMP-01 | Refine metadata fields and record boundaries | REQ-01, REQ-03 | Data-field specification | REQ-01, REQ-03 |
| IMP-02 | Choose storage approach and define interfaces | IMP-01, REQ-04 | Storage/interface design | REQ-03, REQ-04 |
| IMP-03 | Define query flow and error handling | IMP-01, IMP-02 | Query/data-flow description | REQ-01, REQ-02, REQ-05 |
| IMP-04 | Prepare verification cases | All requirements | Test-case specification | REQ-01 to REQ-06 |

### 7.2 Build and configuration record

Not applicable to this bounded design activity: no program is built. A plain-text editor and diagramming method of the learner's choice are sufficient; no tool-specific format is required.

### 7.3 Simulation or prototype boundary

No simulation or prototype is required. Architecture diagrams and proposed test cases are design evidence only; they do not demonstrate runtime behaviour or measured performance.

## 8. Verification and test plan

### 8.1 Verification strategy

Use document inspection and analysis of requirements, architecture and planned test cases. No physical measurement or software test execution is claimed.

| Test ID | Requirement ID(s) | Method and conditions | Input/setup | Expected result or acceptance range | Evidence to retain |
|---|---|---|---|---|---|
| TEST-01 | REQ-01 | Inspect query-field specification | Title/topic/course-code examples | Required fields and matching rules are defined | Query specification |
| TEST-02 | REQ-02 | Boundary/permission analysis | Accessible/inaccessible references | Design respects permission outcomes and defines errors | Boundary decision record |
| TEST-03 | REQ-03 | State-transition inspection | Add/edit/remove scenarios | Each operation defines state change and failure response | Record lifecycle table |
| TEST-04 | REQ-04 | Architecture inspection | Component/dependency diagram | No required network component appears | Architecture view |
| TEST-05 | REQ-05 | Test-case inspection | Normal, empty and malformed queries | Each case has expected behaviour and evidence | Test-case table |
| TEST-06 | REQ-06 | Alternative analysis | Structured file and database options | Trade-offs are compared against explicit context | Decision record |

### 8.2 Edge cases and failure conditions

Empty query; no matching records; malformed metadata; duplicate record; inaccessible path; missing file; unsupported file type; and storage-update failure. State how each is reported without claiming a tested implementation.

### 8.3 Reproducibility

Another learner should be able to inspect the problem statement, requirements, architecture, decision record and test plan and reproduce the reasoning. No runtime result is claimed.

## 9. Test evidence and evaluation

### 9.1 Results

Not yet executed. The table in §8 is a proposed verification plan, not a record of passed tests.

### 9.2 Requirement evaluation

Every requirement has a planned verification method. Actual compliance remains not tested until an implementation or independent design inspection supplies evidence.

### 9.3 Limitations and defects

No user study, prototype, performance measurement, file-format survey or permission test has been conducted. This is a bounded educational design activity, not a production specification.

### 9.4 Overall evaluation

Evaluate whether the problem boundary, requirements, component design, alternatives and verification plan align. This brief demonstrates design-method reasoning only; it cannot establish software quality or user acceptance.

## 10. Deliverables and technical documentation

| Deliverable ID | Required deliverable | Format/location | Contents | Requirement/outcome IDs | Acceptance check |
|---|---|---|---|---|---|
| DEL-01 | Problem statement and context table | Markdown/PDF | Stakeholder, need, context, boundary and assumptions | REQ-01 to REQ-06; LO-01 | Every boundary and assumption is explicit |
| DEL-02 | Requirements/traceability table | Markdown/CSV | Requirements, acceptance criteria and planned checks | LO-02, LO-03 | Every requirement maps to evidence |
| DEL-03 | Architecture and interface view | Diagram/Markdown | Context, components and interfaces | LO-04 | Components/interfaces are labelled and traceable |
| DEL-04 | Alternatives/decision record | Markdown | Options, trade-offs and unresolved assumptions | LO-04 | Rationale is evidence-bounded |
| DEL-05 | Verification plan | Markdown/CSV | Test cases and expected results | LO-02, LO-04 | No test is represented as passed |

### 10.1 Technical report or project record

Use this structure: problem/context; scope/boundary; needs and assumptions; requirements; architecture; alternatives/trade-offs; verification plan; limitations and conclusion.

### 10.2 Portfolio record

Retain the original problem statement, requirement table, diagram source/export, alternatives comparison, decision record and planned verification cases. A later implementation must be recorded separately with actual build/test evidence.

## 11. Assessment, rubric and self-check

### 11.1 Assessment reference

Ungraded practice/project. No marks or weighting are assigned. The formal formative and unit assessment instruments are A-DES-101-F-U02 and A-DES-101-U-U02. PRJ-01 remains ungraded and carries no marks or course weighting.

### 11.2 Rubric

Not applicable: this bounded design activity is not a major project and is not separately graded. The learner uses the acceptance checks in §10 and traceability checks in §8 for self-review.

### 11.3 Self-check and feedback

Check that each need maps to a requirement; each requirement has an acceptance criterion and verification method; each major component serves a requirement; alternatives use common criteria; and planned tests are not described as passed. AI must not grade the activity.

### 11.4 Completion evidence

Retain DEL-01 to DEL-05 and a short explanation of the most consequential trade-off and remaining uncertainty.

---

**Project acceptance check:** Bounded design activity only. Acceptance does not claim implementation, testing, user validation or production readiness.
