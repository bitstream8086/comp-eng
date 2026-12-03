# Course-generation standard — Part 4: Domain-specific drafting standards

**Status:** Draft — awaiting programme-owner approval.  
**Depends on:**  
- `governance/01-curriculum-architecture.md`, especially §8 (Laboratory and project requirements) and §8.2 (Physical and virtual laboratory alternatives).
- `governance/02-course-generation-standard.md.part1.md`, especially §2 (Fourteen mandatory course specification sections).

**Scope:** Mandatory drafting rules for mathematical, programming and laboratory/practical material. These standards govern how course material is specified and checked; they do not supply subject teaching, prescribe a course catalogue, or create examples of actual courses.

The rules apply wherever the relevant activity appears, regardless of the course's primary domain or instructional character. A course may therefore be subject to more than one section. The examples below illustrate documentation quality and reviewability only; they are not subject-specific teaching material.

Each rule uses the same four-part test: **Requirement**, **Compliant example**, **Non-compliant example**, and **Reviewer spot-check**. A course specification or its learning materials must satisfy every applicable rule. An applicable rule that is absent, materially incomplete or contradicted is a defect; the course is not approved until the defect is corrected.

---

## 7. Mathematical standards

These rules apply to every course that uses mathematical notation, calculation, modelling, quantitative reasoning, numerical methods or mathematical proof. The rules shape the Syllabus (§2.6), Practice (§2.9) and Assessment (§2.10), and any relevant Instruction (§2.8).

### 7.1 Define notation before use

**Requirement:** Every symbol, variable, operator, index, subscript, convention and specialised notation must be defined before or at its first use. Definitions must identify relevant units, domains, dimensions and sign or indexing conventions where these affect interpretation. A notation table may be used, but it does not excuse unexplained notation introduced later.

**Compliant example:** The material introduces a notation table before the first derivation and defines each symbol's meaning, domain and unit where applicable. Any new symbol is explained immediately before the first expression containing it.

**Non-compliant example:** A derivation begins with several unexplained symbols and relies on the learner to infer their meanings from context or from a later glossary.

**Reviewer spot-check:** Inspect the first occurrence of every symbol and convention in the syllabus, notes, worked examples and assessment material. Confirm that its meaning is already stated and remains consistent.

### 7.2 State assumptions explicitly

**Requirement:** Every mathematical result, model, derivation or calculation that depends on assumptions must state those assumptions where they are introduced. Relevant conditions include domains, constraints, idealisations, initial or boundary conditions, independence assumptions and limits on applicability. Assumptions must not be hidden in prose or left for the learner to infer.

**Compliant example:** Before presenting a model or result, the material lists the conditions under which it applies and identifies any idealisations that affect interpretation.

**Non-compliant example:** A result is presented as generally valid even though it depends on unstated restrictions or an idealised model.

**Reviewer spot-check:** Select each central result and trace the conditions needed for it to hold. Check that those conditions are stated before the result is used and are not contradicted by later examples or assessments.

### 7.3 Show derivations rather than unsupported formulas

**Requirement:** A formula or mathematical result used as a learning target must be derived from stated assumptions, previously established results or an identified authoritative source. The material must show the meaningful intermediate reasoning and justify non-obvious transformations. A referenced result may be used without a full re-derivation only when its source and required conditions are identified and the course does not claim to teach its derivation.

**Compliant example:** The material identifies the starting relationships, shows the necessary intermediate steps, explains non-obvious transformations and cites any result whose derivation is outside the course scope.

**Non-compliant example:** A boxed formula appears without a derivation, explanation, source or statement of the conditions under which it is valid.

**Reviewer spot-check:** Trace each central formula backwards. Confirm that the derivation or source is present, the intermediate steps are logically supported, and the stated conditions match the way the result is subsequently used.

### 7.4 Include proofs and counterexamples where relevant

**Requirement:** Where a course outcome requires proof, justification or evaluation of a general mathematical claim, the material must include an appropriate proof standard. Where a converse, generalisation, boundary case or tempting but false claim is relevant to the stated scope, the material must use a counterexample or other adequate disproof. Proofs must establish the claim under its stated assumptions; a list of examples is not a proof of a universal claim.

**Compliant example:** A stated claim is accompanied by a logically complete argument whose steps follow from the assumptions and established results. Where a nearby claim is not generally valid, the material supplies a clearly explained case that satisfies the proposed conditions but disproves that claim.

