# Assignment 3 — Data-Flow Diagrams

[← Laboratory index](../../docs/laboratory-index.md) · [← Repository overview](../../README.md)

**Source:** supplied laboratory handout, page 8.<br>
**Case study:** the XYZ Institute OSRS from Assignment 2.

## Level 0 — context diagram

The source presents process **0, Online student registration system**, and three external entities:

- **Student:** sends “Registration, course selection”; receives “Confirmation, status”.
- **Admin:** sends “Course setup, fees”; receives “Reports”.
- **Faculty:** receives “Class list”.

![Context DFD for the OSRS.](../../assets/diagrams/dfd-level-0.svg)

Editable file: [`dfd-level-0.drawio`](../../assets/source/dfd-level-0.drawio).

## Level 1 — process decomposition

| Process | Source label |
|---|---|
| 1.1 | Register student |
| 1.2 | Manage enrollment |
| 1.3 | Process payment |
| 1.4 | Generate reports |

| Store | Source label |
|---|---|
| D1 | Student DB |
| D2 | Course DB |
| D3 | Payment DB |

The redrawn figure uses these source-labelled data flows and directions, based on the visible arrowheads:

| From | To | Label |
|---|---|---|
| Student | 1.1 Register student | Personal details |
| 1.1 Register student | Student | Confirmation |
| Student | 1.2 Manage enrollment | Course selection |
| 1.2 Manage enrollment | Student | Enrollment status |
| Admin | 1.2 Manage enrollment | Course offerings |
| 1.1 Register student | D1 Student DB | Student record |
| D1 Student DB | 1.4 Generate reports | Student data |
| 1.2 Manage enrollment | D2 Course DB | Course data |
| Student | 1.3 Process payment | Payment details |
| 1.3 Process payment | Student | Receipt |
| 1.3 Process payment | D3 Payment DB | Payment record |
| D3 Payment DB | 1.4 Generate reports | Payment data |
| 1.4 Generate reports | Admin | Reports |
| 1.4 Generate reports | Faculty | Class list |

![Level 1 DFD for OSRS with the source's four processes, three stores, external entities, and labelled flows.](../../assets/diagrams/dfd-level-1.svg)

Editable file: [`dfd-level-1.drawio`](../../assets/source/dfd-level-1.drawio).

## Reading notes

The handout depicts Student and Admin at more than one position in the level 1 view. The redraw retains repeated external-entity instances to match the page's layout and does not imply they are separate user roles. Where the source groups paired labels (“Personal details / confirmation” and “Payment details / receipt”), the redraw separates them into oppositely directed labelled arrows for legibility. The visible data-store/report flows are retained; no additional process or entity is inferred.

## Viva questions

**Q1. What does a context (level 0) DFD show?**<br>
The source's level 0 view shows the system as process 0 and its external entities with named boundary data flows.

**Q2. Name the three level 0 external entities.**<br>
Student, Admin, and Faculty.

**Q3. What flows does the Student exchange with process 0?**<br>
The Student sends “Registration, course selection” and receives “Confirmation, status”.

**Q4. What flows connect Admin and process 0?**<br>
Admin sends “Course setup, fees” and receives “Reports”.

**Q5. What are the four level 1 process numbers and names?**<br>
1.1 Register student; 1.2 Manage enrollment; 1.3 Process payment; 1.4 Generate reports.

**Q6. Name the three data stores.**<br>
D1 Student DB, D2 Course DB, and D3 Payment DB.

**Q7. What information is sent from Generate reports to Faculty?**<br>
The source labels the flow “Class list”.

**Q8. Does the DFD prove an implementation or database schema?**<br>
No. It is a source-derived analysis diagram; the repository contains no implemented system or schema.

## Source note

DFD boundaries and labels are transcribed from the Assignment 3 page. The diagram is an educational redraw, not a claim that the source has defined all data structures or validated the process decomposition.
