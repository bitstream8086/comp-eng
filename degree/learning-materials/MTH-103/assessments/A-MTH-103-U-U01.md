# MTH-103 — Unit and final assessment U01: Single-variable calculus

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** MTH-103 — Single-Variable Calculus and Series  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-MTH-103-U-U01  
**Unit/session:** U01; U01-S01 to U01-S08.

## 1. Purpose and classification
Assess all four course outcomes in this sole learning unit. This scored mathematical assessment is also the final course assessment under the single-unit exception. **Marks:** 100. **Course weighting:** 100%.

## 2. Outcome mapping

| Task | Course outcome | Unit outcome | Performance |
|---|---|---|---|
| T01 | LO-01 | U01-LO-01 | Limits, one-sided behaviour and continuity |
| T02 | LO-02 | U01-LO-02 | Derivative rules, implicit/parametric methods and linearisation |
| T03 | LO-03 | U01-LO-03 | Optimisation and integral applications |
| T04 | LO-04 | U01-LO-04 | Sequences, series, Taylor and improper integrals |

## 3. Task brief
Answer all four tasks and show methods and conditions.

**T01 — Limits and continuity (20 marks).**
(a) Evaluate (lim_{x\to2}(x^2-4)/(x-2)), explaining the removable discontinuity. (8)
(b) For (f(x)=\begin{cases}x+1,&x<1\\3,&x=1\\2x,&x>1\end{cases}), calculate the left- and right-hand limits at 1 and decide whether f is continuous there. (8)
(c) Give the definition-based meaning of a limit in your own words. (4)

**T02 — Differentiation and rates (25 marks).**
(a) Differentiate (g(x)=(3x^2+1)^5). (5)
(b) For (x^2+y^2=25), find (dy/dx), stating any restriction. (6)
(c) For (x=t^2+1, y=t^3-t), find (dy/dx) at t=2. (6)
(d) Find the tangent-line approximation to (e^x) at x=0 and use it to approximate (e^{0.1}). (8)

**T03 — Applications and integration (30 marks).**
(a) A rectangle has perimeter 20. Formulate its area as a function of one side, state the domain and find the maximum area. (10)
(b) Find the area between (y=x) and (y=x^2) on [0,1]. (8)
(c) A force (F(x)=3x^2) newtons acts over displacement 0≤x≤2 metres. Find the work. (6)
(d) Evaluate (int_0^2 x\,dx) and explain its average value on [0,2]. (6)

**T04 — Series and improper integrals (25 marks).**
(a) Determine convergence of (sum_{n=1}^\infty1/n^2) and (sum_{n=1}^\infty1/n), naming the test. (6)
(b) Apply the ratio test to (sum_{n=1}^\infty n/3^n). (5)
(c) Find the degree-2 Taylor polynomial for (e^x) at zero. (5)
(d) Evaluate (int_1^\infty1/x^2\,dx), and determine whether (int_1^\infty1/x\,dx) converges. (9)

## 4. Required evidence
EVID-MTH103-01 limit/continuity working; EVID-MTH103-02 derivative/rate/tangent-line solutions; EVID-MTH103-03 optimisation/integration models with units; EVID-MTH103-04 convergence, Taylor and improper-integral reasoning.

## 5. Marks and evaluation criteria

| Task | Marks | Course outcome |
|---|---:|---|
| T01 | 20 | LO-01 |
| T02 | 25 | LO-02 |
| T03 | 30 | LO-03 |
| T04 | 25 | LO-04 |
| **Total** | **100** | **100% course weighting** |

Method marks require visible reasoning. For modelling tasks, full credit requires a stated variable, domain, objective/integrand and interpretation. No universal pass threshold is imposed.

## 6. Answer key, solution and self-check
**T01(a).** For x≠2, ((x^2-4)/(x-2)=x+2); limit is 4. The expression has a removable hole at x=2. **(b).** Left limit is 2; right limit is 2; f(1)=3. The two-sided limit exists and equals 2, but f is not continuous because f(1)≠2. **(c).** A limit is the value the function approaches as x approaches the point, independent of whether the function is defined there.
**T02(a).** (g'=5(3x^2+1)^4(6x)=30x(3x^2+1)^4). **(b).** (2x+2y(dy/dx)=0), so (dy/dx=-x/y), for y≠0. **(c).** (dx/dt=2t=4), (dy/dt=3t^2-1=11), so (dy/dx=11/4). **(d).** (L(x)=1+x), so (e^{0.1}\approx1.1); this is a local approximation, not exact.
**T03(a).** Let sides x and 10−x, 0<x<10. (A(x)=x(10-x)); (A'=10-2x=0) at x=5; (A''=-2<0), so maximum area is 25 square units. **(b).** Integral of x−x² from 0 to1 is 1/6. **(c).** Work (=\int_0^2 3x^2dx=[x^3]_0^2=8) joules. **(d).** Integral is 2; average value (=2/(2-0)=1).
**T04(a).** (sum1/n^2) converges by p-series (p=2); (sum1/n) diverges (p=1). **(b).** Ratio (u_{n+1}/u_n=(n+1)/(3n)\to1/3<1); converges. **(c).** (T_2(x)=1+x+x^2/2). **(d).** (int_1^\infty x^{-2}dx=1); (int_1^b1/x dx=\ln b\to\infty), so diverges.

Self-check each limit's one-sided values and function value; derivative chain factors and implicit restrictions; model domain and units; convergence-test hypotheses; Taylor centre/degree; and improper-integral limits.

## 7. Verification, reproducibility and safety
All worked results were checked algebraically. The optimisation derivative, area, work units, ratio-test limit and improper-integral limits were recalculated. No software or laboratory is required. Independent subject review remains outstanding.

## 8. Placement and coverage
Entry readiness is embedded before U01-S01. Formative A-MTH-103-F-U01 occurs during the unit. A-MTH-103-U-U01 follows U01 and samples all four outcomes and all eight sessions, including S01. A separate cross-unit cumulative assessment is not applicable because the course has one unit.

## 9. Quality control and record
All four course outcomes are mapped and raw marks total 100. The unit assessment doubles as the whole-course final instrument under the single-unit exception. Formal Academic, Curriculum, Pedagogical, Assessment and Technical audits remain outstanding. Version 0.1.0 / developing; 2026-12-05.

---

**Assessment acceptance check:** All outcomes, marks, solutions and self-check criteria are present. AI does not grade.
