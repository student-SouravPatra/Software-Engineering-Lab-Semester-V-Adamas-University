# Notation and diagram conventions

[← Repository overview](../README.md)

These conventions explain how to read the five vector redraws. The redraws preserve source labels and visible connections; they are not completeness or correctness certifications.

## Data-flow diagrams

- **External entity:** a rectangle outside the system's process decomposition, such as Student, Admin, or Faculty.
- **Process:** a numbered circle/rounded process in the source, labelled 0 or 1.1–1.4.
- **Data store:** a paired-line store labelled D1, D2, or D3 and its source name.
- **Arrow:** a directional data flow; its text is the handout's label. Reciprocal source labels are separated into opposite arrows for readability.
- **Level 0:** one process represents the system boundary.
- **Level 1:** process 0 is decomposed into the four numbered processes. Repeated Student/Admin shapes in the handout remain repeated views of the same role.

The source grouped “Personal details / confirmation” and “Payment details / receipt” beside reciprocal-looking links. The redrawn level 1 DFD makes the direction explicit as Personal details → Register student, Confirmation ← Register student, Payment details → Process payment, and Receipt ← Process payment. This is a legibility interpretation of the visible arrows/labels and is identified in the Assignment 3 notes.

## Chen ER diagram

- **Entity:** rectangle.
- **Relationship:** diamond.
- **Attribute:** ellipse; **RegDate** belongs to REGISTERS in the source.
- **Double ellipse:** copied for StudentID, Email, ExamCode, and ResultID exactly where the source draws it. The source does not explain the notation, so the redraw does not classify the attributes.
- **Cardinality:** the source labels REGISTERS M:N; OBTAINS and GENERATES 1:N. Cardinalities are reproduced, not validated against further business rules.

## Risk matrix

Severity is arranged across four columns (Acceptable, Tolerable, Undesirable, Intolerable); likelihood is arranged down three rows (Improbable, Possible, Probable). Each cell contains its exact source number and category. Rating color is redundant with text and number for accessibility. Actions are shown in the rating key, not repeated in each cell.

## Use-case diagram

- **Actor:** stick figure outside the system boundary.
- **Use case:** ellipse inside the boundary.
- **Association:** a line shown between actor and use case in the handout.
- The source's line between Make Payment and Generate Admit Card is retained, but its relationship type is not labeled; no include/extend semantics are invented.
- Only connections visibly present in the source figure are drawn; missing links are not inferred from expected business behavior.

## Files

Each canonical figure has one SVG in [`../assets/diagrams/`](../assets/diagrams/) and one corresponding editable Draw.io file in [`../assets/source/`](../assets/source/). The SVGs use title/description metadata and text labels so the key meaning is not conveyed by color alone.
