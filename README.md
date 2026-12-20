
# ReguTrace – IVD Regulatory Submission & Evidence Management Workbench

**A Python and Streamlit-based portfolio project for medical device and IVD regulatory submission planning.**

ReguTrace is an educational prototype designed to help organise regulatory submission requirements and their supporting evidence in a structured, traceable workspace.

A medical device or IVD submission can involve multiple documents, evidence references, document versions, responsible departments and review activities. Tracking these items manually can make it difficult to identify missing information, follow up with owners and maintain submission readiness records.

ReguTrace addresses this organisational challenge by bringing requirement tracking, evidence references, ownership, review status and follow-up information into one matrix.

## Project objectives

- Organise IVD regulatory submission requirements.
- Link each requirement to its supporting evidence reference.
- Track document versions and responsible owners.
- Monitor review status, priority and target dates.
- Identify open items that require follow-up.
- Export project records for documentation and further review.

## Key features

### 1. Submission project details
Capture basic project information, including product name, device type, target market, application route and project ownership.

### 2. Requirement-to-evidence traceability
Maintain a structured matrix covering administrative information, product details, intended purpose, classification, manufacturing information, quality-system evidence, technical documentation, performance evidence, labelling, risk management and regulatory certificates.

### 3. Evidence ownership and version tracking
Record evidence references, document versions, responsible teams, review status, priority and target dates.

### 4. Open-item monitoring
Identify requirements that are awaiting evidence, review or further action.

### 5. Data import and export
Load a previously saved CSV matrix and export project records through CSV and Excel reports.

## How the workflow works

1. Enter the project and device information.
2. Select the illustrative IVD evidence matrix or import a saved matrix.
3. Review the requirements and confirm their applicability against the correct regulatory route.
4. Enter evidence references, versions, owners and review information.
5. Identify open items and assign follow-up actions.
6. Export the Excel evidence report and CSV backup.

## Technology stack

- Python
- Streamlit
- Pandas
- OpenPyXL

## Regulatory relevance

The project demonstrates practical concepts relevant to medical device and IVD regulatory operations:

- Regulatory submission planning
- Requirement-to-evidence traceability
- Technical documentation organisation
- Document version control
- Cross-functional ownership
- Review and follow-up tracking
- Submission record management

The prototype uses illustrative IVD requirements and references Indian regulatory information sources for learning purposes.

## Project screenshots


## Project screenshots

### 1. ReguTrace application homepage

The homepage introduces the purpose of the tool, its scope and the submission project details.

![ReguTrace Homepage](01-ReguTrace-Homepage.png)

### 2. Requirement-to-evidence traceability matrix

The matrix helps users organise IVD submission requirements, evidence references, document versions, responsible owners and review information.

![Evidence Matrix - Requirements](02-Evidence-Matrix%201.png)

![Evidence Matrix - Additional View](02-Evidence-Matrix%202.png)

### 3. Submission evidence status and follow-up

This section summarises tracked requirements, evidence status and items requiring further attention.

![Submission Evidence Status](03-Project-Summary-Open-Items.png)

### 4. Exported Excel evidence report

The application generates an Excel report to support record-keeping and further review of submission evidence.

![Excel Evidence Report](04-Excel-Evidence-Report.png)



## Live application

**ReguTrace:** https://regutrace-ivd-submission-evidence-workbench-iknweyme8xyvnk9kzv.streamlit.app/
## Project repository

**GitHub:** https://github.com/batoolhusain07/ReguTrace-IVD-Submission-Evidence-Workbench

## Scope and limitations

ReguTrace is an educational portfolio prototype. It is not an official CDSCO checklist, regulatory compliance assessment system or submission approval prediction tool.

- The starter matrix is illustrative and is not a complete official regulatory checklist.
- Regulatory applicability must be confirmed for the specific device, risk class, application route and target market.
- The tool tracks evidence references entered by users; it does not independently verify the contents or validity of evidence documents.
- Progress indicators reflect information entered into the application. They do not represent legal completeness or regulatory approval likelihood.
- All requirements must be verified against the latest applicable official regulations, guidance and competent-authority instructions.
- Do not enter confidential company, commercially sensitive or patient information.

## Author

**Batool Husain**

Bioengineering graduate | Postgraduate Diploma in Regulatory Affairs (Medical Devices)

Interested in Medical Device Regulatory Affairs, Quality Assurance and regulatory technology.

---

*Developed as an independent educational portfolio project to demonstrate the application of Python-based tools to medical device and IVD regulatory documentation workflows.*
