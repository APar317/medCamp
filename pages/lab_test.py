import streamlit as st
import pandas as pd
from datetime import date

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Lab Test Management",
    page_icon="🧪",
    layout="wide"
)

# ---------------- PATIENT LIST ----------------
patients = [
    "Ravi Kumar",
    "Amit Sharma",
    "Neha Singh"
]

# ---------------- SESSION STORAGE ----------------
if "lab_tests" not in st.session_state:
    st.session_state.lab_tests = []

# ---------------- HEADER ----------------
st.title("🧪 Lab Test Management")
st.write("Doctor/Lab staff can assign tests and upload reports")

# ---------------- LAB TEST FORM ----------------
with st.form("lab_form"):

    patient_name = st.selectbox(
        "Select Patient",
        patients
    )

    test_date = st.date_input(
        "Test Date",
        value=date.today()
    )

    test_name = st.text_input(
        "Lab Test Name"
    )

    test_status = st.selectbox(
        "Test Status",
        ["Pending", "Completed"]
    )

    report_description = st.text_area(
        "Report Description"
    )

    submit = st.form_submit_button(
        "Save Lab Report"
    )

    if submit:

        lab_data = {
            "Patient": patient_name,
            "Date": str(test_date),
            "Test Name": test_name,
            "Status": test_status,
            "Report": report_description
        }

        st.session_state.lab_tests.append(lab_data)

        st.success("Lab Test Saved Successfully ✅")

st.write("---")

# ---------------- ALL LAB RECORDS ----------------
st.subheader("All Lab Records")

if st.session_state.lab_tests:

    df = pd.DataFrame(
        st.session_state.lab_tests
    )

    st.dataframe(
        df,
        use_container_width=True
    )

    csv = df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download Lab Reports",
        data=csv,
        file_name="lab_reports.csv",
        mime="text/csv"
    )

else:
    st.info("No lab reports added yet")

st.write("---")

# ---------------- NAVIGATION ----------------
col1, col2 = st.columns(2)

with col1:
    if st.button("Back to Admin Dashboard"):
        st.switch_page(
            "pages/admin_dashboard.py"
        )

with col2:
    if st.button("Logout"):
        st.switch_page("app.py")