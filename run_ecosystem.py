import subprocess
import sys
import os
import time
import webbrowser

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def check_datasets():
    news_csv = os.path.join(BASE_DIR, "news.csv")
    credit_csv = os.path.join(BASE_DIR, "credit.csv")
    if not os.path.exists(news_csv) or not os.path.exists(credit_csv):
        print("Generating datasets...")
        subprocess.run([sys.executable, os.path.join(BASE_DIR, "generate_datasets.py")], check=True)

def check_models():
    news_model = os.path.join(BASE_DIR, "model_news.pkl")
    credit_model = os.path.join(BASE_DIR, "model.joblib")
    
    if not os.path.exists(news_model):
        print("Training Fake News model (PassiveAggressiveClassifier)...")
        subprocess.run([sys.executable, os.path.join(BASE_DIR, "train_news.py")], check=True)
        
    if not os.path.exists(credit_model):
        print("Training Credit Card Fraud model (DecisionTreeClassifier)...")
        subprocess.run([sys.executable, os.path.join(BASE_DIR, "train_credit_dt.py")], check=True)

def main():
    print("=" * 65)
    print("  FRAUD DETECTION ECOSYSTEM - LAUNCHER")
    print("  Based on Project Report for Master of Computer Applications")
    print("=" * 65)

    check_datasets()
    check_models()

    print("\nStarting servers...")
    
    # 1. Start Portal Server on Port 8000
    portal_proc = subprocess.Popen(
        [sys.executable, os.path.join(BASE_DIR, "portal_server.py")],
        cwd=BASE_DIR
    )
    print(" [✓] Portal Server running at: http://127.0.0.1:8000")

    # 2. Start Fake News Flask App on Port 5000
    flask_app_path = os.path.join(BASE_DIR, "app_news", "app.py")
    flask_proc = subprocess.Popen(
        [sys.executable, flask_app_path],
        cwd=os.path.join(BASE_DIR, "app_news")
    )
    print(" [✓] Fake News Detector running at: http://127.0.0.1:5000")

    # 3. Start Streamlit Credit Fraud App on Port 8501
    credit_app_path = os.path.join(BASE_DIR, "app_credit.py")
    streamlit_proc = subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", credit_app_path, "--server.port=8501", "--server.headless=true"],
        cwd=BASE_DIR
    )
    print(" [✓] Credit Card Fraud Detector running at: http://localhost:8501")

    time.sleep(2)
    print("\n" + "=" * 65)
    print("  ALL SERVICES ARE RUNNING!")
    print("  - Main Portal:     http://127.0.0.1:8000")
    print("  - Fake News App:   http://127.0.0.1:5000")
    print("  - Credit Fraud App:http://localhost:8501")
    print("  Press Ctrl+C in this console to terminate all services.")
    print("=" * 65 + "\n")

    try:
        webbrowser.open("http://127.0.0.1:8000")
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\nStopping all services...")
        portal_proc.terminate()
        flask_proc.terminate()
        streamlit_proc.terminate()
        print("Shutdown complete.")

if __name__ == "__main__":
    main()
