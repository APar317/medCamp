import streamlit as st
import pandas as pd
import os

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Patient Dashboard",
    page_icon="👤",
    layout="wide"
)

# ---------------- LOGIN CHECK ----------------
if "patient_mobile" not in st.session_state:
    st.warning("Please login first")
    st.stop()

patient_mobile = st.session_state.patient_mobile

# ---------------- PATIENT MAP ----------------
patient_name_map = {
    "9927942982": "Ravi Kumar",
    "9876543210": "Amit Sharma",
    "9123456789": "Neha Singh"
}

current_patient_name = patient_name_map.get(patient_mobile, "Unknown Patient")

# ---------------- FILE PATHS ----------------
os.makedirs("data", exist_ok=True)

PRESCRIPTION_FILE = "data/prescriptions.csv"
LAB_FILE = "data/lab_tests.csv"

# ---------------- LOAD DATA SAFELY ----------------
def load_csv(file):
    if os.path.exists(file):
        df = pd.read_csv(file)
        return df
    return pd.DataFrame()

prescriptions_df = load_csv(PRESCRIPTION_FILE)
lab_df = load_csv(LAB_FILE)

# ---------------- FILTER PATIENT DATA ----------------
patient_prescriptions = prescriptions_df[
    prescriptions_df["Patient"] == current_patient_name
] if not prescriptions_df.empty else pd.DataFrame()

patient_lab_records = lab_df[
    lab_df["Patient"] == current_patient_name
] if not lab_df.empty else pd.DataFrame()

# ---------------- UI STYLE ----------------
st.markdown("""
<style>
.stApp {
    background: #f8f9fc;
}

.card {
    background-color: white;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 2px 10px rgba(0,0,0,0.08);
    text-align: center;
    height: 160px;
}

.profile-box {
    background-color: white;
    padding: 25px;
    border-radius: 15px;
    box-shadow: 0px 2px 10px rgba(0,0,0,0.08);
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.title("👤 Patient Dashboard")

st.markdown(f"""
<div class='profile-box'>
<h3>{current_patient_name}</h3>
<p><b>Mobile:</b> {patient_mobile}</p>
<p><b>Status:</b> Registered Patient</p>
</div>
""", unsafe_allow_html=True)

st.write("---")

# ---------------- METRICS ----------------
total_prescriptions = len(patient_prescriptions)
total_lab_tests = len(patient_lab_records)

total_medicines = 0
if not patient_prescriptions.empty and "Medicine" in patient_prescriptions.columns:
    total_medicines = patient_prescriptions["Medicine"].notna().sum()

col1, col2, col3 = st.columns(3)

col1.metric("Total Prescriptions", total_prescriptions)
col2.metric("Lab Tests", total_lab_tests)
col3.metric("Medicines Given", total_medicines)

st.write("---")

# ---------------- PRESCRIPTIONS ----------------
st.subheader("💊 Prescription Records")

if not patient_prescriptions.empty:
    st.dataframe(patient_prescriptions, use_container_width=True)

    csv = patient_prescriptions.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download Prescription Report",
        csv,
        "prescription_report.csv",
        "text/csv"
    )
else:
    st.info("No prescription records found")

st.write("---")

# ---------------- LAB REPORTS ----------------
st.subheader("🧪 Lab Reports")

if not patient_lab_records.empty:
    st.dataframe(patient_lab_records, use_container_width=True)

    csv = patient_lab_records.to_csv(index=False).encode("utf-8")

    st.download_button(
        "⬇️ Download Lab Report",
        csv,
        "lab_report.csv",
        "text/csv"
    )
else:
    st.info("No lab reports found")

st.write("---")

# ---------------- LOGOUT ----------------
if st.button("🚪 Logout"):
    st.session_state.clear()
    st.switch_page("app.py")