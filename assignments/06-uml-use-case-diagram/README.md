# Assignment 6 — UML Use-Case Diagram

[← Laboratory index](../../docs/laboratory-index.md) · [← Repository overview](../../README.md)

**Source:** supplied laboratory handout, page 13.<br>
**Case study:** Online Exam Registration System.

## System boundary, actors, and use cases

The source boundary is titled **Online Exam Registration System**.

**Actors:** Student, Admin, Payment Gateway.

**Use cases:** Register; Login; Apply for Exam; Make Payment; Reschedule Exam; View Result; Download Admit Card; Verify Registration; Upload Result; Approve / Reject Payment; Manage Exam; Generate Admit Card.

## Connections retained from the source

| Actor or use case | Directly connected use cases in the source figure |
|---|---|
| Student | Register; Login; Apply for Exam; Make Payment; Reschedule Exam; View Result; Download Admit Card |
| Admin | Verify Registration; Upload Result; Approve / Reject Payment; Manage Exam |
| Payment Gateway | Generate Admit Card |
| Make Payment | A line is drawn to Generate Admit Card |

The last line joins two use cases but has no `<<include>>`, `<<extend>>`, or other relationship label in the source. It is preserved as an unlabeled association line, not interpreted as valid UML semantics. The source shows no Student connection to Generate Admit Card and no direct Payment Gateway connection to Make Payment; those links are not added.

![Online Exam Registration System use-case diagram preserving the source actors, use cases, and observed connections.](../../assets/diagrams/exam-registration-use-case.svg)

Editable file: [`exam-registration-use-case.drawio`](../../assets/source/exam-registration-use-case.drawio).

## Editorial observation

The figure is treated as a transcription of the handout, not a conformance-checked UML model. In particular, its Payment Gateway association with Generate Admit Card and the untyped Make Payment–Generate Admit Card line are reproduced with a note rather than silently altered.

## Viva questions

**Q1. What system is inside the use-case boundary?**<br>
The Online Exam Registration System.

**Q2. Which actors are shown?**<br>
Student, Admin, and Payment Gateway.

**Q3. Name four Student use cases.**<br>
Register, Login, Apply for Exam, and Make Payment; the source also connects Student to Reschedule Exam, View Result, and Download Admit Card.

**Q4. What administrative use cases are shown?**<br>
Verify Registration, Upload Result, Approve / Reject Payment, and Manage Exam.

**Q5. Which actor is connected to Generate Admit Card in the source figure?**<br>
Payment Gateway.

**Q6. Is Student connected directly to Generate Admit Card?**<br>
No such direct connection is drawn in the source figure, so the redraw does not add one.

**Q7. What is unusual about the Make Payment–Generate Admit Card line?**<br>
The source draws a line between those use cases but does not label it as an include, extend, or other UML relationship.

**Q8. Why retain a questionable connection?**<br>
To preserve evidence of the original diagram while clearly distinguishing transcription from UML interpretation.

## Source note

The SVG is an accessible redraw of the supplied page, and the Draw.io file retains the same observed connections for editing. Neither is represented as an approved or validated design.
