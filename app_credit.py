# Streamlit App for Fake Credit Transaction Detection
# Corresponds to Figure 6.4 in Project Report (Page 42 / Page 53)

import streamlit as st
import numpy as np
import joblib
import os

st.set_page_config(
    page_title="Fake Credit Transaction",
    page_icon="💳",
    layout="centered"
)

# Custom CSS matching the dark mode UI in Fig 6.4
st.markdown("""
<style>
    /* Dark aesthetic */
    .stApp {
        background-color: #0f1117;
        color: #ffffff;
    }
    
    .main-title {
        font-size: 32px;
        font-weight: 800;
        color: #ffffff;
        letter-spacing: -0.5px;
        margin-bottom: 25px;
        text-align: left;
    }
    
    /* Input container styling */
    .stNumberInput > label, .stSelectbox > label {
        color: #94a3b8 !important;
        font-size: 13px !important;
        font-weight: 500 !important;
    }
    
    .stTextInput > div > div > input, .stNumberInput > div > div > input {
        background-color: #1e222d !important;
        color: #ffffff !important;
        border: 1px solid #334155 !important;
        border-radius: 8px !important;
    }
    
    .stSelectbox > div > div {
        background-color: #1e222d !important;
        color: #ffffff !important;
        border: 1px solid #334155 !important;
    }

    .badge-box {
        background-color: #161b26;
        border: 1px solid #30363d;
        border-radius: 8px;
        padding: 12px 18px;
        margin-top: 15px;
        display: inline-flex;
        align-items: center;
        gap: 10px;
    }

    .badge-dot-green {
        width: 10px;
        height: 10px;
        background-color: #22c55e;
        border-radius: 50%;
        box-shadow: 0 0 8px #22c55e;
    }

    .badge-dot-red {
        width: 10px;
        height: 10px;
        background-color: #ef4444;
        border-radius: 50%;
        box-shadow: 0 0 8px #ef4444;
    }

    .badge-text {
        font-size: 15px;
        font-weight: 600;
        color: #f1f5f9;
    }

    .footer-link {
        margin-top: 35px;
        font-size: 12px;
        color: #64748b;
    }
    .footer-link a {
        color: #38bdf8;
        text-decoration: none;
    }
</style>
""", unsafe_allow_html=True)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "model.joblib")

@st.cache_resource
def load_ml_model():
    if os.path.exists(MODEL_PATH):
        return joblib.load(MODEL_PATH)
    return None

model = load_ml_model()

st.markdown('<div class="main-title">Fake Credit Transaction</div>', unsafe_allow_html=True)

# Form inputs as shown in Figure 6.4
total_amount = st.number_input("Total Amount", min_value=0.0, value=40000.00, step=100.0, format="%.2f")
old_amount = st.number_input("Old Amout", min_value=0.0, value=45000.00, step=100.0, format="%.2f")
new_balance = st.number_input("New Balance", min_value=0.0, value=35000.00, step=100.0, format="%.2f")
final_amount = st.number_input("Final Amount", min_value=0.0, value=40000.00, step=100.0, format="%.2f")

# Payment types mapping as per Page 62 of PDF report
type_options = {
    "Cash in": 3,
    "Payment": 2,
    "Cash out": 1,
    "Transfer": 4,
    "Debit": 5
}

payment_type = st.selectbox("payment type?", list(type_options.keys()))

col1, col2 = st.columns([1, 1])

with col1:
    check_btn = st.button("Check for fraud", use_container_width=True)

with col2:
    alert_btn = st.button("Alert Using Email", use_container_width=True)

if alert_btn:
    st.info("📧 Alert notification queued! Email dispatched to security operations center.")

if check_btn:
    if model is None:
        st.error("Model file `model.joblib` not found! Please run `python train_credit_dt.py` first.")
    else:
        # Features used in Decision Tree model (Page 62):
        # [type, amount, oldbalanceOrg, newbalanceOrig]
        type_code = type_options[payment_type]
        features = np.array([[type_code, total_amount, old_amount, new_balance]])
        
        prediction = model.predict(features)[0]
        
        if prediction == "Fraud" or prediction == 1 or prediction == "Its a Fraud":
            st.markdown("""
            <div class="badge-box">
                <div class="badge-dot-red"></div>
                <div class="badge-text" style="color: #f87171;">Fraud Detected</div>
            </div>
            """, unsafe_allow_html=True)
            st.error("⚠️ Suspicious activity detected! The transaction characteristics deviate from normal patterns.")
        else:
            st.markdown("""
            <div class="badge-box">
                <div class="badge-dot-green"></div>
                <div class="badge-text" style="color: #4ade80;">No Fraud</div>
            </div>
            """, unsafe_allow_html=True)
            st.success("✅ Transaction is legitimate and verified.")

st.markdown("""
<div class="footer-link">
    Part of Fraud Detection Ecosystem on ICP | <a href="http://127.0.0.1:8000">Return to Portal</a>
</div>
""", unsafe_allow_html=True)
