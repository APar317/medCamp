import streamlit as st
import pandas as pd
import os

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Medicine Inventory",
    page_icon="💊",
    layout="wide"
)

# ---------------- FILE ----------------
FILE = "data/medicine_inventory.csv"
os.makedirs("data", exist_ok=True)

# ---------------- INITIAL MEDICINES ----------------
default_medicines = [
    {"Medicine": "Paracetamol", "Stock": 100},
    {"Medicine": "Ibuprofen", "Stock": 100},
    {"Medicine": "Amoxicillin", "Stock": 100},
    {"Medicine": "Cetrizine", "Stock": 100},
    {"Medicine": "Azithromycin", "Stock": 100},
    {"Medicine": "Metformin", "Stock": 100},
    {"Medicine": "Omeprazole", "Stock": 100},
    {"Medicine": "Dolo 650", "Stock": 100},
    {"Medicine": "Aspirin", "Stock": 100},
    {"Medicine": "Vitamin C", "Stock": 100},
]

# ---------------- CREATE FILE IF NOT EXISTS ----------------
if not os.path.exists(FILE):
    pd.DataFrame(default_medicines).to_csv(FILE, index=False)

# ---------------- LOAD INVENTORY ----------------
df = pd.read_csv(FILE)

# ---------------- HEADER ----------------
st.title("💊 Medicine Inventory System")
st.write("Track real-time medicine stock (auto-updated from prescriptions)")

st.write("---")

# ---------------- LOW STOCK ALERT ----------------
low_stock = df[df["Stock"] <= 10]

if not low_stock.empty:
    st.error("⚠ Low Stock Alert (≤ 10 units)")
    st.dataframe(low_stock, use_container_width=True)

st.write("---")

# ---------------- FULL INVENTORY ----------------
st.subheader("Current Stock")

st.dataframe(df, use_container_width=True)

# ---------------- TOTAL STOCK SUMMARY ----------------
st.write("---")
st.subheader("Inventory Summary")

col1, col2 = st.columns(2)

col1.metric("Total Medicines", len(df))
col2.metric("Total Stock Units", df["Stock"].sum())

# ---------------- RESET BUTTON ----------------
st.write("---")

if st.button("🔄 Reset Stock (100 each)"):
    pd.DataFrame(default_medicines).to_csv(FILE, index=False)
    st.success("Stock reset to 100 each ✅")
    st.rerun()