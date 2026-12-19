<div align="center">

# Software Engineering Laboratory – Semester V | Adamas University

**A source-grounded study of requirements, data-flow and data modelling, configuration planning, risk assessment, and use-case modelling.**

[![Documentation checks](https://github.com/student-SouravPatra/software-engineering-lab-semester-v-adamas-university/actions/workflows/documentation-check.yml/badge.svg)](https://github.com/student-SouravPatra/software-engineering-lab-semester-v-adamas-university/actions/workflows/documentation-check.yml)
[![PDF: 13 pages](https://img.shields.io/badge/source%20document-13%20pages-52616b.svg)](documents/software-engineering-lab.pdf)
[![Diagrams: SVG + editable](https://img.shields.io/badge/diagrams-5%20SVG%20%2B%205%20editable-267b68.svg)](assets/)
![Software Engineering](https://img.shields.io/badge/Software%20Engineering-1a4d2e?style=flat-square)
![Semester V](https://img.shields.io/badge/Semester-V-315b73?style=flat-square)
![Adamas University](https://img.shields.io/badge/Adamas-University-7a4e2d?style=flat-square)
![UML](https://img.shields.io/badge/UML-4a4e69?style=flat-square)
![System Design](https://img.shields.io/badge/System%20Design-267b68?style=flat-square)
![Documentation](https://img.shields.io/badge/Documentation-52616b?style=flat-square)

</div>

> **Scope note.** This is a documentation and modelling repository based on the supplied laboratory handout. It does not contain an implemented or deployed registration application, and it does not claim that any system has been tested. The source distinguishes two case studies: an **Online Exam Registration System** and the **XYZ Institute Online Student Registration System (OSRS)**.

## Table of contents

1. [Overview](#01-overview)
2. [Academic Information](#02-academic-information)
3. [Learning Objectives](#03-learning-objectives)
4. [Project Overview](#04-project-overview)
5. [Laboratory Index](#05-laboratory-index)
6. [System Actors](#06-system-actors)
7. [Problem Statement](#07-problem-statement)
8. [Functional Requirements](#08-functional-requirements)
9. [Non-Functional Requirements](#09-non-functional-requirements)
10. [Software Requirements Specification](#10-software-requirements-specification)
11. [Data Flow Diagrams](#11-data-flow-diagrams)
12. [Entity-Relationship Diagram](#12-entity-relationship-diagram)
13. [Software Configuration Management](#13-software-configuration-management)
14. [Risk Management](#14-risk-management)
15. [Risk Assessment Matrix](#15-risk-assessment-matrix)
16. [UML Use Case Diagram](#16-uml-use-case-diagram)
17. [Requirements Traceability](#17-requirements-traceability)
18. [Technologies and Tools](#18-technologies-and-tools)
19. [Repository Structure](#19-repository-structure)
20. [How to Use This Repository](#20-how-to-use-this-repository)
21. [Learning Outcomes](#21-learning-outcomes)
22. [Technical Glossary](#22-technical-glossary)
23. [References](#23-references)
24. [Author](#24-author)
25. [Academic Disclaimer](#25-academic-disclaimer)

## 01. Overview

The repository reorganizes a 13-page laboratory handout into six navigable assignment notes, five accessible vector diagrams, editable Draw.io models, a glossary, notation guide, source traceability, and the original handout in a publication-safe path. The diagrams are redrawn from the handout's labels and visible connections; they are not screenshots.

## 02. Academic Information

The material is intended for study and review of software-engineering analysis artefacts. It documents stated requirements and models; it does not add a codebase, database schema, deployment, operational controls, or evidence of implementation. Recommendations added for clarity are explicitly labelled as editorial or further-reading notes, not as requirements from the handout.

## 03. Learning Objectives

| Start here | What it contains |
|---|---|
| [Assignment index](docs/laboratory-index.md) | Six assignments, source page ranges, and case-study boundaries |
| [Requirements glossary](docs/glossary.md) | Concise definitions used in the notes |
| [Traceability](docs/requirements-traceability.md) | Requirement IDs and evidence locations, without invented completion claims |
| [Notation guide](docs/diagram-notation.md) | Symbols and reading conventions for the five diagrams |
| [Source handout](documents/software-engineering-lab.pdf) | The preserved 13-page PDF |
| [Editable diagrams](assets/source/) | Draw.io XML files corresponding to the SVG figures |

## 04. Project Overview

This repository documents the **Online Examination Registration System** as the main exam-registration case study and the separate **XYZ Institute of Technology Online Student Registration System (OSRS)** used in the SRS and DFD assignments. The project demonstrates requirements engineering, SRS analysis, process modelling, conceptual data modelling, configuration planning, risk analysis, UML modelling, and technical documentation.

## 05. Laboratory Index

| Assignment | Topic | Source pages | Case study |
|---|---|---:|---|
| [1](assignments/01-problem-statement/README.md) | Problem statement and requirements R1–R6 | 1–2 | Online Exam Registration System |
| [2](assignments/02-software-requirements-specification/README.md) | OSRS SRS and requirements R1–R7 | 3–7 | XYZ Institute Online Student Registration System |
| [3](assignments/03-data-flow-diagram/README.md) | Context and level 1 DFDs | 8 | OSRS |
| [4](assignments/04-entity-relationship-diagram/README.md) | Chen ER model | 9 | Online Exam Registration System |
| [5](assignments/05-configuration-and-risk-management/README.md) | SCM baseline and risk management | 10–12 | Online Exam Registration System |
| [6](assignments/06-uml-use-case-diagram/README.md) | UML use-case diagram | 13 | Online Exam Registration System |

## 06. System Actors

Treat the handout as the authority for what it states. Each assignment note records its source pages, preserves requirement identifiers and numerical values, and separates the handout's claims from interpretation. The generated vector figures are easier to inspect at different sizes; the accompanying Draw.io files are editable. See [traceability](docs/requirements-traceability.md) before treating a statement as verified or complete.

## 07. Problem Statement

The first case describes students creating accounts, signing in, selecting examinations and subjects, viewing exam details, checking registration status, and administrators managing student, subject, examination, and registration records. Its functional identifiers are **R1 New Student Registration, R2 Student Login, R3 Exam Registration, R4 View Exam Details, R5 Check Registration Status, and R6 Admin Management**. The handout also names performance, security, availability, usability, and database requirements without assigning them IDs. Full notes and viva questions: [Assignment 1](assignments/01-problem-statement/README.md).

## 08. Functional Requirements

The separate XYZ Institute OSRS case defines **R1 New Student Registration, R2 Student Login, R3 Search Course, R4 Register for a Course, R5 Drop a Course, R6 Fee Payment** (all High), and **R7 View/Download Registration Slip** (Medium). Its rules include current-semester offering, seat capacity, timetable clashes, prerequisites, per-programme course/credit limits, a 15-day drop assumption, fee confirmation, and student verification. See [Assignment 2](assignments/02-software-requirements-specification/README.md).

## 09. Non-Functional Requirements

The source specifies 24×7 accessibility except scheduled maintenance; at least 500 concurrent students; average student-facing response time no more than 3 seconds under normal load; at least 99% uptime during registration; daily backups; persistent semester history; concurrent writes that prevent seat overselling; latest two versions of Chrome, Firefox, Edge, and Safari; HTML5; and integration with the existing Student Database/ERP. It also specifies authenticated access and no plaintext passwords or card-data storage by OSRS. These are source requirements, not measured system properties.

## 10. Software Requirements Specification

The XYZ Institute of Technology OSRS is specified separately in [Assignment 2](assignments/02-software-requirements-specification/README.md). It defines R1–R7, priorities, course rules, interfaces, quality requirements, and verification considerations.

## 11. Data Flow Diagrams

The context diagram shows process **0, Online student registration system**, with Student, Admin, and Faculty external entities. The labelled flows are Student → system: “Registration, course selection”; system → Student: “Confirmation, status”; Admin → system: “Course setup, fees”; system → Admin: “Reports”; and system → Faculty: “Class list.” [Open the SVG](assets/diagrams/dfd-level-0.svg) or [editable source](assets/source/dfd-level-0.drawio).

![Context DFD for the OSRS, showing Student, Admin, and Faculty around process 0 with the source-labelled flows.](assets/diagrams/dfd-level-0.svg)

### Level 1 DFD

The decomposition contains processes **1.1 Register student**, **1.2 Manage enrollment**, **1.3 Process payment**, and **1.4 Generate reports**, with stores **D1 Student DB**, **D2 Course DB**, and **D3 Payment DB**. The diagram retains the repeated Student and Admin entities as drawn in the handout and shows only its labelled links; see the [notation guide](docs/diagram-notation.md) for arrow directions and ambiguities. [Open the SVG](assets/diagrams/dfd-level-1.svg) or [editable source](assets/source/dfd-level-1.drawio).

![Level 1 OSRS DFD with four numbered processes, three data stores, and the labelled source flows.](assets/diagrams/dfd-level-1.svg)

## 12. Entity-Relationship Diagram

The Online Exam Registration System ER figure contains only **STUDENT**, **EXAM**, and **RESULT**. Student and Exam have a many-to-many **REGISTERS** relationship with **RegDate**; Student and Result are connected by **OBTAINS** (1:N); Exam and Result by **GENERATES** (1:N). The source marks StudentID, Email, ExamCode, and ResultID with double ellipses; the model preserves those marks without inferring their semantics. [SVG](assets/diagrams/exam-registration-er.svg) · [editable Draw.io](assets/source/exam-registration-er.drawio).

![Chen ER model for the Online Exam Registration System, preserving the three entities, attributes, relationship names, and cardinalities.](assets/diagrams/exam-registration-er.svg)

## 13. Software Configuration Management

The stated historical baseline is Windows 7/10, J2EE front end, MySQL Server back end, NetBeans IDE, i3 or higher processor, 4 GB RAM, and 500 GB hard disk. These are transcribed as source-era requirements, not endorsed as current platform advice. See [Assignment 5](assignments/05-configuration-and-risk-management/README.md).

## 14. Risk Management

The source lists seven known risks (staffing issues, server failure, payment failure, incorrect student details, software bugs, security issues, database errors) and six unknown-risk examples (natural disasters, unexpected cyber attacks, power failure, unexpected server breakdown, epidemic or pandemic, network outages). It proposes six prevention/control measures. The source does not assign individual risks likelihood, severity, owners, or scores; this repository does not invent them.

### Risk Rating Key

| Rating | Range | Source action |
|---|---:|---|
| Low | 0–2 | OK TO PROCEED |
| Medium | 3–6 | TAKE MITIGATION EFFORTS |
| High | 7–10 | SEEK SUPPORT |
| Extreme | 11–12 | PLACE EVENT ON HOLD |

The source matrix uses likelihood rows (Improbable, Possible, Probable) and severity columns (Acceptable, Tolerable, Undesirable, Intolerable). Exact cell values and source descriptions appear in [Assignment 5](assignments/05-configuration-and-risk-management/README.md).

## 15. Risk Assessment Matrix

The figure reproduces the source's 3×4 values and Low/Medium/High/Extreme categories, including its green, yellow, orange, and red grouping. Color is supplementary: each cell also has readable text and a numeric value. [Accessible SVG](assets/diagrams/risk-matrix.svg) · [editable Draw.io](assets/source/risk-matrix.drawio).

![Risk matrix with Improbable, Possible, and Probable likelihood rows and four severity columns; numeric values and rating words are shown in each cell.](assets/diagrams/risk-matrix.svg)

## 16. UML Use Case Diagram

The boundary is **Online Exam Registration System**. Actors are Student, Admin, and Payment Gateway. Use cases are Register, Login, Apply for Exam, Make Payment, Reschedule Exam, View Result, Download Admit Card, Verify Registration, Upload Result, Approve / Reject Payment, Manage Exam, and Generate Admit Card. The diagram preserves observed connections, including the unlabeled Make Payment–Generate Admit Card line; no `include`/`extend` semantics are inferred. [SVG](assets/diagrams/exam-registration-use-case.svg) · [editable Draw.io](assets/source/exam-registration-use-case.drawio).

![Online exam registration use-case diagram with Student, Admin, and Payment Gateway actors and source-labelled use cases.](assets/diagrams/exam-registration-use-case.svg)

## 17. Requirements Traceability

**Assignment 1, 4, 5, and 6** concern the Online Exam Registration System. **Assignment 2 and 3** concern the XYZ Institute OSRS. Their similar student-registration terminology does not make them one system: OSRS is course enrollment with prerequisite, capacity, timetable, fee, and semester-slip rules; the exam-registration case concerns examination/subject registration and its management. Cross-assignment trace links are explicitly marked as contextual rather than shared system requirements.

## 18. Technologies and Tools

The repository uses Markdown, HTML tables and centred layout, SVG, Draw.io XML, Python for local validation, and GitHub Actions for read-only documentation checks. UML, DFD, and ER concepts follow the source terminology and are explained separately in the notation guide.

## 19. Repository Structure

The [traceability register](docs/requirements-traceability.md) maps each source requirement group to its assignment note and source pages. It reports documentation status only: no requirement is marked implemented, tested, approved, or deployed. Any ambiguity or improvement is recorded separately from the source statement.

## 20. How to Use This Repository

The [notation guide](docs/diagram-notation.md) explains DFD external entities, processes, stores, labelled arrows; Chen entities, relationships, attributes, double ellipses, and cardinalities; risk-matrix axes; and UML actor/use-case associations. Figures are clean vector redraws for accessibility and editing. A drawn connection is reproduced as evidence, not asserted to be a complete or validated design.

## 21. Learning Outcomes

The repository supports study of requirement elicitation, requirement prioritisation, SRS structure, DFD decomposition, Chen ER modelling, software configuration management, risk assessment, UML use-case modelling, traceability, and source-faithful technical documentation.

## 22. Technical Glossary

Definitions are provided in [docs/glossary.md](docs/glossary.md).

## 23. References

The handout contains source-era technology and some ambiguous or underspecified modelling details. In particular, its DFD repeats external entities at level 1; its UML contains a line from Make Payment to Generate Admit Card without an indicated UML relationship type; and its risk matrix rates categories but does not score the named risks. These points are preserved and disclosed, not silently corrected. Source inconsistencies and clearly separated clarification opportunities are in the [editorial review](docs/editorial-review.md), [Assignment 5](assignments/05-configuration-and-risk-management/README.md), [Assignment 6](assignments/06-uml-use-case-diagram/README.md), and [traceability](docs/requirements-traceability.md).

### Privacy and Provenance

The published PDF is the supplied 13-page handout copied byte-for-byte; page 1 is assignment content, not an index. The original top-level input file is excluded from Git, and only the single curated copy under `documents/` is publishable. The PDF metadata dictionary is empty, the document has no annotations, and the extracted page text contains no email addresses or phone numbers. It does retain an embedded Content Credentials manifest naming an automated content generator. No university endorsement or repository license is claimed. See [references and provenance](docs/references.md).

### Repository Layout

```text
.
├── assignments/       # Six assignment notes and viva Q&A sets
├── diagrams/
│   ├── drawio/        # Editable Draw.io source for five figures
│   └── svg/           # Accessible vector figures embedded in the notes
├── docs/              # Index, glossary, notation, references, traceability
├── documents/         # One publication-safe copy of the source PDF
├── scripts/           # Standard-library documentation validation
└── .github/workflows/ # Lightweight documentation checks
```

### Documentation Quality Checks

Run `python scripts/validate_docs.py` from the repository root. The standard-library checker verifies local Markdown links and image targets, XML well-formedness of SVG and Draw.io files, the five diagram-source pairs, and the six assignment notes with eight viva questions apiece. A GitHub Actions workflow runs the same check on pushes and pull requests. This checks documentation packaging; it does not test a registration system.

## 24. Author

**Sourav Patra**<br>
School of Engineering and Technology<br>
B.Tech in Computer Science and Engineering (Artificial Intelligence and Machine Learning)<br>
Semester V — Adamas University

## 25. Academic Disclaimer

The supplied PDF is the primary source for assignment facts and is cited by page in the assignment notes. Contemporary explanatory references, kept separate from historical requirements, are listed in [References](docs/references.md); links point to standards bodies or primary technical documentation.
