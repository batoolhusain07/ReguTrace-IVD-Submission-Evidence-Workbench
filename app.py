import io
from datetime import date
import pandas as pd
import streamlit as st

st.set_page_config(page_title="ReguTrace | IVD Submission Workbench", page_icon="🧭", layout="wide")

COLUMNS = ["Requirement ID","Workstream","Requirement / evidence to track","Applicability","Evidence reference / file name","Evidence version","Evidence owner","Review status","Priority","Target date","Source / regulatory reference","Reviewer notes"]
APPLICABILITY = ["To be confirmed","Applicable","Not applicable"]
STATUSES = ["Not started","Evidence identified","Under review","Approved","Gap identified","Not applicable"]
PRIORITIES = ["High","Medium","Low","To be assessed"]

STARTER_ROWS = [
["IVD-01","Administrative","Application route and applicable application form confirmed","To be confirmed","","","","Not started","High","","Verify against current CDSCO route/checklist",""],
["IVD-02","Product information","Product name, model/catalogue details and device description compiled","To be confirmed","","","","Not started","High","","Verify against current applicable checklist",""],
["IVD-03","Intended purpose","Intended use, target user, specimen type and testing purpose documented","To be confirmed","","","","Not started","High","","Verify against current applicable checklist",""],
["IVD-04","Classification","IVD risk classification and rationale documented","To be confirmed","","","","Not started","High","","MDR 2017, First Schedule Part II; verify current classification",""],
["IVD-05","Manufacturing / sites","Manufacturing site details and relevant site documentation identified","To be confirmed","","","","Not started","Medium","","Verify route-specific Fourth Schedule/checklist",""],
["IVD-06","Quality system","Applicable QMS certificate or quality-system evidence identified","To be confirmed","","","","Not started","High","","Verify applicability and current checklist",""],
["IVD-07","Technical documentation","Device Master File or other applicable technical dossier evidence identified","To be confirmed","","","","Not started","High","","Verify device type and route-specific checklist",""],
["IVD-08","Performance evidence","Analytical and, where applicable, clinical performance evidence identified","To be confirmed","","","","Not started","High","","Verify device type, intended use and applicable guidance",""],
["IVD-09","Labelling / IFU","Proposed labels and instructions for use identified for review","To be confirmed","","","","Not started","Medium","","Verify current applicable labelling requirements",""],
["IVD-10","Risk management","Risk management documentation and relevant risk controls identified","To be confirmed","","","","Not started","Medium","","Verify applicable standards and checklist",""],
["IVD-11","Regulatory certificates","Applicable licences, approvals or certificates collected and validity checked","To be confirmed","","","","Not started","Medium","","Verify route, country of origin and current checklist",""],
["IVD-12","Submission quality check","Evidence references, versions, owners and review status checked before submission","To be confirmed","","","","Not started","High","","Internal project-control step; not a standalone legal requirement",""],
]

def starter_df():
    return pd.DataFrame(STARTER_ROWS, columns=COLUMNS)

def normalise_df(df):
    for col in COLUMNS:
        if col not in df.columns:
            df[col] = ""
    df = df[COLUMNS].copy()
    for col in COLUMNS:
        df[col] = df[col].fillna("").astype(str)
    df["Applicability"] = df["Applicability"].where(df["Applicability"].isin(APPLICABILITY), "To be confirmed")
    df["Review status"] = df["Review status"].where(df["Review status"].isin(STATUSES), "Not started")
    df["Priority"] = df["Priority"].where(df["Priority"].isin(PRIORITIES), "To be assessed")
    return df

def make_excel(project, matrix):
    output = io.BytesIO()
    applicable = matrix[matrix["Applicability"] != "Not applicable"]
    approved = applicable[applicable["Review status"] == "Approved"]
    open_items = applicable[applicable["Review status"] != "Approved"]
    summary = pd.DataFrame([
        ["Project name", project["name"]],["Product / device", project["product"]],
        ["Device type", project["device_type"]],["Risk class", project["risk_class"]],
        ["Application route", project["route"]],["Target market", project["market"]],
        ["Prepared by", project["prepared_by"]],["Report date", str(date.today())],
        ["Total tracked requirements", len(matrix)],["Applicable / pending applicability", len(applicable)],
        ["Approved evidence items", len(approved)],["Open items requiring follow-up", len(open_items)],
        ["Not applicable items", int((matrix["Applicability"] == "Not applicable").sum())],
        ["Readiness note", "Internal evidence-tracking indicator only; not a regulatory compliance decision."]
    ], columns=["Field","Value"])
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        summary.to_excel(writer, sheet_name="Project Summary", index=False)
        matrix.to_excel(writer, sheet_name="Evidence Matrix", index=False)
        open_items.to_excel(writer, sheet_name="Open Items", index=False)
        for ws in writer.book.worksheets:
            ws.freeze_panes = "A2"
            ws.auto_filter.ref = ws.dimensions
            for cells in ws.columns:
                max_len = max(len(str(c.value or "")) for c in cells)
                ws.column_dimensions[cells[0].column_letter].width = min(max(max_len + 2, 12), 48)
    output.seek(0)
    return output

