import streamlit as st
import random

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Patient Login",
    page_icon="👤",
    layout="centered"
)

# ---------------- SESSION STATE ----------------
if "generated_otp" not in st.session_state:
    st.session_state.generated_otp = None

if "patient_mobile" not in st.session_state:
    st.session_state.patient_mobile = None

# ---------------- CSS ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #e8f5e9, white);
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown(
    "<h1 style='text-align:center; color:#198754;'>👤 Patient Login</h1>",
    unsafe_allow_html=True
)

st.write("Login using your registered mobile number")

# ---------------- MOBILE INPUT ----------------
mobile = st.text_input("Enter Mobile Number")

# ---------------- SEND OTP ----------------
if st.button("Send OTP"):
    if len(mobile) == 10 and mobile.isdigit():

        otp = random.randint(1000, 9999)

        # Save OTP + mobile in session
        st.session_state.generated_otp = str(otp)
        st.session_state.patient_mobile = mobile

        st.success("OTP Sent Successfully ✅")
        st.info(f"Demo OTP: {otp}")

    else:
        st.error("Enter valid 10-digit mobile number")

# ---------------- OTP INPUT ----------------
entered_otp = st.text_input("Enter OTP")

# ---------------- VERIFY OTP ----------------
if st.button("Verify OTP"):

    if st.session_state.generated_otp is None:
        st.error("Please generate OTP first")

    elif entered_otp == st.session_state.generated_otp:
        st.success("Login Successful ✅")
        st.switch_page("pages/patient_dashboard.py")

    else:
        st.error("Invalid OTP ❌")

# ---------------- BACK BUTTON ----------------
if st.button("Back to Home"):
    st.switch_page("app.py")