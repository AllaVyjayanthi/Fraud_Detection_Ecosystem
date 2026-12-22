from flask import Flask, render_template, request
import joblib
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Check if model files are in parent or current dir
if os.path.exists(os.path.join(BASE_DIR, "model_news.pkl")):
    MODEL_PATH = os.path.join(BASE_DIR, "model_news.pkl")
    VECTOR_PATH = os.path.join(BASE_DIR, "vectorizer_news.pkl")
else:
    MODEL_PATH = os.path.join(os.path.dirname(BASE_DIR), "model_news.pkl")
    VECTOR_PATH = os.path.join(os.path.dirname(BASE_DIR), "vectorizer_news.pkl")

# Load model and vectorizer
model = joblib.load(MODEL_PATH)
vectorizer = joblib.load(VECTOR_PATH)

@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None
    input_text = ""
    if request.method == "POST":
        input_text = request.form.get("news", "").strip()
        if input_text:
            vec = vectorizer.transform([input_text])
            pred = model.predict(vec)
            prediction = pred[0]
            
    return render_template("index.html", prediction=prediction, input_text=input_text)

if __name__ == "__main__":
    print("Starting Fake News Detector Flask App on http://0.0.0.0:5000 ...")
    app.run(host="0.0.0.0", port=5000, debug=False)