st.title("🧭 ReguTrace")
st.subheader("IVD Regulatory Submission & Evidence Management Workbench")
st.caption("Portfolio prototype | Requirement-to-evidence tracking, ownership, review status and gap reporting")
st.warning("Educational portfolio prototype. This tool manages information entered by the user; it does not determine legal applicability, regulatory compliance or submission acceptance. Verify every requirement against current official CDSCO rules, the route-specific checklist and competent-authority instructions. Do not enter confidential company or patient information.")

with st.expander("What problem does ReguTrace solve?"):
    st.write("A regulatory submission can involve many requirements, evidence files, owners, versions and review decisions. ReguTrace puts those items into one traceable matrix so a team can see what is available, what is still open and who needs to act. Unlike a document keyword scanner, it tracks the relationship between each requirement and its supporting evidence.")

if "matrix" not in st.session_state:
    st.session_state.matrix = starter_df()

st.header("1. Submission project details")
c1,c2,c3 = st.columns(3)
with c1:
    project_name = st.text_input("Project name","Demo IVD Submission Project")
    product_name = st.text_input("Product / device name","Example IVD Reagent Kit")
    device_type = st.selectbox("Device type",["IVD reagent / kit","IVD instrument / analyser","IVD software","Other medical device"])
with c2:
    risk_class = st.selectbox("Risk class",["To be confirmed","Class A","Class B","Class C","Class D"])
    route = st.selectbox("Application route",["To be confirmed","Manufacture – sale/distribution","Import – sale/distribution","Test / evaluation","New IVD permission","Other / project-specific"])
    target_market = st.text_input("Target market","India")
with c3:
    prepared_by = st.text_input("Prepared by","Regulatory Affairs")
    project_owner = st.text_input("Project owner / team","QA/RA")
    source_set = st.selectbox("Checklist source status",["User-verified current checklist","Illustrative starter matrix – not yet verified"])

project = {"name":project_name,"product":product_name,"device_type":device_type,"risk_class":risk_class,"route":route,"market":target_market,"prepared_by":prepared_by,"owner":project_owner,"source_set":source_set}

st.header("2. Load or restore an evidence matrix")
st.write("Start with the illustrative matrix, or import a CSV matrix that you previously exported.")
u1,u2 = st.columns(2)
with u1:
    if st.button("Load starter IVD evidence matrix",use_container_width=True):
        st.session_state.matrix = starter_df()
        st.success("Starter matrix loaded.")
with u2:
    uploaded_csv = st.file_uploader("Import a saved matrix (.csv)",type=["csv"],key="csv_restore")
    if uploaded_csv is not None:
        try:
            imported = pd.read_csv(uploaded_csv,dtype=str).fillna("")
            st.session_state.matrix = normalise_df(imported)
            st.success("Your saved matrix has been imported.")
        except Exception as exc:
            st.error(f"Could not read that CSV. Check that it is a ReguTrace matrix. Details: {exc}")

st.header("3. Requirement-to-evidence traceability matrix")
st.write("Edit the cells directly. For each requirement, record the evidence reference, version, owner, review status, priority, target date and source. The starter rows are examples to customise.")
edited = st.data_editor(
    st.session_state.matrix, num_rows="dynamic", use_container_width=True, hide_index=True, key="evidence_editor",
    column_config={
        "Applicability":st.column_config.SelectboxColumn("Applicability",options=APPLICABILITY,required=True),
        "Review status":st.column_config.SelectboxColumn("Review status",options=STATUSES,required=True),
        "Priority":st.column_config.SelectboxColumn("Priority",options=PRIORITIES,required=True),
        "Requirement ID":st.column_config.TextColumn("Requirement ID",help="Use a unique identifier, e.g. IVD-01."),
        "Source / regulatory reference":st.column_config.TextColumn("Source / regulatory reference",help="Record the exact rule, checklist, clause, page or official URL after verification."),
        "Evidence reference / file name":st.column_config.TextColumn("Evidence reference / file name",help="Record a controlled document ID or file name; do not upload confidential files.")
    }
)
st.session_state.matrix = normalise_df(edited)
matrix = st.session_state.matrix

