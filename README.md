# ReguTrace – IVD Regulatory Submission & Evidence Management Workbench

**Portfolio project | Version 1.0**

ReguTrace is a Python + Streamlit prototype that helps a regulatory team organise a medical-device / IVD submission evidence matrix. It tracks requirements, applicability, evidence references, document versions, owners, review status, priority, target dates and source references. It generates an Excel evidence report and a CSV backup.

## Important scope and limitations

- Educational portfolio prototype, not a regulatory compliance tool.
- The starter matrix is illustrative. It is **not** an official or complete CDSCO checklist.
- Requirements vary by device, risk class, application route, intended purpose and current regulatory instructions.
- Verify every row against the latest applicable rules, official checklist and competent-authority instructions.
- The readiness/progress indicator is based only on statuses entered by the user. It is not a legal completeness score or prediction of approval.
- The app does not inspect evidence file contents. It records references to evidence; this is intentionally different from a document keyword scanner.
- Do not enter confidential company, commercially sensitive or patient information.
- Streamlit session data can reset. Download the CSV backup and import it to continue later.

## Files

- `app.py` – main Streamlit application.
- `requirements.txt` – Python package versions.
- `templates/starter_requirements.csv` – editable example requirement matrix.
- `sample_project_notes.md` – example workflow and training scenario.

## Run locally

1. Install Python 3.12.
2. Extract the ZIP folder.
3. Open Terminal (Mac) or Command Prompt (Windows).
4. Change directory into `ReguTrace_Portfolio_Project`.
5. Create a virtual environment:

   ```bash
   python3.12 -m venv .venv
   ```

6. Activate it:

   **Mac:** `source .venv/bin/activate`

   **Windows:** `.venv\Scripts\activate`

7. Install packages:

   ```bash
   pip install -r requirements.txt
   ```

8. Start the application:

   ```bash
   streamlit run app.py
   ```

9. If the browser does not open automatically, visit the local URL printed in Terminal, usually `http://localhost:8501`.

## Publish using GitHub + Streamlit Community Cloud

1. Create a new **public** GitHub repository named `ReguTrace-IVD-Submission-Evidence-Workbench`.
2. Upload `app.py`, `requirements.txt`, `README.md`, the `templates` folder and `sample_project_notes.md`.
3. Open https://share.streamlit.io/ and sign in with GitHub.
4. Choose **Create app** / **Deploy an app**.
5. Select the ReguTrace repository, branch `main`, and main file path `app.py`.
6. In app settings, select Python 3.12 if available.
7. Deploy and wait for the app to start.
8. Test the demo and download both Excel and CSV outputs.

## Suggested demo workflow

1. Keep the default project details or change the example product name.
2. Review all 12 illustrative starter rows.
3. For a demo only, set a few rows to `Evidence identified`, `Under review`, or `Approved`.
4. Add fictional evidence references such as `DMF-001 Rev 02` or `IFU-001 Rev 01`.
5. Assign fictional owners such as `RA Associate` or `QA Reviewer`.
6. Observe the open-items table and evidence tracking indicator.
7. Download the Excel report and CSV backup.
8. Import the CSV backup to demonstrate continuity.

## Resume wording (after testing)

**ReguTrace – IVD Regulatory Submission & Evidence Management Workbench**
- Built a Python-based Streamlit application to organise IVD regulatory submission requirements and map each requirement to evidence references, document versions, owners, applicability and review status.
- Implemented an editable traceability matrix, open-item tracking and Excel/CSV reporting to support submission coordination and evidence follow-up.
- Added source-reference fields and human-verification safeguards; the prototype does not determine regulatory compliance or replace current official checklists.

Only claim features that you have personally tested.

## Official source starting points

- CDSCO In Vitro Diagnostics: https://www.cdsco.gov.in/opencms/opencms/en/Medical-Device-Diagnostics/InVitro-Diagnostics/
- CDSCO Medical Device & Diagnostics: https://www.cdsco.gov.in/opencms/opencms/en/Medical-Device-Diagnostics/Medical-Device-Diagnostics/
- NSWS: https://www.nsws.gov.in/
- CDSCO Online System for Medical Devices: https://cdscomdonline.gov.in/

Always confirm the latest version, status and applicability of official documents before using them in real regulatory work.
