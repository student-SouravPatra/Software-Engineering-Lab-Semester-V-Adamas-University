# Assignment 5 — Configuration Management and Risk Management

[← Laboratory index](../../docs/laboratory-index.md) · [← Repository overview](../../README.md)

**Source:** supplied laboratory handout, pages 10–12.<br>
**Case study:** Online Exam Registration System.

## Preparation of Software Configuration Management

The handout says the configuration document forms a basis for an End User License Agreement (EULA) and helps identify implementation compatibilities. It lists this baseline:

| Category | Historical source requirement |
|---|---|
| Operating system | Windows 7/10 |
| Front end | J2EE |
| Back end | MySQL Server |
| IDE | NetBeans |
| Processor | i3 or higher |
| RAM | 4 GB |
| Hard disk drive | 500 GB |

These are preserved as written for historical fidelity. This repository does not recommend them as a current platform, claim compatibility with a specific release, or infer missing versions.

## Risk-management framing

The source describes risk management as identifying, analysing, and controlling factors that may negatively affect the project. It divides risks into **known** (predictable and easier to identify, analyse, and categorize) and **unknown** (unpredictable and not easily categorized in advance).

### Known-risk examples from the handout

1. **Staffing issues:** shortage of skilled developers or technical staff may delay project completion.
2. **Server failure:** server problems may prevent students accessing the portal.
3. **Payment failure:** online payment errors may interrupt registration.
4. **Incorrect student details:** students may enter incorrect personal or academic information.
5. **Software bugs:** errors may disrupt registration or submission of exam forms.
6. **Security issues:** unauthorized access may expose students' personal information.
7. **Database errors:** database failure may lose student registration records.

### Unknown-risk examples from the handout

1. Natural disasters (floods, earthquakes, or other disasters) affecting project development or server operations.
2. Unexpected cyber attacks or malware affecting system security.
3. Power failure interrupting server operations and registration.
4. Unexpected server breakdown making the website unavailable.
5. Epidemic or pandemic affecting project-team availability.
6. Network outages preventing students from accessing the portal.

These are examples, not a scored or exhaustive risk register. The source does not assign probability, impact, owner, mitigation status, or residual risk to any individual item.

## Prevention and control measures

The six source measures are retained:

1. Regularly maintain and update the server to avoid technical failures.
2. Use secure login credentials and data encryption to protect student information.
3. Maintain regular database backups to prevent data loss.
4. Test the application properly before implementing it.
5. Provide proper error messages and payment-verification facilities.
6. Ensure backup power and internet facilities for uninterrupted services.

## Illustrative Git change-control workflow

The following Mermaid workflow is a current-repository example for a proposed change. It supplements rather than reproduces the handout's SCM terminology.

```mermaid
flowchart LR
    A[Change request] --> B[Impact and risk review]
    B --> C{Approve baseline change?}
    C -- No --> D[Return for revision]
    C -- Yes --> E[Create branch]
    E --> F[Implement and validate]
    F --> G[Review and audit]
    G --> H[Merge and tag release]
```

## Risk rating key

| Source rating | Score range | Source action | Source colour |
|---|---:|---|---|
| Low | 0–2 | OK TO PROCEED | Green |
| Medium | 3–6 | TAKE MITIGATION EFFORTS | Yellow |
| High | 7–10 | SEEK SUPPORT | Orange |
| Extreme | 11–12 | PLACE EVENT ON HOLD | Red |

## Risk assessment matrix

Severity columns and descriptions:

| Severity | Source description |
|---|---|
| Acceptable | Little to no effect on event |
| Tolerable | Effects are felt, but not critical to outcome |
| Undesirable | Serious impact to the course of action and outcome |
| Intolerable | Could result in disaster |

Likelihood rows and descriptions:

| Likelihood | Source description |
|---|---|
| Improbable | Risk is unlikely to occur |
| Possible | Risk will likely occur |
| Probable | Risk will occur |

Exact source matrix values and rating categories:

| Likelihood \ Severity | Acceptable | Tolerable | Undesirable | Intolerable |
|---|---:|---:|---:|---:|
| Improbable | **1 — Low** (green) | **4 — Medium** (yellow) | **6 — Medium** (yellow) | **10 — High** (orange) |
| Possible | **2 — Low** (green) | **5 — Medium** (yellow) | **8 — High** (orange) | **11 — Extreme** (red) |
| Probable | **3 — Medium** (yellow) | **7 — High** (orange) | **9 — High** (orange) | **12 — Extreme** (red) |

![Source risk matrix reproduced with its four severity columns, three likelihood rows, exact values, rating labels, and redundant color/text cues.](../../assets/diagrams/risk-matrix.svg)

Editable file: [`risk-matrix.drawio`](../../assets/source/risk-matrix.drawio).

## Source reconciliation and current-practice boundary

The source supplies a category matrix but does not state a scoring formula, score each named risk, or assign decisions to any actual event. The matrix is reproduced as provided; do not read it as an assessment of this repository or a live project.

The source's historical technology baseline and proposed controls are not current implementation guidance. See [References](../../docs/references.md) for primary sources on contemporary password storage, payment standards, and risk assessment. Those links contextualize the material and do not rewrite the lab requirements.

## Viva questions

**Q1. What does the source say the SCM document helps establish?**<br>
It forms a basis for an End User License Agreement and helps identify implementation compatibilities.

**Q2. Name the operating systems and front-end technology in the baseline.**<br>
Windows 7/10 and J2EE.

**Q3. What back end and IDE does the handout name?**<br>
MySQL Server and NetBeans.

**Q4. What hardware baseline is stated?**<br>
An i3 or higher processor, 4 GB RAM, and a 500 GB hard disk drive.

**Q5. How does the source distinguish known and unknown risks?**<br>
Known risks are predictable and easier to identify, analyse, and categorize; unknown risks are unpredictable and not easily categorized in advance.

**Q6. Name three known-risk examples.**<br>
Examples include staffing issues, server failure, payment failure, incorrect student details, software bugs, security issues, and database errors.

**Q7. Name three unknown-risk examples.**<br>
Examples include natural disasters, unexpected cyber attacks, power failure, unexpected server breakdown, epidemic or pandemic, and network outages.

**Q8. What are the six prevention/control measures?**<br>
Server maintenance/updates; secure credentials and encryption; regular backups; application testing before implementation; clear errors and payment verification; backup power and internet.

**Q9. What action corresponds to an Extreme rating?**<br>
Scores 11–12 are Extreme and the source action is “PLACE EVENT ON HOLD.”

**Q10. Does the handout score each listed risk?**<br>
No. It lists risk examples and a general matrix but supplies no individual likelihood/severity scores, owners, or residual-risk assessment.

## Source note

The material reflects the supplied handout's terminology and date context. No risk has been assigned a likelihood or severity in this repository.
