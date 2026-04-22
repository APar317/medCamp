import streamlit as st
import pandas as pd
import os

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Admin Dashboard",
    page_icon="🧑‍⚕️",
    layout="wide"
)

# ---------------- FILES ----------------
os.makedirs("data", exist_ok=True)

PRESCRIPTION_FILE = "data/prescriptions.csv"
LAB_FILE = "data/lab_tests.csv"

# ---------------- LOAD SAFE ----------------
def load_csv(file):
    if os.path.exists(file):
        return pd.read_csv(file)
    return pd.DataFrame()

def save_csv(file, df):
    df.to_csv(file, index=False)

prescription_df = load_csv(PRESCRIPTION_FILE)
lab_df = load_csv(LAB_FILE)

# ---------------- HEADER ----------------
st.title("🧑‍⚕️ Admin Dashboard")
st.write("Manage patients, prescriptions, and lab reports")

# ---------------- NAVIGATION ----------------
col1, col2 = st.columns(2)

with col1:
    if st.button("💊 Add Prescription"):
        st.switch_page("pages/prescription_form.py")

with col2:
    if st.button("🧪 Lab Tests"):
        st.switch_page("pages/lab_test.py")

st.write("---")

# ---------------- PATIENT LIST ----------------
st.subheader("Registered Patients")

patients = pd.DataFrame([
    {"name": "Ravi Kumar", "mobile": "9927942982"},
    {"name": "Amit Sharma", "mobile": "9876543210"},
    {"name": "Neha Singh", "mobile": "9123456789"}
])

st.dataframe(patients, use_container_width=True)

st.write("---")

# ---------------- PRESCRIPTIONS ----------------
st.subheader("💊 All Prescriptions")

if not prescription_df.empty:

    for i, row in prescription_df.iterrows():
        col1, col2 = st.columns([8, 1])

        with col1:
            st.write(row.to_dict())

        with col2:
            if st.button("🗑️", key=f"del_pres_{i}"):

                prescription_df = prescription_df.drop(i).reset_index(drop=True)
                save_csv(PRESCRIPTION_FILE, prescription_df)
                st.success("Prescription deleted ✅")
                st.rerun()

else:
    st.info("No prescriptions found")

st.write("---")

# ---------------- LAB REPORTS ----------------
st.subheader("🧪 All Lab Reports")

if not lab_df.empty:

    for i, row in lab_df.iterrows():
        col1, col2 = st.columns([8, 1])

        with col1:
            st.write(row.to_dict())

        with col2:
            if st.button("🗑️", key=f"del_lab_{i}"):

                lab_df = lab_df.drop(i).reset_index(drop=True)
                save_csv(LAB_FILE, lab_df)
                st.success("Lab report deleted ✅")
                st.rerun()

else:
    st.info("No lab reports found")

st.write("---")

# ---------------- LOGOUT ----------------
if st.button("🚪 Logout"):
    st.session_state.clear()
    st.switch_page("app.py")