st.header("4. Submission evidence status")
applicable = matrix[matrix["Applicability"] != "Not applicable"]
approved_count = int((applicable["Review status"] == "Approved").sum())
open_count = int((applicable["Review status"] != "Approved").sum())
na_count = int((matrix["Applicability"] == "Not applicable").sum())
total_applicable = len(applicable)
progress = approved_count / total_applicable if total_applicable else 0.0
m1,m2,m3,m4 = st.columns(4)
m1.metric("Tracked requirements",len(matrix))
m2.metric("Approved evidence items",approved_count)
m3.metric("Open items",open_count)
m4.metric("Marked not applicable",na_count)
st.progress(progress,text=f"Evidence approval tracking: {approved_count} of {total_applicable} applicable / pending-applicability rows marked Approved")
st.caption("This progress indicator is calculated only from statuses entered in this workspace. It is not a compliance percentage, legal completeness assessment or prediction of regulatory approval.")
gaps = applicable[applicable["Review status"] != "Approved"]
if len(gaps):
    st.subheader("Items requiring follow-up")
    show_cols = ["Requirement ID","Workstream","Requirement / evidence to track","Evidence owner","Review status","Priority","Target date"]
    st.dataframe(gaps[show_cols],use_container_width=True,hide_index=True)
else:
    st.success("All rows currently marked applicable are marked Approved. Verify applicability and evidence quality independently.")

st.header("5. Export your project records")
output = io.BytesIO()
summary = pd.DataFrame([["Project name",project_name],["Product",product_name],["Device type",device_type],["Risk class",risk_class],["Application route",route],["Target market",target_market],["Prepared by",prepared_by],["Report date",str(date.today())],["Approved evidence items",approved_count],["Open items",open_count],["Not applicable items",na_count],["Important note","Internal evidence-tracking indicator only; not a regulatory compliance decision."]],columns=["Field","Value"])
with pd.ExcelWriter(output,engine="openpyxl") as writer:
    summary.to_excel(writer,sheet_name="Project Summary",index=False)
    matrix.to_excel(writer,sheet_name="Evidence Matrix",index=False)
    gaps.to_excel(writer,sheet_name="Open Items",index=False)
    for ws in writer.book.worksheets:
        ws.freeze_panes="A2"
        ws.auto_filter.ref=ws.dimensions
        for cells in ws.columns:
            max_len=max(len(str(c.value or "")) for c in cells)
            ws.column_dimensions[cells[0].column_letter].width=min(max(max_len+2,12),48)
output.seek(0)
safe_name="".join(ch.lower() if ch.isalnum() else "_" for ch in project_name).strip("_") or "regutrace_project"
e1,e2=st.columns(2)
with e1:
    st.download_button("Download Excel evidence report",data=output,file_name=f"{safe_name}_evidence_report.xlsx",mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",use_container_width=True)
with e2:
    st.download_button("Download matrix backup (CSV)",data=matrix.to_csv(index=False).encode("utf-8"),file_name=f"{safe_name}_matrix_backup.csv",mime="text/csv",use_container_width=True)
st.info("Save your CSV backup after making changes. Streamlit session data may reset when the app restarts or the session ends. Import the saved CSV next time to continue editing.")

st.header("6. Regulatory source references")
st.markdown("""
- [CDSCO – In Vitro Diagnostics section](https://www.cdsco.gov.in/opencms/opencms/en/Medical-Device-Diagnostics/InVitro-Diagnostics/)
- [CDSCO – Medical Device and Diagnostics section](https://www.cdsco.gov.in/opencms/opencms/en/Medical-Device-Diagnostics/Medical-Device-Diagnostics/)
- [National Single Window System](https://www.nsws.gov.in/)
- [CDSCO Online System for Medical Devices](https://cdscomdonline.gov.in/)
""")
st.caption("The starter matrix is illustrative and deliberately does not claim to reproduce a complete official checklist. Select the correct application route and verify each requirement against the latest official source.")
st.divider()
st.caption("ReguTrace | Portfolio project | Version 1.0 | Built with Python, Streamlit, Pandas and openpyxl")
