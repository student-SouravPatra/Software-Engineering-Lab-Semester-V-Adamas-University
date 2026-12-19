# Assignment 2 — Online Student Registration System (OSRS)

[← Laboratory index](../../docs/laboratory-index.md) · [← Repository overview](../../README.md)

**Source:** supplied laboratory handout, pages 3–7.<br>
**Case study:** XYZ Institute of Technology's semester-wise course registration system. It is separate from the Online Exam Registration System in Assignments 1 and 4–6.

## Case-study scope

OSRS serves students, faculty advisors, and administrative/registrar staff. Visitors may browse offered courses. A currently enrolled student can register for or drop courses, view a class timetable, and download a confirmed registration slip. The registrar can add or remove courses. The web application is described as HTML5 and accessible on the institute LAN and over the Internet. The source says confidential data such as passwords and fee-payment details must not be stored in plain text.

## Functional requirements and priority

| ID | Requirement | Priority | Source summary |
|---|---|---|---|
| R1 | New Student Registration | High | An admitted student registers; a unique student ID/roll number and password are provided. Already-registered students must not register again. |
| R2 | Student Login | High | A registered student signs in using roll number and password to reach the dashboard. |
| R3 | Search Course | High | Search by course code, course title, or department/faculty; see whether the current-semester course is offered and whether a seat is available. |
| R4 | Register for a Course | High | Register only for an offered course with a seat, no timetable clash, and satisfied prerequisites; enforce the applicable semester course/credit cap. |
| R5 | Drop a Course | High | Drop before the institute-notified final date, assumed by the source to be 15 days from semester commencement; update the student's registration record and course enrolment count. |
| R6 | Fee Payment | High | Compute semester fees from registered courses/credits; use the approved third-party payment gateway. Registration is confirmed only after successful payment. |
| R7 | View/Download Registration Slip | Medium | After confirmation/payment, view or download a system-generated slip listing registered courses. |

### Source rules and historical details

- The source assumes a semester cap of **five courses (24 credits) for undergraduate students** and **four courses (18 credits) for postgraduate students**.
- Registration eligibility includes current-semester offering, available seats, no timetable clash, and cleared/satisfied prerequisites.
- The source assumes the last course-drop date is **15 days from commencement of the semester**.
- The security-question recovery flow appears in the source: after three consecutive incorrect passwords, present the student's security question; a correct answer causes a new password to be sent to the registered email; an incorrect answer blocks the account until the registrar's office reactivates it. This is retained as historical source material, not endorsed as current security guidance.
- A new student must be an admitted student; the system should distinguish registered from non-registered students and prevent duplicate self-registration.

## Non-functional requirements and constraints

| Category | Requirement stated in the handout |
|---|---|
| Performance/access | Accessible 24×7 except scheduled maintenance; at least **500** students concurrently, especially after registration opens; average student-facing search/register/drop response no more than **3 seconds under normal load**. |
| Security | Access restricted to valid, currently enrolled students, faculty advisors, and registrar staff through authenticated login; database stores no plaintext password, only a hashed value; payments go through a secure **PCI-DSS-compliant third-party gateway**; OSRS does not store card details. |
| Usability | A first-year student should be able to complete registration without external help. |
| Reliability | At least **99% uptime during the registration period**. |
| Maintainability | Modular; registrar can add a course or department without code-level changes. |
| Portability | Render correctly across desktop and mobile browsers. |
| Database | Preserve every student's registration history across semesters; back up daily; support concurrent writes so simultaneous registration cannot oversell limited seats. |
| Design constraints | Web application; latest two versions of Chrome, Firefox, Edge, and Safari; HTML5; integration with the existing Student Database/ERP for admission and academic-record validation. |

The 24×7 accessibility statement and 99% registration-period uptime target are both retained as separately worded source requirements; the source does not reconcile their measurement windows.

## Viva questions

**Q1. What does OSRS stand for, and which institution is named?**<br>
Online Student Registration System for XYZ Institute of Technology.

**Q2. Which users and visitor capabilities does the case describe?**<br>
Students, faculty advisors, and administrative/registrar staff use the system; any website visitor may browse the course list, while registration, dropping, and academic-record viewing are restricted to valid currently enrolled students.

**Q3. What are the course-search keys in R3?**<br>
Course code, course title, and department/faculty offering the course.

**Q4. State the two course/credit caps.**<br>
The source assumes five courses or 24 credits per semester for undergraduates, and four courses or 18 credits for postgraduates.

**Q5. What checks gate course registration?**<br>
The course must be offered in the current semester, have an available seat, not clash with an already registered course, and have satisfied prerequisites; the student must also remain within the stated programme cap.

**Q6. What is the source's assumed course-drop deadline?**<br>
Any time before the institute-notified last date, assumed to be 15 days from semester commencement.

**Q7. When is a registration treated as confirmed?**<br>
Only after the corresponding fee payment succeeds through the approved third-party payment gateway.

**Q8. What response-time and concurrency targets are stated?**<br>
At least 500 concurrent students and average response no more than 3 seconds for student-facing search/register/drop operations under normal load.

**Q9. How does the source constrain payment and password data?**<br>
It requires hashed rather than plaintext passwords, routes payment through a secure PCI-DSS-compliant third-party gateway, and says OSRS itself should not store card details.

**Q10. What browser and integration constraints are listed?**<br>
Latest two versions of Chrome, Firefox, Edge, and Safari; HTML5; and integration with the institute's Student Database/ERP to validate admission and academic records.

## Editorial notes

“Latest two versions” is a moving browser-support rule, not a fixed version list. The source's security-question recovery procedure is transcribed for fidelity and is not presented as modern best practice; see [References](../../docs/references.md). No OSRS code, integration, or performance test is included here.