**Non-compliant example:** The material treats several confirming examples as proof of a universal statement, or labels an argument as a proof while omitting the step on which the conclusion depends.

**Reviewer spot-check:** Check whether the required outcomes call for proof or logical justification. For every included proof, verify that the conclusion follows from the premises; for relevant false generalisations or converses, check that the counterexample actually meets the stated conditions.

### 7.5 Distinguish exact results from numerical approximations

**Requirement:** The material must clearly distinguish exact symbolic or mathematical results from decimal approximations, numerical estimates and computed outputs. It must state relevant rounding, precision, tolerance or numerical-method limitations. Approximate values must not be presented as exact.

**Compliant example:** A result is labelled as exact or approximate; any decimal value is accompanied by an appropriate precision or tolerance statement and, where relevant, the method or source of the approximation.

**Non-compliant example:** A rounded decimal is presented with an equality sign or described as an exact value without qualification.

**Reviewer spot-check:** Inspect displayed answers, tables, graphs and assessment solutions. Verify that equality, approximation, significant figures, rounding and numerical tolerances are used consistently and honestly.

### 7.6 Explain the physical or computational meaning of equations where relevant

**Requirement:** An equation must not be left as unexplained notation when its physical, engineering, statistical or computational interpretation is part of the learning. The material must explain what the quantities represent, how they relate, and what the result means in the relevant system. Where applicable, it must address units, dimensions, direction, constraints or computational interpretation.

**Compliant example:** After introducing a central equation, the material explains what each quantity represents, what relationship the equation expresses and what can or cannot be inferred from the result.

**Non-compliant example:** The material presents equations and substitution steps but provides no interpretation of what the quantities or resulting value mean.

**Reviewer spot-check:** Select the central equations and ask whether a learner can explain their meaning and limits from the accompanying material, rather than merely reproduce a calculation. Check dimensional or unit consistency where relevant.

### 7.7 Number and reference equations consistently

**Requirement:** Displayed equations must follow one consistent numbering convention within the course. Every equation number must be unique, stable and used consistently in prose, worked examples, practice and assessment solutions. Text that relies on a particular equation must refer to it by its identifier rather than by an ambiguous position such as "the equation above."

**Compliant example:** Displayed equations use a consistent sequence or section-based scheme, and explanatory text names the relevant equation identifier. References continue to identify the correct equation after material is reorganised.

**Non-compliant example:** Equation numbers are duplicated, skipped unpredictably, changed without updating references, or referred to only by page position or phrases such as "the formula above."

**Reviewer spot-check:** Check the numbering sequence and follow every equation reference in both directions. Confirm that each reference resolves to one equation and that no equation is identified by conflicting numbers.

---

## 8. Programming standards

These rules apply to every course that requires learners to read, write, modify, build, test, debug or execute programs. They shape the Syllabus (§2.6), Instruction (§2.8), Practice (§2.9), Assessment (§2.10) and Resources (§2.11).

### 8.1 Use one consistent language and toolchain per course

**Requirement:** Each course must declare one required programming language and one consistent standard toolchain for its required learning path. The toolchain must identify the relevant compiler, interpreter or runtime and the build, execution and testing tools needed to reproduce the work. Required activities and examples must use that declared language and toolchain consistently. A course must not make learners switch between competing required toolchains without an approved academic reason and a revised standard.

**Compliant example:** The course identifies one language and one standard toolchain at the start; its required examples, exercises, instructions and assessment tasks all use that same environment.

**Non-compliant example:** Required material alternates between languages or incompatible toolchains without explaining which is authoritative, leaving the learner to choose or translate examples.

**Reviewer spot-check:** Compare the language and toolchain declared in Resources with every required example, exercise, build instruction and assessment. Confirm that one reproducible required path is used throughout.

### 8.2 Explain underlying concepts rather than relying on frameworks

**Requirement:** The material must explain the relevant general computing concept before relying on a framework or high-level abstraction to perform it. When a framework is used, the course must explain what it provides, what it hides or automates, and how its operations relate to the underlying concept. Framework use must not substitute for the learning outcomes.

**Compliant example:** The material explains the underlying operation and its inputs, state and effects, then identifies how the chosen framework represents or automates that operation.

**Non-compliant example:** Learners are instructed to call framework functions as unexplained recipes, with no account of the computing concepts or behaviour on which those functions depend.

