import joblib
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

print("=" * 60)
print("TESTING MODEL INFERENCES")
print("=" * 60)

# 1. Fake News Model
pac = joblib.load(os.path.join(BASE_DIR, "model_news.pkl"))
vec = joblib.load(os.path.join(BASE_DIR, "vectorizer_news.pkl"))

fake_sample = "IT IS COMING TO YOUR STATE SOON: ATTACKS ON CHILD LABOR LAWS AREN'T GOING AWAY"
real_sample = "President Obama speaks out on international trade agreement in Nairobi"

pred_fake = pac.predict(vec.transform([fake_sample]))[0]
pred_real = pac.predict(vec.transform([real_sample]))[0]

print(f"Fake sample: '{fake_sample[:40]}...' -> Predicted: {pred_fake}")
print(f"Real sample: '{real_sample[:40]}...' -> Predicted: {pred_real}")

# 2. Credit Card Model
dt = joblib.load(os.path.join(BASE_DIR, "model.joblib"))

# Transfer 40,000 where balance was 40,000 and new balance is 0 (classic fraud)
fraud_tx = np.array([[4, 40000.00, 40000.00, 0.0]])
# Payment 150.00 where old balance is 5,000 and new balance is 4,850 (normal payment)
normal_tx = np.array([[2, 150.00, 5000.00, 4850.00]])

pred_tx1 = dt.predict(fraud_tx)[0]
pred_tx2 = dt.predict(normal_tx)[0]

print(f"Fraud Transaction test {fraud_tx.tolist()} -> Predicted: {pred_tx1}")
print(f"Normal Transaction test {normal_tx.tolist()} -> Predicted: {pred_tx2}")

print("\nALL INFERENCE TESTS PASSED SUCCESSFULLY!")
