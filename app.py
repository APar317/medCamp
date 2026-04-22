import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="MedCamp System",
    page_icon="🏥",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #e0f7fa, #f1f8ff, white);
}

.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #0b5ed7;
    margin-top: 20px;
}

.sub-title {
    text-align: center;
    font-size: 18px;
    color: gray;
    margin-bottom: 40px;
}

.card {
    background-color: white;
    padding: 30px;
    border-radius: 20px;
    box-shadow: 0px 4px 20px rgba(0,0,0,0.1);
    text-align: center;
    height: 250px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown(
    '<div class="main-title">🏥 MedCamp Healthcare System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">Choose your access portal</div>',
    unsafe_allow_html=True
)

# ---------------- TWO PANELS ----------------
col1, col2 = st.columns(2)

# Admin Panel
with col1:
    st.markdown("""
    <div class="card">
        <h2>🧑‍⚕️ Admin Panel</h2>
        <p>
        Manage patient registrations, prescriptions,
        lab reports and medicine distribution.
        </p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Login as Admin"):
        st.switch_page("pages/admin_login.py")


# Patient Panel
with col2:
    st.markdown("""
    <div class="card">
        <h2>👤 Patient Panel</h2>
        <p>
        Access your medical dashboard using
        mobile number and OTP verification.
        </p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Login as Patient"):
        st.switch_page("pages/patient_login.py")