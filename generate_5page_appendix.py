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

def set_cell_margins(cell, top=60, bottom=60, left=140, right=140):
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

def create_5page_appendix():
    doc = docx.Document()

    # Standard Osmania University Margins: Left & Bottom: 1.5", Top & Right: 1.25"
    for section in doc.sections:
        section.top_margin = Inches(1.25)
        section.bottom_margin = Inches(1.5)
        section.left_margin = Inches(1.5)
        section.right_margin = Inches(1.25)
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)
        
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
    style_normal.font.size = Pt(11)
    style_normal.paragraph_format.line_spacing = 1.15
    style_normal.paragraph_format.space_after = Pt(3)

    def add_section_header(title, desc=None):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run(title)
        run.bold = True
        run.font.name = 'Arial'
        run.font.size = Pt(12)
        run.font.color.rgb = RGBColor(15, 23, 42)
        
        if desc:
            p2 = doc.add_paragraph()
            p2.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p2.paragraph_format.space_before = Pt(0)
            p2.paragraph_format.space_after = Pt(4)
            p2.paragraph_format.line_spacing = 1.15
            run_d = p2.add_run(desc)
            run_d.font.name = 'Arial'
            run_d.font.size = Pt(10)
            run_d.italic = True

    def add_code(code_str):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.rows[0].cells[0]
        cell.width = Inches(5.52)
        set_cell_background(cell, "F8FAFC")
        set_cell_margins(cell, top=60, bottom=60, left=140, right=140)

        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.line_spacing = 1.05
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        run = p.add_run(code_str.strip())
        run.font.name = 'Consolas'
        run.font.size = Pt(8.5)
        run.font.color.rgb = RGBColor(15, 23, 42)

    # =========================================================================
    # PAGE 1: TITLE + FAKE NEWS NLP PIPELINE
    # =========================================================================
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(2)
    r_t = p_title.add_run("APPENDIX: SOURCE CODE")
    r_t.bold = True
    r_t.font.name = 'Arial'
    r_t.font.size = Pt(15)

    p_meta = doc.add_paragraph()
    p_meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_meta.paragraph_format.space_after = Pt(6)
    p_meta.paragraph_format.line_spacing = 1.15
    r_m1 = p_meta.add_run("FRAUD DETECTION ECOSYSTEM USING MACHINE LEARNING ALGORITHMS ON INTERNET COMPUTER PROTOCOL\n")
    r_m1.bold = True
    r_m1.font.size = Pt(10)
    r_m2 = p_meta.add_run("M.C.A III Semester | Prof. G. Ram Reddy Centre for Distance Education, Osmania University")
    r_m2.font.size = Pt(9.5)
    r_m2.font.color.rgb = RGBColor(71, 85, 105)

    add_section_header(
        "1. Fake News Detection NLP Pipeline (train_news.py)",
        "Preprocesses news text, generates TF-IDF sparse feature matrices, fits the Passive-Aggressive Classifier (PAC), computes accuracy/confusion matrix, and serializes the model."
    )

    code_p1 = """import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import PassiveAggressiveClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
import joblib

# [1] Load and inspect dataset
df = pd.read_csv("news.csv")
labels = df.label  # Target labels: 'REAL' or 'FAKE'

# [2] Train/Test split (80% training, 20% testing)
x_train, x_test, y_train, y_test = train_test_split(
    df['text'], labels, test_size=0.20, random_state=20
)

# [3] Feature extraction using TF-IDF (stopwords filtered, max_df=0.7)
tfidf_vectorizer = TfidfVectorizer(stop_words='english', max_df=0.7)
tf_train = tfidf_vectorizer.fit_transform(x_train)
tf_test = tfidf_vectorizer.transform(x_test)

# [4] Train online Passive-Aggressive Classifier
pac = PassiveAggressiveClassifier(max_iter=50)
pac.fit(tf_train, y_train)

# [5] Prediction and evaluation metrics
y_pred = pac.predict(tf_test)
score = accuracy_score(y_test, y_pred)
print(f"Accuracy: {round(score * 100, 2)}%")
print("Confusion Matrix:\\n", confusion_matrix(y_test, y_pred, labels=['FAKE', 'REAL']))

# [6] Export serialized artifacts for web inference
joblib.dump(pac, "model_news.pkl")
joblib.dump(tfidf_vectorizer, "vectorizer_news.pkl")"""
    add_code(code_p1)

    # PAGE BREAK -> PAGE 2
    doc.add_page_break()

    # =========================================================================
    # PAGE 2: CREDIT CARD FRAUD (DECISION TREE CLASSIFIER)
    # =========================================================================
    add_section_header(
        "2. Credit Card Fraud Decision Tree Classifier (train_credit_dt.py)",
        "Reads financial transactions (credit.csv), maps categorical transaction operations into numerical codes, trains the Decision Tree classifier, evaluates test accuracy, and exports model.joblib."
    )

    code_p2 = """import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
import joblib

# [1] Ingest banking transactions dataset
data = pd.read_csv("credit.csv")

# [2] Categorical encoding of transaction types
data["type"] = data["type"].map({
    "CASH_OUT": 1, "PAYMENT": 2, "CASH_IN": 3, "TRANSFER": 4, "DEBIT": 5
})
data["isFraud"] = data["isFraud"].map({0: "No Fraud", 1: "Fraud"})

# [3] Select feature matrix: [type, amount, oldbalanceOrg, newbalanceOrig]
X = np.array(data[["type", "amount", "oldbalanceOrg", "newbalanceOrig"]])
y = np.ravel(np.array(data[["isFraud"]]))

# [4] 90/10 Train-Test split
xtrain, xtest, ytrain, ytest = train_test_split(X, y, test_size=0.10, random_state=42)

# [5] Train Decision Tree Classifier
dt_model = DecisionTreeClassifier()
dt_model.fit(xtrain, ytrain)
print(f"Decision Tree Accuracy: {dt_model.score(xtest, ytest) * 100:.2f}%")

# [6] Verify account-draining transfer anomaly (TRANSFER, full balance emptied)
test_sample = np.array([[4, 9000.60, 9000.60, 0.0]])
print("Test Sample Prediction:", dt_model.predict(test_sample))  # Output: ['Fraud']

# [7] Save model artifact for Streamlit web app
joblib.dump(dt_model, 'model.joblib')"""
    add_code(code_p2)

    # PAGE BREAK -> PAGE 3
    doc.add_page_break()

    # =========================================================================
    # PAGE 3: PYTORCH DEEP NEURAL NETWORK MODEL
    # =========================================================================
    add_section_header(
        "3. Deep Neural Network Architecture in PyTorch (train_credit_pytorch.py)",
        "Implements the deep learning Multi-Layer Perceptron (MLP) architecture using Linear layers, ReLU non-linearity, Sigmoid output probability, BCELoss, and the Adam optimizer."
    )

    code_p3 = """import torch
import torch.nn as nn
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

# [1] Data preparation and conversion to PyTorch Tensors
data = pd.read_csv("credit.csv")
X = np.array(data[["amount", "oldbalanceOrg", "newbalanceOrig", "oldbalanceDest"]])
y = np.array(data[["isFraud"]])

x_tr, x_te, y_tr, y_te = train_test_split(X, y, test_size=0.20, random_state=42)
x_train = torch.from_numpy(x_tr.astype(np.float32))
x_test = torch.from_numpy(x_te.astype(np.float32))
y_train = torch.from_numpy(y_tr.astype(np.float32))
y_test = torch.from_numpy(y_te.astype(np.float32))

# [2] Neural Network Architecture (Linear -> ReLU -> Linear -> Sigmoid)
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
criterion = nn.BCELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

# [3] Training loop with gradient backpropagation (75 epochs)
for epoch in range(75):
    predictions = model(x_train)
    loss = criterion(predictions, y_train)
    loss.backward()
    optimizer.step()
    optimizer.zero_grad()

# [4] Save PyTorch state
torch.save(model, "credit_card_4-1.pth")"""
    add_code(code_p3)

    # PAGE BREAK -> PAGE 4
    doc.add_page_break()

    # =========================================================================
    # PAGE 4: WEB APPLICATION CONTROLLERS (FLASK + STREAMLIT)
    # =========================================================================
    add_section_header(
        "4. Web Application Controllers: Flask & Streamlit",
        "Contains the HTTP POST route handler for the Flask Fake News application (Port 5000) and the reactive transaction input evaluation logic in Streamlit (Port 8501)."
    )

    code_p4 = """# --- MODULE 4A: Flask Fake News Server (app_news/app.py) ---
from flask import Flask, render_template, request
import joblib

app = Flask(__name__)
model = joblib.load("model_news.pkl")
vectorizer = joblib.load("vectorizer_news.pkl")

@app.route("/", methods=["GET", "POST"])
def check_news():
    prediction, input_text = None, ""
    if request.method == "POST":
        input_text = request.form.get("news", "").strip()
        if input_text:
            vec = vectorizer.transform([input_text])
            prediction = model.predict(vec)[0]  # Returns 'REAL' or 'FAKE'
    return render_template("index.html", prediction=prediction, input_text=input_text)

# --- MODULE 4B: Streamlit Credit Fraud Engine (app_credit.py) ---
import streamlit as st
import numpy as np

dt_model = joblib.load("model.joblib")
st.title("Fake Credit Transaction")

total_amount = st.number_input("Total Amount", value=40000.00, step=100.0)
old_amount = st.number_input("Old Amout", value=45000.00, step=100.0)
new_balance = st.number_input("New Balance", value=35000.00, step=100.0)

type_map = {"Transfer": 4, "Cash out": 1, "Cash in": 3, "Payment": 2, "Debit": 5}
payment_type = st.selectbox("payment type?", list(type_map.keys()))

if st.button("Check for fraud"):
    features = np.array([[type_map[payment_type], total_amount, old_amount, new_balance]])
    result = dt_model.predict(features)[0]
    if result == "Fraud":
        st.error("🔴 Fraud Detected - High risk anomaly detected!")
    else:
        st.success("🟢 No Fraud - Legitimate transaction.")"""
    add_code(code_p4)

    # PAGE BREAK -> PAGE 5
    doc.add_page_break()

    # =========================================================================
    # PAGE 5: BLOCKCHAIN CANISTER & ORCHESTRATION
    # =========================================================================
    add_section_header(
        "5. Blockchain Smart Contract & Master Orchestrator",
        "Includes the Motoko actor smart contract deployed to the Internet Computer Protocol (ICP) blockchain (main.mo) and the concurrent Python multi-service orchestrator (run_ecosystem.py)."
    )

    code_p5 = """// --- MODULE 5A: Internet Computer Protocol Motoko Actor (icp/main.mo) ---
import Debug "mo:base/Debug";

actor fraud_detection_ecosystem {
    var auditCounter : Nat = 0;

    // Read-only query method returning ecosystem status on ICP
    public query func getStatus() : async Text {
        return "Fraud Detection Canister active on Internet Computer Protocol.";
    };

    // State update method to increment decentralized audit log
    public func incrementAuditCounter() : async Nat {
        auditCounter += 1;
        Debug.print("On-chain audit count: " # debug_show(auditCounter));
        return auditCounter;
    };
};

# --- MODULE 5B: Master Multi-Service Orchestrator (run_ecosystem.py) ---
import subprocess, sys, os, time, webbrowser

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def main():
    print("Launching Fraud Detection Ecosystem...")
    # Start Portal (Port 8000), Flask (Port 5000), and Streamlit (Port 8501)
    p1 = subprocess.Popen([sys.executable, os.path.join(BASE_DIR, "portal_server.py")])
    p2 = subprocess.Popen([sys.executable, os.path.join(BASE_DIR, "app_news", "app.py")])
    p3 = subprocess.Popen([sys.executable, "-m", "streamlit", "run", 
                           os.path.join(BASE_DIR, "app_credit.py"), 
                           "--server.port=8501", "--server.headless=true"])
    time.sleep(2)
    webbrowser.open("http://127.0.0.1:8000")
    print("All services running. Press Ctrl+C to terminate.")
    try:
        while True: time.sleep(1)
    except KeyboardInterrupt:
        for p in [p1, p2, p3]: p.terminate()

if __name__ == "__main__":
    main()"""
    add_code(code_p5)

    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Appendix_Source_Code_5Pages.docx")
    doc.save(output_path)
    print(f"5-Page Appendix Word Document successfully created at: {output_path}")

if __name__ == "__main__":
    create_5page_appendix()
