# Requirement and model traceability

[← Repository overview](../README.md)

**Status definition:** “Documented” means transcribed or redrawn in this repository with a source-page reference. It does not mean implemented, verified against stakeholders, tested, approved, or deployed.

## Case A — Online Exam Registration System

| Source item | Source page | Repository location | Documentation status |
|---|---:|---|---|
| Problem statement and functional R1–R6 | 1–2 | [Assignment 1](../assignments/01-problem-statement/README.md) | Documented |
| Qualitative non-functional/data requirements | 2 | [Assignment 1](../assignments/01-problem-statement/README.md) | Documented; source supplies no numeric targets for this case |
| STUDENT, EXAM, RESULT ER model | 9 | [Assignment 4](../assignments/04-entity-relationship-diagram/README.md), [SVG](../assets/diagrams/exam-registration-er.svg) | Labels/cardinalities documented; double-ellipse semantics unspecified in source |
| SCM platform baseline | 10 | [Assignment 5](../assignments/05-configuration-and-risk-management/README.md) | Historical values documented; no current compatibility claim |
| Known/unknown risk examples and controls | 10–12 | [Assignment 5](../assignments/05-configuration-and-risk-management/README.md) | Lists documented; no individual risk scoring/owners in source |
| Risk rating key and 3×4 matrix | 12 | [Assignment 5](../assignments/05-configuration-and-risk-management/README.md), [SVG](../assets/diagrams/risk-matrix.svg) | Values/actions documented; no formula for scoring named risks |
| UML use cases and visible links | 13 | [Assignment 6](../assignments/06-uml-use-case-diagram/README.md), [SVG](../assets/diagrams/exam-registration-use-case.svg) | Visible links documented; one inter-use-case line has no relationship type |

## Case B — XYZ Institute OSRS

| Source item | Source page | Repository location | Documentation status |
|---|---:|---|---|
| Case-study narrative and functional R1–R7/priorities | 3–5 | [Assignment 2](../assignments/02-software-requirements-specification/README.md) | Documented; R1–R6 High, R7 Medium |
| Performance, security, quality, data, and design constraints | 6–7 | [Assignment 2](../assignments/02-software-requirements-specification/README.md) | Source values transcribed; no system test evidence |
| Level 0/level 1 data-flow diagrams | 8 | [Assignment 3](../assignments/03-data-flow-diagram/README.md), [Level 0 SVG](../assets/diagrams/dfd-level-0.svg), [Level 1 SVG](../assets/diagrams/dfd-level-1.svg) | Entities/processes/stores/labels documented; grouped reciprocal flows rendered as two directed arrows |

## Identity and non-claims

Requirement IDs are scoped to their assignment/case study. “R1” in Assignment 1 (exam registration) is not “R1” in Assignment 2 (OSRS), and the identifiers must not be merged. The registration/fee targets from OSRS are not attributed to the exam-registration case. All statuses in this register describe documentation only; there is no implementation, test, approval, or deployment evidence in this repository.
