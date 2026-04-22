import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Admin Login",
    page_icon="🧑‍⚕️",
    layout="centered"
)

# ---------------- VALID CREDENTIALS ----------------
VALID_EMAIL = "admin@medcamp.com"
VALID_PASSWORD = "admin123"

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #d9f3ff, white);
}

.login-box {
    background-color: white;
    padding: 30px;
    border-radius: 20px;
    box-shadow: 0px 4px 20px rgba(0,0,0,0.1);
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown(
    "<h1 style='text-align:center; color:#0b5ed7;'>🧑‍⚕️ Admin Login</h1>",
    unsafe_allow_html=True
)

st.write("Only authorized hospital staff can login")

# ---------------- LOGIN FORM ----------------
email = st.text_input("Enter Email")
password = st.text_input("Enter Password", type="password")

if st.button("Login"):
    
    # remove accidental spaces
    email = email.strip()
    password = password.strip()

    if email == VALID_EMAIL and password == VALID_PASSWORD:
        st.success("Login Successful ✅")
        st.switch_page("pages/admin_dashboard.py")
    else:
        st.error("Invalid Email or Password ❌")

# ---------------- BACK BUTTON ----------------
if st.button("Back to Home"):
    st.switch_page("app.py")

# ---------------- DEMO INFO ----------------
st.info("Demo Login: admin@medcamp.com / admin123")