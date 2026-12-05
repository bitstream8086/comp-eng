# MTH-201 — Unit and final assessment U01: Multivariable and vector calculus

**Template:** Approved Assessment Specification Template v1.0.0  
**Course:** MTH-201 — Multivariable and Vector Calculus  
**Version and status:** 0.1.0 / developing  
**Assessment ID:** A-MTH-201-U-U01  
**Unit/session:** U01; all recorded U01 sessions.

## 1. Purpose and classification
Assess multivariable differentiation, vector calculus, multiple integration and interpretation of mathematical models. This single-unit assessment is also the final course assessment. **Marks:** 100. **Course weighting:** 100%.

## 2. Outcome mapping

| Task | Course outcome | Unit outcome | Performance |
|---|---|---|---|
| T01 | LO-01 | U01-LO-01 | Analyse multivariable functions and partial derivatives |
| T02 | LO-01 | U01-LO-01 | Apply gradients and directional derivatives |
| T03 | LO-02 | U01-LO-02 | Set up and evaluate multiple integrals |
| T04 | LO-02 | U01-LO-02 | Analyse vector fields and integral theorems |

## 3. Task brief
1. For \(f(x,y)=x^2y+3xy^2\), find the first partial derivatives, second partial derivatives and classify the stationary point at (0,0). (20)
2. For \(g(x,y)=x^2+xy+y^2\), calculate the gradient at (1,2), find the directional derivative in the direction (3,4), and explain why the direction vector must be normalised. (20)
3. Evaluate the volume integral under \(z=4-x-y\) over \(x\geq0,\ y\geq0,\ x+y\leq2\), showing the region and integration bounds. (20)
4. For \(\mathbf F=(x^2,xy)\), calculate divergence and scalar curl in two dimensions; interpret what each local quantity represents. (15)
5. State the hypotheses and meanings of Green's theorem and the divergence theorem, and identify one situation in which each changes a boundary integral into an integral over a region. (15)
6. Explain how coordinate choice and Jacobian factors affect a double or triple integral, using a polar-coordinate example. (10)

## 4. Required evidence
EVID-MTH201-01 derivative/stationary-point working; EVID-MTH201-02 gradient/directional derivative; EVID-MTH201-03 region and multiple-integral evaluation; EVID-MTH201-04 divergence/curl; EVID-MTH201-05 theorem assumptions and application; EVID-MTH201-06 coordinate/Jacobian explanation.

## 5. Marks and evaluation criteria

| Task | Marks |
|---|---:|
| T01 | 20 |
| T02 | 20 |
| T03 | 20 |
| T04 | 15 |
| T05 | 15 |
| T06 | 10 |
| **Total** | **100** |

Method marks require correct derivatives, bounds, assumptions and interpretation. Complete = mathematically valid and appropriately justified; Partial = a sound method with a material gap; Not demonstrated = absent or invalid reasoning. No universal pass threshold is imposed.

## 6. Answer key, solution and self-check
1. \(f_x=2xy+3y^2\), \(f_y=x^2+6xy\); second derivatives are \(f_{xx}=2y\), \(f_{xy}=2x+6y\), \(f_{yy}=6x\). At (0,0) the Hessian is the zero matrix, so the second-derivative test is inconclusive; do not claim a classification from that test.
2. \(\nabla g=(2x+y,x+2y)\); at (1,2), gradient is (4,5). Unit direction is (3/5,4/5), so derivative is \(4(3/5)+5(4/5)=32/5\).
3. \(\int_0^2\int_0^{2-x}(4-x-y)\,dy\,dx=4\). The triangular region must be represented correctly.
4. Divergence is \(2x+y\); scalar curl is \(\partial(xy)/\partial x-\partial(x^2)/\partial y=y\).
5. Green's theorem relates circulation or flux around a positively oriented simple closed plane curve to a double integral over its region. The divergence theorem relates outward flux through a closed surface to the triple integral of divergence over the enclosed volume. State smoothness/regularity conditions appropriate to the vector field and region.
6. In polar coordinates \(dA=r\,dr\,d\theta\); omitting the Jacobian factor r changes the integral. State the transformed region and variable limits.

Self-check second derivative classification (do not overstate an inconclusive test), unit-vector normalisation, bounds, orientation, theorem hypotheses and Jacobian factors.

## 7. Verification and reproducibility
The derivative expressions, directional derivative, and stated divergence/curl were checked analytically. The volume integral in T03 is 4. The T01 stationary-point test is deliberately identified as inconclusive. Independent subject review remains outstanding.

## 8. Placement
Entry readiness is embedded before U01. Formative A-MTH-201-F-U01 occurs during the unit. A-MTH-201-U-U01 follows U01 and samples all unit/course outcomes. The one-unit exception means a separate cumulative instrument is not applicable.

## 9. Quality control and record
Both outcomes are mapped. Raw marks total 100. Formal Academic, Curriculum, Pedagogical, Assessment and Technical audits remain outstanding. Version 0.1.0 / developing; 2026-12-05.

---

**Assessment acceptance check:** Whole-course coverage, worked answers, 100 marks and self-check criteria are supplied. AI does not grade.
