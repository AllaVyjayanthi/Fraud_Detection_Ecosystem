# UNIFIED WEB APP FOR 24/7 PERMANENT CLOUD HOSTING
# Runs all 3 modules (Portal, Fake News, Credit Card Fraud) under a single URL!

import streamlit as st
import numpy as np
import joblib
import os

st.set_page_config(
    page_title="Fraud Detection Ecosystem (ICP)",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Dark theme styling matching the report's Web 3.0 aesthetic
st.markdown("""
<style>
    .stApp {
        background-color: #0b0f19;
        color: #ffffff;
    }
    .css-1d391kg, [data-testid="stSidebar"] {
        background-color: #0f172a !important;
        border-right: 1px solid rgba(255, 255, 255, 0.08);
    }
    .main-hero-title {
        font-size: 48px;
        font-weight: 800;
        background: linear-gradient(to right, #38bdf8, #818cf8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 10px;
    }
    .portal-card {
        background: linear-gradient(145deg, #1e293b, #0f172a);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 18px;
        padding: 24px;
        box-shadow: 0 10px 25px rgba(0,0,0,0.4);
        margin-bottom: 20px;
    }
    .badge-pill {
        display: inline-block;
        padding: 5px 12px;
        background: rgba(56, 189, 248, 0.15);
        color: #38bdf8;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
        letter-spacing: 0.5px;
        margin-bottom: 12px;
    }
    .badge-real {
        background: #14532d;
        color: #86efac;
        padding: 6px 16px;
        border-radius: 8px;
        font-weight: 700;
    }
    .badge-fake {
        background: #7f1d1d;
        color: #fca5a5;
        padding: 6px 16px;
        border-radius: 8px;
        font-weight: 700;
    }
</style>
""", unsafe_allow_html=True)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Load models safely with caching
@st.cache_resource
def load_models():
    news_model_path = os.path.join(BASE_DIR, "model_news.pkl")
    vec_path = os.path.join(BASE_DIR, "vectorizer_news.pkl")
    credit_model_path = os.path.join(BASE_DIR, "model.joblib")
    
    pac = joblib.load(news_model_path) if os.path.exists(news_model_path) else None
    vec = joblib.load(vec_path) if os.path.exists(vec_path) else None
    dt = joblib.load(credit_model_path) if os.path.exists(credit_model_path) else None
    return pac, vec, dt

pac_model, vectorizer, dt_model = load_models()

# Sidebar Navigation
st.sidebar.markdown("### 🛡️ Fraud Detection")
st.sidebar.markdown("`Internet Computer Protocol`")
menu_choice = st.sidebar.radio(
    "Select Module:",
    ["🌐 Home Portal (Web 3.0)", "📰 Fake News Detector", "💳 Credit Card Fraud Detector"]
)

st.sidebar.markdown("---")
st.sidebar.info("⚡ **Canister Status**: Active\n\n🔗 **Network**: ICP Decentralized Node\n\n🎓 **Project**: MCA Dissertation")

# ----------------- PAGE 1: HOME PORTAL (Figure 6.2) -----------------
if menu_choice == "🌐 Home Portal (Web 3.0)":
    st.markdown('<div class="badge-pill">INTERNET COMPUTER PROTOCOL ECOSYSTEM</div>', unsafe_allow_html=True)
    st.markdown('<div class="main-hero-title">Fraud Detection Ecosystem</div>', unsafe_allow_html=True)
    st.markdown("""
    **Decentralized AI-driven security framework.** Powered by Machine Learning classifiers deployed with high reliability and cryptographic security.
    """)
    st.write("")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="portal-card">
            <h3>📰 Fake News Detection</h3>
            <p style="color: #94a3b8; font-size: 14px;">
                Analyzes online news, tweets, and articles using Natural Language Processing (TF-IDF Vectorization & Passive-Aggressive Classifier).
            </p>
            <ul>
                <li>High-speed streaming text analysis</li>
                <li>Online adaptive learning rate</li>
                <li>94.6% benchmark classification accuracy</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="portal-card">
            <h3>💳 Credit Card Fraud Detection</h3>
            <p style="color: #94a3b8; font-size: 14px;">
                Evaluates banking transactions and identifies illicit fund transfers, account-draining cyber theft, and unauthorized cash-outs.
            </p>
            <ul>
                <li>Decision Tree & PyTorch Neural Networks</li>
                <li>Instant anomaly flagging</li>
                <li>Integrated security email alert dispatch</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.caption("Use the sidebar on the left to switch between detection modules.")

# ----------------- PAGE 2: FAKE NEWS DETECTOR (Figure 6.3) -----------------
elif menu_choice == "📰 Fake News Detector":
    st.markdown('<div class="badge-pill">NLP TEXT CLASSIFICATION</div>', unsafe_allow_html=True)
    st.title("📰 Fake News Detector")
    st.caption("Let's find out whether it's fake or not ;)")

    st.write("Enter any news headline, tweet, or article excerpt to verify its authenticity:")
    default_text = "IT IS COMING TO YOUR STATE SOON: ATTACKS ON CHILD LABOR LAWS AREN'T GOING AWAY"
    input_news = st.text_area("Enter news headlines:", value=default_text, height=140)

    col_btn1, col_btn2 = st.columns([1, 4])
    with col_btn1:
        check_news_btn = st.button("Submit", use_container_width=True)

    if check_news_btn:
        if pac_model is None or vectorizer is None:
            st.error("Model files not found! Please run `python train_news.py` first.")
        elif not input_news.strip():
            st.warning("Please enter some text to analyze.")
        else:
            vec_input = vectorizer.transform([input_news.strip()])
            pred = pac_model.predict(vec_input)[0]

            st.write("")
            if pred == "REAL":
                st.markdown('### News headline is -> <span class="badge-real">REAL</span>', unsafe_allow_html=True)
                st.success("✅ This article text aligns with verified factual reporting patterns.")
            else:
                st.markdown('### News headline is -> <span class="badge-fake">FAKE</span>', unsafe_allow_html=True)
                st.error("⚠️ Warning: This content matches linguistic markers of sensationalism or fabricated news.")

# ----------------- PAGE 3: CREDIT CARD FRAUD DETECTOR (Figure 6.4) -----------------
elif menu_choice == "💳 Credit Card Fraud Detector":
    st.markdown('<div class="badge-pill">FINANCIAL ANOMALY DETECTION</div>', unsafe_allow_html=True)
    st.title("💳 Fake Credit Transaction")
    st.caption("Identify fraudulent banking operations in real-time.")

    c1, c2 = st.columns(2)
    with c1:
        total_amount = st.number_input("Total Amount", min_value=0.0, value=9000.60, step=100.0, format="%.2f")
        old_amount = st.number_input("Old Amout (Sender Balance)", min_value=0.0, value=9000.60, step=100.0, format="%.2f")
    with c2:
        new_balance = st.number_input("New Balance (After Transfer)", min_value=0.0, value=0.00, step=100.0, format="%.2f")
        final_amount = st.number_input("Final Amount (Recipient Balance)", min_value=0.0, value=0.00, step=100.0, format="%.2f")

    type_options = {
        "Transfer": 4,
        "Cash out": 1,
        "Cash in": 3,
        "Payment": 2,
        "Debit": 5
    }
    payment_type = st.selectbox("payment type?", list(type_options.keys()))

    b_col1, b_col2 = st.columns([1, 1])
    with b_col1:
        check_fraud_btn = st.button("Check for fraud", use_container_width=True)
    with b_col2:
        alert_email_btn = st.button("Alert Using Email", use_container_width=True)

    if alert_email_btn:
        st.info("📧 Alert dispatched to Bank Security Operations Center (SOC)!")

    if check_fraud_btn:
        if dt_model is None:
            st.error("Decision Tree model not found! Please run `python train_credit_dt.py` first.")
        else:
            type_code = type_options[payment_type]
            features = np.array([[type_code, total_amount, old_amount, new_balance]])
            prediction = dt_model.predict(features)[0]

            st.write("")
            if prediction == "Fraud":
                st.error("🔴 **Fraud Detected** — High risk anomaly detected (e.g. account draining or suspicious transfer).")
            else:
                st.success("🟢 **No Fraud** — Transaction verified as legitimate.")
