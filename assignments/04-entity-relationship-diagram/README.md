# Assignment 4 — Entity–Relationship Diagram

[← Laboratory index](../../docs/laboratory-index.md) · [← Repository overview](../../README.md)

**Source:** supplied laboratory handout, page 9.<br>
**Case study:** Online Exam Registration System.

## Entities and attributes

| Entity | Attributes shown |
|---|---|
| STUDENT | StudentID, Name, Email |
| EXAM | ExamCode, ExamName, Date |
| RESULT | ResultID, Marks, Grade |

The source draws double ellipses around **StudentID**, **Email**, **ExamCode**, and **ResultID**. The redraw preserves those visual marks; the handout does not explain whether they mean multivalued, candidate, or key attributes. No additional entities or attributes are added.

## Relationships and cardinalities

| Relationship | Endpoints | Source cardinality | Relationship attribute |
|---|---|---|---|
| REGISTERS | STUDENT — EXAM | M:N | RegDate |
| OBTAINS | STUDENT — RESULT | 1:N | None shown |
| GENERATES | EXAM — RESULT | 1:N | None shown |

![Chen-style ER diagram preserving the source entities, attributes, relationship names and cardinalities.](../../assets/diagrams/exam-registration-er.svg)

Editable file: [`exam-registration-er.drawio`](../../assets/source/exam-registration-er.drawio).

## Editorial observation

The handout supplies the shape and labels but no key/constraint definitions or business rules for when a result exists. The model is reproduced as drawn; the redraw does not resolve attribute notation or infer registration/result constraints.

## Viva questions

**Q1. Which case study does this ER diagram model?**<br>
The Online Exam Registration System.

**Q2. What are the three entities?**<br>
STUDENT, EXAM, and RESULT.

**Q3. What attributes are shown for STUDENT?**<br>
StudentID, Name, and Email.

**Q4. What attributes are shown for EXAM?**<br>
ExamCode, ExamName, and Date.

**Q5. What attributes are shown for RESULT?**<br>
ResultID, Marks, and Grade.

**Q6. What is the REGISTERS cardinality and attribute?**<br>
It is M:N between STUDENT and EXAM and has the relationship attribute RegDate.

**Q7. What cardinalities are shown for OBTAINS and GENERATES?**<br>
OBTAINS is 1:N between STUDENT and RESULT; GENERATES is 1:N between EXAM and RESULT.

**Q8. Why does the redraw retain double ellipses without interpreting them?**<br>
The source visually marks four attributes that way but does not define the notation's intended meaning.

## Source note

This is a faithful educational redraw, not a database schema or a validated conceptual model.
