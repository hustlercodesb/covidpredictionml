import streamlit as st
import pandas as pd
import os


def show_admin_page(username, user_name):
    """Display the admin dashboard."""
    
    # Custom CSS for Admin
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

    /* Admin Title */
    .admin-title{
        text-align:center;
        font-size:60px;
        font-weight:900;
        color:#7c2d12;
        margin-bottom:20px;
    }

    /* Card */
    .admin-card{
        background:white;
        padding:30px;
        border-radius:25px;
        box-shadow:0 10px 25px rgba(0,0,0,0.08);
        border:2px solid #fed7aa;
        margin-bottom:20px;
    }

    /* Stats Box */
    .stats-box{
        background:linear-gradient(135deg,#f97316,#fb7185);
        color:white;
        padding:25px;
        border-radius:20px;
        text-align:center;
        margin:10px;
    }

    .stats-box h3{
        margin:0;
        font-size:28px;
    }

    .stats-box p{
        margin:5px 0 0 0;
        font-size:14px;
    }

    /* Button */
    .stButton>button{
        width:100%;
        height:50px;
        border:none;
        border-radius:15px;
        background: linear-gradient(90deg,#f97316,#fb7185);
        color:white;
        font-size:16px;
        font-weight:bold;
        transition:0.3s;
    }

    .stButton>button:hover{
        transform:scale(1.02);
        box-shadow:0 10px 25px rgba(249,115,22,0.4);
    }

    </style>
    """, unsafe_allow_html=True)

    # Logout button
    col1, col2 = st.columns([4, 1])
    with col2:
        if st.button("🚪 Logout"):
            st.session_state.logged_in = False
            st.session_state.user_role = None
            st.session_state.username = None
            st.session_state.user_name = None
            st.rerun()

    # Admin Header
    st.markdown('<div class="admin-title">📊 ADMIN DASHBOARD</div>', unsafe_allow_html=True)

    # Welcome Section
    st.markdown("""
    <div class="admin-card">
        <h2 style="color:#7c2d12;">👋 Welcome Administrator</h2>
        <p style="color:#9a3412; font-size:16px;">Manage the COVID-19 Prediction System</p>
    </div>
    """, unsafe_allow_html=True)

    # Statistics Section
    st.markdown("### 📈 System Statistics")

    col1, col2, col3, col4 = st.columns(4)

    # Check if predictions file exists
    excel_file = "COVID_Predictions.xlsx"
    
    with col1:
        try:
            if os.path.exists(excel_file):
                df = pd.read_excel(excel_file)
                total_predictions = len(df)
            else:
                total_predictions = 0
            st.markdown(f"""
            <div class="stats-box">
                <h3>{total_predictions}</h3>
                <p>Total Predictions</p>
            </div>
            """, unsafe_allow_html=True)
        except Exception as e:
            st.markdown("""
            <div class="stats-box">
                <h3>0</h3>
                <p>Total Predictions</p>
            </div>
            """, unsafe_allow_html=True)

    with col2:
        try:
            if os.path.exists(excel_file):
                df = pd.read_excel(excel_file)
                high_risk = len(df[df['Risk Level'] == 'High']) if 'Risk Level' in df.columns else 0
            else:
                high_risk = 0
            st.markdown(f"""
            <div class="stats-box">
                <h3>{high_risk}</h3>
                <p>High Risk Cases</p>
            </div>
            """, unsafe_allow_html=True)
        except Exception as e:
            st.markdown("""
            <div class="stats-box">
                <h3>0</h3>
                <p>High Risk Cases</p>
            </div>
            """, unsafe_allow_html=True)

    with col3:
        try:
            if os.path.exists(excel_file):
                df = pd.read_excel(excel_file)
                low_risk = len(df[df['Risk Level'] == 'Low']) if 'Risk Level' in df.columns else 0
            else:
                low_risk = 0
            st.markdown(f"""
            <div class="stats-box">
                <h3>{low_risk}</h3>
                <p>Low Risk Cases</p>
            </div>
            """, unsafe_allow_html=True)
        except Exception as e:
            st.markdown("""
            <div class="stats-box">
                <h3>0</h3>
                <p>Low Risk Cases</p>
            </div>
            """, unsafe_allow_html=True)

    with col4:
        st.markdown(f"""
        <div class="stats-box">
            <h3>1</h3>
            <p>Active Model</p>
        </div>
        """, unsafe_allow_html=True)

    # View Predictions Section
    st.markdown("### 📋 Recent Predictions")

    if os.path.exists(excel_file):
        try:
            df = pd.read_excel(excel_file)
            st.markdown("""
            <div class="admin-card">
            """, unsafe_allow_html=True)
            st.dataframe(df.tail(10), use_container_width=True)
            st.markdown("</div>", unsafe_allow_html=True)

            # Export option
            csv = df.to_csv(index=False)
            st.download_button(
                label="📥 Download All Predictions (CSV)",
                data=csv,
                file_name="COVID_Predictions_Export.csv",
                mime="text/csv"
            )

        except Exception as e:
            st.error(f"❌ Error loading predictions: {str(e)}")
    else:
        st.markdown("""
        <div class="admin-card">
            <p style="color:#7c2d12; text-align:center;">No predictions recorded yet.</p>
        </div>
        """, unsafe_allow_html=True)

    # System Information
    st.markdown("### ⚙️ System Information")

    st.markdown("""
    <div class="admin-card">
        <p><strong>Model Type:</strong> Gradient Boosting Classifier</p>
        <p><strong>Status:</strong> ✅ Active</p>
        <p><strong>Model File:</strong> Model.pkl</p>
        <p><strong>Data File:</strong> COVID_Predictions.xlsx</p>
    </div>
    """, unsafe_allow_html=True)
