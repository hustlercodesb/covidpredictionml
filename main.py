import streamlit as st
import json
import os
from datetime import datetime

# =========================
# PAGE CONFIG
# =========================
st.set_page_config(
    page_title="COVID Vision AI - Login",
    page_icon="🩺",
    layout="centered"
)

# =========================
# CUSTOM CSS FOR LOGIN
# =========================
st.markdown("""
<style>

/* Background */
.stApp{
    background: linear-gradient(135deg,#fff7ed,#ffe4e6,#fef3c7);
    font-family: 'Poppins', sans-serif;
}

/* Hide Streamlit */
#MainMenu {visibility:hidden;}
footer {visibility:hidden;}
header {visibility:hidden;}

/* Login Container */
.login-container{
    max-width: 450px;
    margin: 50px auto;
    background: white;
    padding: 50px;
    border-radius: 30px;
    box-shadow: 0 20px 60px rgba(0,0,0,0.1);
    border: 2px solid #fde68a;
}

/* Title */
.login-title{
    text-align: center;
    font-size: 50px;
    font-weight: 900;
    color: #7c2d12;
    margin-bottom: 10px;
}

.login-subtitle{
    text-align: center;
    font-size: 16px;
    color: #9a3412;
    margin-bottom: 40px;
}

/* Inputs */
.stTextInput input, .stSelectbox div[data-baseweb="select"]{
    background: #fff7ed !important;
    color: #7c2d12 !important;
    border-radius: 15px !important;
    border: 2px solid #fdba74 !important;
    padding: 15px !important;
}

/* Labels */
label{
    color: #7c2d12 !important;
    font-weight: 700 !important;
    font-size: 14px !important;
}

/* Button */
.stButton>button{
    width: 100%;
    height: 60px;
    border: none;
    border-radius: 18px;
    background: linear-gradient(90deg,#f97316,#fb7185);
    color: white;
    font-size: 18px;
    font-weight: bold;
    transition: 0.3s;
    margin-top: 20px;
}

.stButton>button:hover{
    transform: scale(1.02);
    box-shadow: 0 10px 25px rgba(249,115,22,0.4);
}

/* Info Text */
.info-text{
    text-align: center;
    color: #7c2d12;
    margin-top: 20px;
    font-size: 14px;
}

</style>
""", unsafe_allow_html=True)

# =========================
# INITIALIZE SESSION STATE
# =========================
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.user_role = None
    st.session_state.username = None

# =========================
# LOAD/CREATE USERS
# =========================
def load_users():
    """Load users from JSON file or create default users."""
    if os.path.exists("users.json"):
        with open("users.json", "r") as f:
            return json.load(f)
    else:
        # Default users for demo
        default_users = {
            "patient1": {"password": "patient123", "role": "patient", "name": "John Doe"},
            "patient2": {"password": "patient456", "role": "patient", "name": "Jane Smith"},
            "admin": {"password": "admin123", "role": "admin", "name": "Administrator"}
        }
        save_users(default_users)
        return default_users

def save_users(users):
    """Save users to JSON file."""
    with open("users.json", "w") as f:
        json.dump(users, f, indent=4)

users_data = load_users()

# =========================
# LOGIN LOGIC
# =========================
def login(username, password):
    """Verify credentials and set session state."""
    if username in users_data:
        user = users_data[username]
        if user["password"] == password:
            st.session_state.logged_in = True
            st.session_state.user_role = user["role"]
            st.session_state.username = username
            st.session_state.user_name = user.get("name", username)
            return True
    return False

def logout():
    """Clear session state."""
    st.session_state.logged_in = False
    st.session_state.user_role = None
    st.session_state.username = None
    st.session_state.user_name = None

# =========================
# MAIN LOGIC
# =========================
if not st.session_state.logged_in:
    # LOGIN PAGE
    st.markdown("""
    <div class="login-container">
        <div class="login-title">🩺 COVID</div>
        <div class="login-subtitle">VISION AI - Secure Login</div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("<div class='login-container'>", unsafe_allow_html=True)
        
        # Login Form
        username = st.text_input("👤 Username", placeholder="Enter your username")
        password = st.text_input("🔐 Password", type="password", placeholder="Enter your password")
        user_type = st.selectbox("📋 Login As", ["Patient", "Admin"])
        
        if st.button("🚀 LOGIN"):
            if username and password:
                if login(username, password):
                    # Verify user type matches selected role
                    if (user_type == "Patient" and st.session_state.user_role == "patient") or \
                       (user_type == "Admin" and st.session_state.user_role == "admin"):
                        st.success(f"Welcome {st.session_state.user_name}! 🎉")
                        st.balloons()
                        st.rerun()
                    else:
                        logout()
                        st.error(f"❌ This account is not a {user_type} account!")
                else:
                    st.error("❌ Invalid username or password!")
            else:
                st.error("⚠️ Please enter username and password!")
        
        st.markdown("""
        <div class="info-text">
            <p><strong>Demo Credentials:</strong></p>
            <p>👤 Patient: patient1 / patient123</p>
            <p>👨‍💼 Admin: admin / admin123</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)

else:
    # ROUTE TO APPROPRIATE PAGE AFTER LOGIN
    if st.session_state.user_role == "patient":
        # Import and run patient page
        from patient_page import show_patient_page
        show_patient_page(st.session_state.username, st.session_state.user_name)
    elif st.session_state.user_role == "admin":
        # Import and run admin page
        from admin_page import show_admin_page
        show_admin_page(st.session_state.username, st.session_state.user_name)