**Reviewer spot-check:** Select a framework-dependent activity and identify the underlying concept it is intended to teach. Confirm that the course explains the concept and makes the framework's role and limitations understandable.

### 8.3 Provide complete executable examples that run without modification

**Requirement:** Every example presented as executable must be complete and runnable without editing its source. The course must provide the required files or inputs, setup instructions, execution command and expected result. Dependencies and environment assumptions must be stated. Ellipses, omitted definitions, placeholders and hidden setup steps are not permitted in an example claimed to run as written.

**Compliant example:** A learner can copy the supplied complete example and run it verbatim in the declared environment using the supplied command and input; the documented output or observable behaviour is obtained without changing the example.

**Non-compliant example:** An example omits required definitions or files, contains placeholders, assumes undocumented configuration, or requires the learner to repair or complete it before it can run.

**Reviewer spot-check:** Reproduce the example from the documented starting state in a clean instance of the declared environment. Run it without source edits and compare the result with the documented behaviour.

### 8.4 Make testing and debugging first-class learning activities

**Requirement:** Testing and debugging must be designed learning activities, not incidental advice or optional final checks. The course must provide explicit opportunities to formulate test cases, execute tests, interpret failures, isolate faults and verify corrections. Their expected evidence must appear in the learning plan or practice materials, and in assessment where testing or debugging is a stated outcome.

**Compliant example:** The learning sequence includes a defined task in which learners create or select tests, examine a failing result, identify the cause, correct the fault and demonstrate that the correction passes the relevant tests.

**Non-compliant example:** The material merely says "test your work" or "debug if necessary" without a task, test evidence, debugging process or expected result.

**Reviewer spot-check:** Find the actual testing and debugging exercises. Confirm that learners must perform and explain these activities, and that any related learning outcome has corresponding assessment evidence.

### 8.5 Explain expected behaviour and edge cases

**Requirement:** Every program or programming task must state its intended behaviour, including relevant inputs, outputs, preconditions, postconditions, error behaviour and edge cases. Edge cases must be selected according to the task rather than listed as a generic afterthought. Where behaviour is intentionally undefined or outside scope, the limitation must be stated.

**Compliant example:** The task defines normal and boundary inputs, describes the expected output or error response for each relevant case, and supplies tests that make those expectations checkable.

**Non-compliant example:** The task states only that a program must "work correctly" or "handle invalid input" without defining correct behaviour or identifying the cases to handle.

**Reviewer spot-check:** Compare the task statement, examples and tests. Confirm that a learner can determine what behaviour is required for ordinary, boundary and invalid cases without guessing.

### 8.6 Distinguish language-specific details from general computing principles

**Requirement:** The material must identify which claims depend on the selected language, compiler, runtime or library and which describe general computing principles. Language-specific syntax or behaviour must not be presented as universal across programming languages. General principles must not be incorrectly attributed to one language merely because its examples use that language.

**Compliant example:** The material labels a behaviour as specific to the declared language or runtime when appropriate, and separately explains the broader algorithmic or systems concept that the example illustrates.

**Non-compliant example:** The material presents a language-specific rule as a universal property of all programs or implies that a general algorithmic principle exists only because one language provides a particular syntax.

**Reviewer spot-check:** Inspect statements about syntax, memory, execution, types, libraries and algorithms. Check whether each statement is correctly scoped as language/toolchain-specific or general, and whether the examples support that distinction.

### 8.7 Specify tool versions when they materially affect the result

**Requirement:** The course must state exact versions for languages, compilers, interpreters, runtimes, build systems, libraries and other tools whenever version differences can materially change syntax, behaviour, compatibility, output or reproducibility. Where a version does not materially affect the result, unnecessary version precision is not required. Terms such as "latest" are not an acceptable version specification for a reproducible required environment.

**Compliant example:** The resource and setup record identifies the exact relevant tool versions and dependency versions, and gives a reproducible way to install or verify them.

**Non-compliant example:** The instructions say to install "the latest version" or omit a version even though the example depends on version-specific behaviour.

**Reviewer spot-check:** Recreate the declared environment and verify the recorded versions. Check whether any omitted version could change the documented result, and whether the required setup remains available under the programme's free/FOSS and operating-system constraints.

---

## 9. Laboratory and practical-work standards

These rules apply to every course that includes practical work, including physical experiments, laboratory activity, computational or virtual laboratories, and practical design or project work. Requirements must be adapted to the actual activity: a software-only exercise does not require physical instruments, while a physical measurement task must identify the instruments and their measurement limits. These rules implement curriculum architecture §8 and must not weaken §8.2.

