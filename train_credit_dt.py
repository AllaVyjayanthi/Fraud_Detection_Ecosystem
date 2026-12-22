# Exact code from PDF Report: Appendix A (Pages 60-63)
# Credit Card Fraud Detection using Decision Tree Classifier and Joblib

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
import joblib
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
credit_csv_path = os.path.join(BASE_DIR, "credit.csv")

print("[1] Reading credit.csv...")
data = pd.read_csv(credit_csv_path)

print("[2] Displaying head of data:")
print(data.head())

print("\n[3] Checking for null values:")
print(data.isnull().sum())

print("\n[4] Exploring transaction types:")
print(data["type"].value_counts())

# Mapping categorical transaction types to numerical values as per report Page 62
print("\n[5] Mapping transaction types and fraud labels...")
data["type"] = data["type"].map({
    "CASH_OUT": 1, 
    "PAYMENT": 2, 
    "CASH_IN": 3, 
    "TRANSFER": 4, 
    "DEBIT": 5
})
data["isFraud"] = data["isFraud"].map({0: "No Fraud", 1: "Fraud"})

print(data.head())

print("\n[6] Splitting features and target:")
# Features used: type, amount, oldbalanceOrg, newbalanceOrig
x = np.array(data[["type", "amount", "oldbalanceOrg", "newbalanceOrig"]])
y = np.ravel(np.array(data[["isFraud"]]))

xtrain, xtest, ytrain, ytest = train_test_split(x, y, test_size=0.10, random_state=42)

print("\n[7] Training DecisionTreeClassifier...")
model = DecisionTreeClassifier()
model.fit(xtrain, ytrain)

score = model.score(xtest, ytest)
print(f"Model Score on test data: {score * 100:.2f}%")

print("\n[8] Testing sample prediction:")
# features = [type=TRANSFER (4), amount=9000.60, oldbalanceOrg=9000.60, newbalanceOrig=0.0]
sample_features = np.array([[4, 9000.60, 9000.60, 0.0]])
prediction = model.predict(sample_features)
print(f"Sample Features {sample_features.tolist()} -> Prediction: {prediction}")

# Saving model to model.joblib as described in Appendix A (page 63)
output_model_path = os.path.join(BASE_DIR, "model.joblib")
joblib.dump(model, output_model_path)
print(f"\nModel saved successfully as '{output_model_path}'")
