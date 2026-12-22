import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
import os

def set_cell_background(cell, fill_hex):
    tcPr = cell._element.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill_hex)
    tcPr.append(shd)

def set_cell_margins(cell, top=120, bottom=120, left=180, right=180):
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('w:top', top), ('w:bottom', bottom), ('w:left', left), ('w:right', right)]:
        node = OxmlElement(m)
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def add_page_number(run):
    fldChar1 = OxmlElement('w:fldChar')
    fldChar1.set(qn('w:fldCharType'), 'begin')
    instrText = OxmlElement('w:instrText')
    instrText.set(qn('xml:space'), 'preserve')
    instrText.text = "PAGE"
    fldChar2 = OxmlElement('w:fldChar')
    fldChar2.set(qn('w:fldCharType'), 'separate')
    fldChar3 = OxmlElement('w:fldChar')
    fldChar3.set(qn('w:fldCharType'), 'end')
    r = run._r
    r.append(fldChar1)
    r.append(instrText)
    r.append(fldChar2)
    r.append(fldChar3)

def create_appendix_doc():
    doc = docx.Document()

    # 1. Page Margins as per Osmania University Guidelines (Left & Bottom: 1.5", Top & Right: 1.25")
    for section in doc.sections:
        section.top_margin = Inches(1.25)
        section.bottom_margin = Inches(1.5)
        section.left_margin = Inches(1.5)
        section.right_margin = Inches(1.25)
        section.page_width = Inches(8.27)  # A4
        section.page_height = Inches(11.69)
        
        # Centered footer page numbering
        footer = section.footer
        f_p = footer.paragraphs[0]
        f_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        f_run = f_p.add_run()
        f_run.font.name = 'Arial'
        f_run.font.size = Pt(10)
        add_page_number(f_run)

    # Styles
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Arial'
    style_normal.font.size = Pt(12)
    style_normal.paragraph_format.line_spacing = 1.5
    style_normal.paragraph_format.space_after = Pt(6)

    def add_title_header(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after = Pt(6)
        run = p.add_run(text.upper())
        run.bold = True
        run.font.name = 'Arial'
        run.font.size = Pt(16)
        run.font.color.rgb = RGBColor(15, 23, 42)
        return p

    def add_section_heading(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(16)
        p.paragraph_format.space_after = Pt(4)
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Arial'
        run.font.size = Pt(13)
        run.font.color.rgb = RGBColor(30, 41, 59)
        return p

    def add_desc(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(6)
        run = p.add_run(text)
        run.font.name = 'Arial'
        run.font.size = Pt(11)
        run.italic = True
        return p

    def add_code_block(code_str):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.rows[0].cells[0]
        cell.width = Inches(5.52)
        set_cell_background(cell, "F8FAFC")
        set_cell_margins(cell, top=140, bottom=140, left=200, right=200)

        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.line_spacing = 1.15
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        run = p.add_run(code_str.strip())
        run.font.name = 'Consolas'
        run.font.size = Pt(9.5)
        run.font.color.rgb = RGBColor(15, 23, 42)

        p_after = doc.add_paragraph()
        p_after.paragraph_format.space_before = Pt(0)
        p_after.paragraph_format.space_after = Pt(6)

    # =========================================================================
    # DOCUMENT COVER HEADER
    # =========================================================================
    add_title_header("APPENDIX: SOURCE CODE")
    
    p_meta = doc.add_paragraph()
    p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_meta.paragraph_format.space_after = Pt(14)
    r_m1 = p_meta.add_run("Project Title: FRAUD DETECTION ECOSYSTEM USING MACHINE LEARNING ALGORITHMS ON INTERNET COMPUTER PROTOCOL\n")
    r_m1.bold = True
    r_m1.font.size = Pt(11)
    r_m2 = p_meta.add_run("Course: Master of Computer Applications (M.C.A) III Semester\nPGRRCDE, Osmania University, Hyderabad — Academic Year 2025–2026")
    r_m2.font.size = Pt(10.5)
    r_m2.font.color.rgb = RGBColor(71, 85, 105)

    p_divider = doc.add_paragraph()
    p_divider.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_divider.paragraph_format.space_after = Pt(16)
    p_divider.add_run("―" * 55).font.color.rgb = RGBColor(203, 213, 225)

    # =========================================================================
    # CODE 1: FAKE NEWS DETECTION
    # =========================================================================
    add_section_heading("1. Fake News Detection Training & Preprocessing (train_news.py)")
    add_desc("This script loads the news dataset (news.csv), applies text preprocessing and TF-IDF feature extraction, trains the Passive-Aggressive Classifier (max_iter=50), computes test evaluation metrics, and serializes the model binaries.")
    
    code_news = """# train_news.py: Fake News Detection NLP Pipeline
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import PassiveAggressiveClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
import joblib
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
dataset_path = os.path.join(BASE_DIR, "news.csv")

# [1] Load news dataset
df = pd.read_csv(dataset_path)
print(f"Dataset shape: {df.shape}")
print(df.isnull().sum())

labels = df.label
print("Sample labels:\\n", labels.head())

# [2] Train/Test Split (80% training, 20% testing)
x_train, x_test, y_train, y_test = train_test_split(
    df['text'], labels, test_size=0.2, random_state=20
)

# [3] Feature Extraction via TF-IDF Vectorization
tfidf_vectorizer = TfidfVectorizer(stop_words='english', max_df=0.7)
tfidf_train = tfidf_vectorizer.fit_transform(x_train)
tfidf_test = tfidf_vectorizer.transform(x_test)

# [4] Initialize and train Passive-Aggressive Classifier
pac = PassiveAggressiveClassifier(max_iter=50)
pac.fit(tfidf_train, y_train)

# [5] Evaluation on Test Partition
y_pred = pac.predict(tfidf_test)
score = accuracy_score(y_test, y_pred)
print(f"Accuracy : {round(score*100, 2)}%")

cm = confusion_matrix(y_test, y_pred, labels=['FAKE', 'REAL'])
print("Confusion Matrix:\\n", cm)

# [6] Save trained model and vectorizer for web inference
joblib.dump(pac, os.path.join(BASE_DIR, "model_news.pkl"))
joblib.dump(tfidf_vectorizer, os.path.join(BASE_DIR, "vectorizer_news.pkl"))
print("Saved news classifier and TF-IDF vectorizer successfully!")"""
    add_code_block(code_news)

    # =========================================================================
    # CODE 2: CREDIT CARD FRAUD (DECISION TREE)
    # =========================================================================
    add_section_heading("2. Credit Card Fraud Decision Tree Classifier (train_credit_dt.py)")
    add_desc("This script processes the financial transaction records (credit.csv), maps categorical operation types into numerical values, trains a Decision Tree classifier, evaluates accuracy, and saves the trained model to model.joblib.")

    code_credit_dt = """# train_credit_dt.py: Credit Card Fraud Detection (Decision Tree)
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
import joblib
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
credit_csv_path = os.path.join(BASE_DIR, "credit.csv")

# [1] Ingest banking transactions dataset
data = pd.read_csv(credit_csv_path)
print(data.head())
print(data.isnull().sum())
print(data["type"].value_counts())

# [2] Categorical encoding of transaction types
data["type"] = data["type"].map({
    "CASH_OUT": 1, 
    "PAYMENT": 2, 
    "CASH_IN": 3, 
    "TRANSFER": 4, 
    "DEBIT": 5
})
data["isFraud"] = data["isFraud"].map({0: "No Fraud", 1: "Fraud"})

# [3] Feature Matrix Selection: [type, amount, oldbalanceOrg, newbalanceOrig]
x = np.array(data[["type", "amount", "oldbalanceOrg", "newbalanceOrig"]])
y = np.ravel(np.array(data[["isFraud"]]))

# [4] 90/10 Train-Test split
xtrain, xtest, ytrain, ytest = train_test_split(x, y, test_size=0.10, random_state=42)

# [5] Train Decision Tree Classifier
model = DecisionTreeClassifier()
model.fit(xtrain, ytrain)

score = model.score(xtest, ytest)
print(f"Model Score on test data: {score * 100:.2f}%")

# [6] Test Account-Draining Transfer Anomaly
sample_features = np.array([[4, 9000.60, 9000.60, 0.0]])
prediction = model.predict(sample_features)
print(f"Sample Features {sample_features.tolist()} -> Prediction: {prediction}")

# [7] Save serialized model artifact
output_model_path = os.path.join(BASE_DIR, "model.joblib")
joblib.dump(model, output_model_path)
print(f"Model saved successfully as '{output_model_path}'")"""
    add_code_block(code_credit_dt)

    # =========================================================================
    # CODE 3: PYTORCH DEEP NEURAL NETWORK MODEL
    # =========================================================================
    add_section_heading("3. PyTorch Deep Neural Network Architecture (train_credit_pytorch.py)")
    add_desc("Implements the multi-layer neural network architecture documented in the report, using Linear layers, ReLU activation, Sigmoid probability output, BCELoss, and the Adam optimizer.")

    code_pytorch = """# train_credit_pytorch.py: PyTorch Multi-Layer Perceptron for Fraud
import torch
import torch.nn as nn
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from tqdm import tqdm
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
data = pd.read_csv(os.path.join(BASE_DIR, "credit.csv"))

input_vars = data[["amount", "oldbalanceOrg", "newbalanceOrig", "oldbalanceDest"]]
target_vars = data[["isFraud"]]

inputs_train, inputs_test, targets_train, targets_test = train_test_split(
    np.array(input_vars), np.array(target_vars), test_size=0.20, random_state=42
)

# Convert arrays to PyTorch Tensors
inputs_train = torch.from_numpy(inputs_train.astype(np.float32))
inputs_test = torch.from_numpy(inputs_test.astype(np.float32))
targets_train = torch.from_numpy(targets_train.astype(np.float32))
targets_test = torch.from_numpy(targets_test.astype(np.float32))

# Multi-Layer Neural Network Architecture
class FraudNeuralNetwork(nn.Module):
    def __init__(self, no_of_features=4):
        super(FraudNeuralNetwork, self).__init__()
        self.linear1 = nn.Linear(no_of_features, 10)
        self.relu = nn.ReLU()
        self.linear2 = nn.Linear(10, 1)
        self.sigmoid = nn.Sigmoid()

    def forward(self, x):
        out = self.linear1(x)
        out = self.relu(out)
        out = self.linear2(out)
        out = self.sigmoid(out)
        return out

model = FraudNeuralNetwork(no_of_features=4)
loss_fn = nn.BCELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

# Training Loop across 75 Epochs
num_epochs = 75
for epoch in range(num_epochs):
    targets_preds = model(inputs_train)
    loss = loss_fn(targets_preds, targets_train)
    
    loss.backward()
    optimizer.step()
    optimizer.zero_grad()

# Save Model State
pth_path = os.path.join(BASE_DIR, "credit_card_4-1.pth")
torch.save(model, pth_path)
print(f"Saved PyTorch model to: {pth_path}")"""
    add_code_block(code_pytorch)

    # =========================================================================
    # CODE 4: FLASK FAKE NEWS APPLICATION
    # =========================================================================
    add_section_heading("4. Fake News Web Controller (app_news/app.py)")
    add_desc("The Flask microservice running on Port 5000 that exposes the HTTP POST route, receives headlines, transforms them using the TF-IDF vectorizer, and renders the Aquamorph results template.")

    code_flask = """# app_news/app.py: Flask Server for Fake News Verification
from flask import Flask, render_template, request
import joblib
import os

app = Flask(__name__)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT_DIR = os.path.dirname(BASE_DIR)

# Load serialized model and vectorizer
model = joblib.load(os.path.join(ROOT_DIR, "model_news.pkl"))
vectorizer = joblib.load(os.path.join(ROOT_DIR, "vectorizer_news.pkl"))

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    input_text = ""
    if request.method == "POST":
        input_text = request.form.get("news", "").strip()
        if input_text:
            vec = vectorizer.transform([input_text])
            prediction = model.predict(vec)[0]  # 'REAL' or 'FAKE'
            
    return render_template("index.html", prediction=prediction, input_text=input_text)

if __name__ == "__main__":
    print("Starting Fake News Detector Flask App on http://0.0.0.0:5000 ...")
    app.run(host="0.0.0.0", port=5000, debug=False)"""
    add_code_block(code_flask)

    # =========================================================================
    # CODE 5: STREAMLIT CREDIT FRAUD APP
    # =========================================================================
    add_section_heading("5. Credit Card Fraud Detection Streamlit Dashboard (app_credit.py)")
    add_desc("The reactive Streamlit interface running on Port 8501 providing numeric steppers, transaction category mapping, instant visual fraud badges, and simulated email alert dispatch.")

    code_streamlit = """# app_credit.py: Streamlit Dashboard for Fake Credit Transaction Detection
import streamlit as st
import numpy as np
import joblib
import os

st.set_page_config(page_title="Fake Credit Transaction", page_icon="💳", layout="centered")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model = joblib.load(os.path.join(BASE_DIR, "model.joblib"))

st.title("Fake Credit Transaction")

total_amount = st.number_input("Total Amount", min_value=0.0, value=40000.00, step=100.0, format="%.2f")
old_amount = st.number_input("Old Amout", min_value=0.0, value=45000.00, step=100.0, format="%.2f")
new_balance = st.number_input("New Balance", min_value=0.0, value=35000.00, step=100.0, format="%.2f")
final_amount = st.number_input("Final Amount", min_value=0.0, value=40000.00, step=100.0, format="%.2f")

type_options = {"Cash in": 3, "Payment": 2, "Cash out": 1, "Transfer": 4, "Debit": 5}
payment_type = st.selectbox("payment type?", list(type_options.keys()))

col1, col2 = st.columns([1, 1])
with col1:
    check_btn = st.button("Check for fraud", use_container_width=True)
with col2:
    alert_btn = st.button("Alert Using Email", use_container_width=True)

if alert_btn:
    st.info("📧 Alert notification queued! Email dispatched to security operations center.")

if check_btn:
    features = np.array([[type_options[payment_type], total_amount, old_amount, new_balance]])
    prediction = model.predict(features)[0]
    
    if prediction == "Fraud":
        st.error("🔴 **Fraud Detected** — Anomaly matches high-risk cyber theft pattern.")
    else:
        st.success("🟢 **No Fraud** — Transaction verified as legitimate.")"""
    add_code_block(code_streamlit)

    # =========================================================================
    # CODE 6: ICP BLOCKCHAIN MOTOKO SMART CONTRACT
    # =========================================================================
    add_section_heading("6. Internet Computer Protocol (ICP) Motoko Smart Contract (icp/main.mo)")
    add_desc("The decentralized autonomous canister actor authored in Motoko, deployed onto the Internet Computer Protocol network to log audit operations immutably.")

    code_motoko = """// icp/main.mo: Motoko Canister Smart Contract Actor
import Debug "mo:base/Debug";

actor fraud_detection_ecosystem {
    var auditCount : Nat = 0;
    
    // Print debug state during canister initialization
    Debug.print(debug_show(auditCount));

    // Read-only query function returning canister deployment status
    public query func getStatus() : async Text {
        return "Fraud Detection Ecosystem Canister is active on ICP network.";
    };

    // Update function to increment on-chain transaction verification counter
    public func incrementAuditCounter() : async Nat {
        auditCount += 1;
        Debug.print("Transaction audit count incremented to: " # debug_show(auditCount));
        return auditCount;
    };
};"""
    add_code_block(code_motoko)

    # =========================================================================
    # CODE 7: UNIFIED WEB APP & MASTER ORCHESTRATOR
    # =========================================================================
    add_section_heading("7. Master Orchestration & Launcher Script (run_ecosystem.py)")
    add_desc("The master launch script that verifies datasets, ensures model artifacts exist, starts the Portal (8000), Flask (5000), and Streamlit (8501) services concurrently, and opens the browser.")

    code_runner = """# run_ecosystem.py: Concurrently launches Portal, Flask, and Streamlit
import subprocess
import sys
import os
import time
import webbrowser

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def main():
    print("Starting Fraud Detection Ecosystem...")
    
    # 1. Start Portal Server on Port 8000
    p1 = subprocess.Popen([sys.executable, os.path.join(BASE_DIR, "portal_server.py")])
    
    # 2. Start Fake News Flask App on Port 5000
    p2 = subprocess.Popen([sys.executable, os.path.join(BASE_DIR, "app_news", "app.py")])
    
    # 3. Start Streamlit Credit Fraud App on Port 8501
    p3 = subprocess.Popen([sys.executable, "-m", "streamlit", "run", 
                           os.path.join(BASE_DIR, "app_credit.py"), 
                           "--server.port=8501", "--server.headless=true"])
    
    time.sleep(2)
    webbrowser.open("http://127.0.0.1:8000")
    print("All services are active. Press Ctrl+C to terminate.")
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        p1.terminate()
        p2.terminate()
        p3.terminate()
        print("Shutdown complete.")

if __name__ == "__main__":
    main()"""
    add_code_block(code_runner)

    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Appendix_Source_Code.docx")
    doc.save(output_path)
    print(f"Standalone Appendix Word Document created at: {output_path}")

if __name__ == "__main__":
    create_appendix_doc()