### 9.1 State practical objectives

**Requirement:** Every practical activity must state its objectives in terms of observable learner actions or evidence. The objectives must identify what the learner is expected to construct, configure, observe, measure, test, analyse or evaluate, as applicable, and must map to the course learning outcomes.

**Compliant example:** The activity states the specific evidence the learner must produce and identifies the learning outcome that evidence is intended to demonstrate.

**Non-compliant example:** The activity is titled "practical investigation" or "build exercise" but gives no clear objective or indication of what successful work must demonstrate.

**Reviewer spot-check:** Compare each practical objective with the course outcomes and the stated deliverable. Confirm that the learner's work can demonstrate the intended capability and that the objective is assessable.

### 9.2 Specify equipment and software, including relevant versions

**Requirement:** Every practical activity must identify the required equipment, components, instruments, software and supporting tools at a level sufficient to reproduce the work. Identify model, specification, range, resolution, configuration or version whenever it materially affects safety, compatibility, procedure or results. State required quantities and any accepted substitute only where the substitute preserves the stated learning objective and evidence.

**Compliant example:** The activity provides a complete equipment and software list, gives relevant model or capability details and exact software versions, and identifies any permitted substitute together with its limitations.

**Non-compliant example:** The activity says to use "a suitable instrument" or "the required software" without identifying the needed capability, version or configuration.

**Reviewer spot-check:** Attempt to assemble the stated setup from the list. Confirm that each item is identifiable, available within programme constraints, sufficiently specified and compatible with the procedure and expected evidence.

### 9.3 Explain procedures reproducibly

**Requirement:** Procedures must be written in a clear, ordered and reproducible form. They must state the setup, required configuration, inputs or initial conditions, sequence of actions, relevant controls, observations to record, expected stopping conditions and cleanup or shutdown steps where applicable. A procedure must not depend on undocumented judgement or hidden instructor intervention.

**Compliant example:** Another learner with the stated setup can follow the sequence, apply the stated settings and conditions, and produce comparable observations or artefacts without needing missing instructions.

**Non-compliant example:** The procedure says to "connect everything", "run the test" or "adjust until it works" without identifying the setup, sequence, settings or conditions.

**Reviewer spot-check:** Have a reviewer follow the procedure using only the listed resources. Identify undocumented choices, ambiguous steps, missing settings and steps that could lead to inconsistent or unsafe execution.

### 9.4 Identify safety requirements and operating limits

**Requirement:** Every practical activity must identify relevant hazards, precautions, operating limits and stop conditions. Where applicable, state explicit voltage, current, chemical, mechanical and thermal limits and the authority or equipment rating on which each limit is based. Safety instructions must match the actual equipment and procedure; generic warnings are insufficient. No course may prescribe mains-voltage activities or unsafe home experiments. An activity whose risks cannot be controlled within the programme's permitted self-study conditions must be removed, redesigned as a safe alternative or restricted to an appropriate supervised setting; a warning alone does not make it acceptable.

**Compliant example:** The activity identifies the relevant hazards, gives applicable limits and safe operating conditions, explains required precautions and stop conditions, and uses a procedure consistent with the programme's prohibition on mains-voltage work and unsafe home experiments.

**Non-compliant example:** The activity omits applicable limits, relies on a generic "be careful" warning, or directs the learner to perform a prohibited or inadequately controlled activity.

**Reviewer spot-check:** Compare the risk controls and stated limits with the actual equipment, components, materials and steps. Confirm that limits have a defensible basis, that foreseeable hazards are addressed, and that no instruction requires mains-voltage work or an unsafe home experiment.

### 9.5 Provide appropriate data-collection methods

**Requirement:** Where an activity collects data, the material must state what is recorded, how it is obtained, the relevant units, sampling or observation method, instrument or software source, and any required recording format. Raw observations must be distinguishable from calculated, transformed, filtered or simulated data. The method must preserve enough information for the stated analysis to be checked.

**Compliant example:** The activity identifies each required variable and unit, specifies how and when it is recorded, and provides a record structure that separates raw readings from later calculations or transformations.

**Non-compliant example:** The activity asks for a graph or final value but does not explain what data to collect, where it comes from, or how the learner should record it.

**Reviewer spot-check:** Trace each required table, graph and reported value back to its source. Confirm that the collection method is specified, units and conditions are recorded, and raw data can be distinguished from processed results.

