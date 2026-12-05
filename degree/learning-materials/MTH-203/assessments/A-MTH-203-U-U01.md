# MTH-203 — Unit and final assessment U01: Probability and statistics

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** MTH-203 — Probability and Statistics  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-MTH-203-U-U01  
**Unit/session:** U01; all recorded U01 sessions.

## 1. Purpose and classification
Assess probability modelling, random-variable distributions, descriptive statistics and statistical inference. This is the one unit assessment and final course assessment. **Marks:** 100. **Course weighting:** 100%.

## 2. Outcome mapping

| Task | Course outcome | Unit outcome | Performance |
|---|---|---|---|
| T01 | LO-01 | U01-LO-01 | Apply event and conditional probability |
| T02 | LO-01 | U01-LO-01 | Analyse discrete/continuous distributions |
| T03 | LO-02 | U01-LO-02 | Summarise sample data |
| T04 | LO-02 | U01-LO-02 | Interpret sampling and confidence intervals |
| T05 | LO-02 | U01-LO-02 | Carry out a basic hypothesis test |

## 3. Task brief
1. A fair six-sided die is rolled once. Define E as an even result and H as a result greater than four. Find P(E), P(H), P(E∩H), P(E∪H), and P(E|H). State whether E and H are independent. (20)
2. Let X be binomial with n=5 and p=0.2. Find P(X=0), P(X=1), E(X) and Var(X). State the conditions required for a binomial model. (20)
3. The sample is 2, 4, 4, 6, 9. Calculate mean, median, range and population-form variance of this listed data set. Explain why a sample variance estimator uses a different denominator when estimating an unknown population variance. (20)
4. A normal population has known standard deviation 10. A random sample of size 25 has mean 52. Construct a 95% confidence interval for the population mean using z=1.96. Interpret the interval correctly. (20)
5. State null and alternative hypotheses for testing whether a population mean equals 50, describe the role of a significance level, and explain the difference between rejecting and failing to reject the null. (20)

## 4. Required evidence
Probability tree/event table; distribution working; descriptive-statistics calculation; confidence-interval construction; hypothesis-test plan and interpretation.

## 5. Marks and evaluation

| Task | Marks |
|---|---:|
| T01 | 20 |
| T02 | 20 |
| T03 | 20 |
| T04 | 20 |
| T05 | 20 |
| **Total** | **100** |

Complete = correct model, calculation and interpretation with assumptions stated; Partial = correct method with a material arithmetic or interpretation gap; Not demonstrated = absent or invalid. No universal pass threshold is imposed.

## 6. Answer key, solution and self-check
1. E={2,4,6}; H={5,6}. P(E)=1/2; P(H)=1/3; P(E∩H)=1/6; P(E∪H)=2/3; P(E|H)=(1/6)/(1/3)=1/2. Since P(E∩H)=1/6 differs from P(E)P(H)=1/6? These are equal, so the events are independent.
2. P(X=0)=0.8^5=0.32768. P(X=1)=5(0.2)(0.8^4)=0.4096. E(X)=1; Var(X)=5(0.2)(0.8)=0.8. Conditions: fixed number of independent trials, two outcomes per trial, constant success probability.
3. Mean=5; median=4; range=7. Deviations from 5 are −3,−1,−1,1,4; squared deviations sum to 28; population-form variance for this listed set is 28/5=5.6. The usual unbiased sample variance estimator divides by n−1 because the sample mean has been estimated from the same sample.
4. Standard error=10/√25=2; margin=1.96(2)=3.92; interval is (48.08,55.92). Under the model and repeated-sampling interpretation, the procedure has 95% coverage; this is not a 95% probability statement about the fixed parameter after observing this particular interval.
5. H0: μ=50; H1: μ≠50. The significance level is the preselected Type I error rate under H0. Rejecting means the data are sufficiently inconsistent with H0 under the chosen test; failing to reject does not prove H0 true.

Self-check event overlaps, independence formula, binomial assumptions, variance denominator, standard error, interval interpretation and the distinction between evidence against H0 and proof.

## 7. Verification and reproducibility
The probability values, binomial probabilities, descriptive statistics and confidence-interval arithmetic were checked. The hypothesis-test question asks for setup and interpretation only; no unspecified dataset is assumed. Independent subject review remains outstanding.

## 8. Placement
Entry readiness embedded before U01. Formative A-MTH-203-F-U01 occurs during the unit. A-MTH-203-U-U01 follows the unit and samples all course outcomes; a separate cumulative assessment is not applicable under the single-unit exception.

## 9. Quality control and record
All course outcomes and the sole unit are mapped. Raw marks total 100. Formal Academic, Curriculum, Pedagogical, Assessment and Technical audits remain outstanding. Version 0.1.0 / developing; 2026-12-05.

---

**Assessment acceptance check:** Whole-course coverage, calculations, interpretation criteria and self-check are supplied. AI does not grade.
