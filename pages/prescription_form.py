import streamlit as st
import pandas as pd
from datetime import date
import os

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Prescription Form",
    page_icon="💊",
    layout="wide"
)

# ---------------- FILES ----------------
PRESCRIPTION_FILE = "data/prescriptions.csv"
INVENTORY_FILE = "data/medicine_inventory.csv"

os.makedirs("data", exist_ok=True)

# ---------------- LOAD PRESCRIPTIONS ----------------
if os.path.exists(PRESCRIPTION_FILE):
    prescriptions_df = pd.read_csv(PRESCRIPTION_FILE)
else:
    prescriptions_df = pd.DataFrame(columns=[
        "Patient", "Visit Date", "Disease", "Lab Test",
        "Medicine", "Quantity"
    ])

# ---------------- PATIENT LIST ----------------
patients = [
    "Ravi Kumar",
    "Amit Sharma",
    "Neha Singh"
]

# ---------------- UI ----------------
st.title("💊 Doctor Prescription Form")
st.write("Assign medicines and system will auto deduct stock")

# ---------------- FORM ----------------
with st.form("prescription_form"):

    patient_name = st.selectbox("Select Patient", patients)
    visit_date = st.date_input("Visit Date", value=date.today())
    disease = st.text_input("Disease / Diagnosis")
    lab_test = st.text_input("Recommended Lab Test")

    medicine = st.text_area(
        "Medicines (comma separated)",
        placeholder="Paracetamol, Ibuprofen"
    )

    quantity = st.number_input(
        "Quantity per medicine",
        min_value=1,
        value=1
    )

    submit = st.form_submit_button("Save Prescription")

    if submit:

        # ---------------- SAVE PRESCRIPTION ----------------
        new_row = pd.DataFrame([{
            "Patient": patient_name,
            "Visit Date": str(visit_date),
            "Disease": disease,
            "Lab Test": lab_test,
            "Medicine": medicine,
            "Quantity": quantity
        }])

        prescriptions_df = pd.concat([prescriptions_df, new_row], ignore_index=True)
        prescriptions_df.to_csv(PRESCRIPTION_FILE, index=False)

        # ---------------- INVENTORY UPDATE (FIXED LOGIC) ----------------
        if os.path.exists(INVENTORY_FILE):

            inv_df = pd.read_csv(INVENTORY_FILE)

            # normalize inventory names
            inv_df["Medicine"] = inv_df["Medicine"].str.strip().str.lower()

            # split input medicines
            meds = [m.strip().lower() for m in medicine.split(",") if m.strip()]

            for med in meds:

                if med in inv_df["Medicine"].values:

                    idx = inv_df[inv_df["Medicine"] == med].index[0]

                    if inv_df.at[idx, "Stock"] >= quantity:
                        inv_df.at[idx, "Stock"] -= quantity
                    else:
                        st.warning(f"⚠ Not enough stock for {med}")
                else:
                    st.warning(f"⚠ Medicine not found: {med}")

            inv_df.to_csv(INVENTORY_FILE, index=False)

        st.success("Prescription Saved + Stock Updated Successfully ✅")
        st.rerun()

st.write("---")

# ---------------- SHOW PRESCRIPTIONS ----------------
st.subheader("Saved Prescriptions")

if os.path.exists(PRESCRIPTION_FILE):
    df_show = pd.read_csv(PRESCRIPTION_FILE)

    st.dataframe(df_show, use_container_width=True)

    csv = df_show.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Prescription Report",
        csv,
        "prescriptions.csv",
        "text/csv"
    )
else:
    st.info("No prescriptions yet")

st.write("---")

# ---------------- NAVIGATION ----------------
col1, col2 = st.columns(2)

with col1:
    if st.button("Go to Admin Dashboard"):
        st.switch_page("pages/admin_dashboard.py")

with col2:
    if st.button("Logout"):
        st.switch_page("app.py")