### 9.6 Include uncertainty and error analysis where appropriate

**Requirement:** When measurement uncertainty, repeatability, instrument resolution, calibration, environmental variation, model assumptions or numerical error materially affect interpretation, the activity must require the learner to identify and analyse those limitations. The material must distinguish measurement uncertainty from mistakes and must not imply unjustified precision. Where uncertainty analysis is genuinely not applicable, the course must state why. For simulations, discuss relevant model assumptions, numerical limitations or sensitivity where they affect the result; do not describe these as physical measurement uncertainty.

**Compliant example:** The activity identifies the relevant sources of uncertainty or error, explains how they affect the reported result and requires an appropriately qualified conclusion. If none materially apply, it gives a specific reason for that judgement.

**Non-compliant example:** The activity reports a result with unsupported precision, ignores an evident instrument or model limitation, or states "there is no error" without justification.

**Reviewer spot-check:** Examine the instruments, method, model and reported precision. Confirm that material sources of uncertainty or error are addressed, that claims match the available evidence, and that any decision not to include an analysis is justified.

### 9.7 Require interpretation of results, not just reporting

**Requirement:** Practical work must require learners to interpret evidence in relation to the stated objectives, relevant theory or model, assumptions and limitations. Reporting observations, screenshots, tables or final values alone is insufficient where the learning outcome requires analysis or evaluation. Interpretation must address discrepancies or unexpected results where they occur.

**Compliant example:** The activity asks the learner to explain what the evidence supports, compare it with the relevant expectation, identify meaningful differences and state the limits of the conclusion.

**Non-compliant example:** The deliverable consists only of copied readings, screenshots or a graph, with no explanation of what the evidence means.

**Reviewer spot-check:** Inspect the expected report or deliverable and its assessment criteria. Confirm that they reward evidence-based reasoning and interpretation rather than presentation or transcription alone.

### 9.8 Match claims to what the equipment or model can establish

**Requirement:** A course must not claim that an activity observes, measures, verifies or demonstrates a quantity or behaviour that its equipment, sensors, software or model cannot establish. The material must distinguish physical measurements from simulated outputs, calculated values, estimates and inferences. Simulation does not equal physical measurement: simulator output is evidence about the model under its stated assumptions, not proof that a physical device exhibits the same behaviour. Where physical implementation or measurement is a required outcome, simulation may prepare the learner but must not replace the required physical evidence. If suitable equipment is unavailable, the specification must identify the outcomes that remain unverified until appropriate evidence is obtained.

**Compliant example:** The activity labels simulator results as simulated or model-generated, states the relevant model limits, and identifies separately which claims would require physical measurement. Any physical outcome not verified by the available setup is recorded as unverified.

**Non-compliant example:** The activity presents a simulator trace or calculated output as though it were a measurement from a physical device, or claims that a setup verifies behaviour outside the equipment's measurement capability.

**Reviewer spot-check:** For every claimed observation or measurement, identify the actual sensor, instrument, software output or model variable that produced it. Check its range and capability, then verify that the wording distinguishes measured, simulated, calculated and inferred results. Confirm that simulation is not used to claim physical evidence that was never obtained.

---

## 10. Application and review

1. The standards in §§7–9 apply according to the actual mathematical, programming and practical content of a course; primary domain alone does not determine applicability.
2. The course specification must make applicable standards visible in the relevant Syllabus (§2.6), Instruction (§2.8), Practice (§2.9), Assessment (§2.10) and Resources (§2.11) sections. Cross-references are permitted, but they must lead to complete, usable instructions and evidence.
3. A course must not claim compliance merely because a rule is mentioned. The required material, example, procedure, evidence or version record must actually be present.
4. Reviewers must use the spot-check stated under each rule and record any failure as a validation defect under Quality Control (§2.14).
5. A defect affecting mathematical correctness, program execution, reproducibility, safety, measurement validity or the interpretation of evidence must be corrected before approval.
6. When a rule is not applicable, the course must state the specific reason in the relevant section. It must not use a blanket exemption to avoid a requirement that is relevant to one of its units, activities or assessments.
7. These standards do not override the curriculum architecture, programme safety restrictions, free/FOSS resource constraints, assessment rules or the approved fourteen-section course specification.

**Approval gate:** This part-four document remains a draft until the programme owner explicitly approves it. Stop here; do not proceed to Sub-prompt 3.5 before approval.
