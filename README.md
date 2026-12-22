# Fraud Detection Ecosystem Using Machine Learning Algorithms on Internet Computer Protocol

Project based on the MCA Final Project Report from Ashoka Women's Engineering College (Autonomous), affiliated to JNTUA Anantapur.

## 🏗️ Architecture & Modules

The system integrates three core components:
1. **Home Portal Dashboard (`http://127.0.0.1:8000`)**:
   - Web 3.0 interface (ICP Chain theme) with direct navigation cards to both detectors.
2. **Fake News Detector (`http://127.0.0.1:5000`)**:
   - Flask Web Application.
   - NLP Pipeline: `TfidfVectorizer(stop_words='english', max_df=0.7)`.
   - Classification: `PassiveAggressiveClassifier(max_iter=50)`.
   - Detects whether news headlines/articles are `REAL` or `FAKE` (Fig 6.3).
3. **Credit Card Fraud Detector (`http://localhost:8501`)**:
   - Streamlit Application.
   - Classifier: `DecisionTreeClassifier()` with transaction type mapping.
   - Detects fraudulent banking operations (`Fraud` vs `No Fraud`) (Fig 6.4).
4. **Internet Computer Protocol (ICP) / Motoko Canister (`icp/`)**:
   - Motoko actor code (`main.mo`) and `dfx.json` for decentralized deployment.

---

## 🚀 Quick Start (One Command)

Simply run:
```bash
python run_ecosystem.py
```
Or double-click `start_project.bat` on Windows.

This automatically:
1. Generates `news.csv` and `credit.csv` datasets if not present.
2. Trains both machine learning models.
3. Launches the Portal (8000), Fake News app (5000), and Credit Fraud app (8501).
4. Opens the portal directly in your default browser.

---

## 📁 File Structure

```
fraud_detection_ecosystem/
│
├── news.csv                     # Fake news dataset
├── credit.csv                   # Credit card fraud dataset
├── train_news.py                # Fake News training script (PassiveAggressive)
├── train_credit_dt.py           # Credit card training script (DecisionTree)
├── train_credit_pytorch.py      # PyTorch Neural Network training script (Pages 56-60)
├── test_inference.py            # Automated verification test script
│
├── app_credit.py                # Streamlit credit fraud detection UI (Fig 6.4)
├── app_news/
│   ├── app.py                   # Flask fake news detection server (Fig 6.3)
│   └── templates/
│       └── index.html           # Aquamorph fake news UI
│
├── portal/
│   └── index.html               # Web 3.0 Ecosystem Home Page (Fig 6.2)
├── portal_server.py             # HTTP server for main portal
│
├── icp/
│   ├── main.mo                  # Motoko Canister code (Page 77)
│   └── dfx.json                 # DFX deployment configuration
│
├── run_ecosystem.py             # Master orchestrator script
├── start_project.bat            # Windows 1-click batch launcher
└── requirements.txt             # Required Python libraries
```
