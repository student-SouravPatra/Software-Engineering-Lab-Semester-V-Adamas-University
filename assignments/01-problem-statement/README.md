# Assignment 1 — Online Exam Registration System

[← Laboratory index](../../docs/laboratory-index.md) · [← Repository overview](../../README.md)

**Source:** supplied laboratory handout, pages 1–2.<br>
**Case study:** Online Exam Registration System. This is not the XYZ Institute OSRS case in Assignment 2.

## Problem statement

The proposed system simplifies examination registration. Students can register for examinations, select subjects, submit required details, and check registration status online. An administrator manages student records, examination details, subjects, and registrations.

## Functional requirements

| ID | Requirement | Source description |
|---|---|---|
| R1 | New Student Registration | Students create an account with required personal and academic details. |
| R2 | Student Login | Registered students sign in with student ID and password. |
| R3 | Exam Registration | Students select the examination and register for required subjects. |
| R4 | View Exam Details | Students view exam date, time, subjects, and other examination information. |
| R5 | Check Registration Status | Students check whether registration is successful or pending. |
| R6 | Admin Management | The administrator adds, updates, or removes student, subject, and examination records. |

## Non-functional requirements

The handout identifies five unnumbered quality/data requirements:

- **Performance:** respond quickly and support multiple students at the same time.
- **Security:** store passwords and personal information securely.
- **Availability:** remain available throughout the examination-registration period.
- **Usability:** provide a simple, user-friendly interface.
- **Database:** store student, examination, subject, and registration records securely.

The source does not quantify response time, concurrency, uptime, encryption, or a specific database for this case. Do not import Assignment 2's OSRS targets into these requirements.

## Viva questions

**Q1. What problem does the Online Exam Registration System address?**<br>
It simplifies exam registration by letting students register, select subjects, provide details, and check status online.

**Q2. Who are the primary users named in the problem statement?**<br>
Students and an administrator.

**Q3. What is R1?**<br>
New Student Registration: creating an account with required personal and academic details.

**Q4. How does R2 differ from R1?**<br>
R1 creates a student account; R2 lets an already registered student authenticate with a student ID and password.

**Q5. What can a student do under R3 and R4?**<br>
R3 registers for an examination and required subjects; R4 views exam date, time, subjects, and other exam information.

**Q6. What states are explicitly mentioned by R5?**<br>
Successful and pending registration.

**Q7. What records can an administrator manage under R6?**<br>
Student, subject, and examination records; the problem statement also says the administrator manages registrations.

**Q8. Name the non-functional requirements listed in the handout.**<br>
Performance, security, availability, usability, and secure database storage.

## Source note

The source calls the design proposed and gives qualitative non-functional statements. This note does not claim that a system was built, that these requirements were verified, or that unquantified targets have been supplied.
