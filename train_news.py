# Exact code from PDF Report: Appendix A (Pages 53-55)
# Fake News Detection using TF-IDF and PassiveAggressiveClassifier

import pandas as pd
import numpy as np
import itertools
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import PassiveAggressiveClassifier
from sklearn.metrics import accuracy_score, confusion_matrix
import joblib
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
dataset_path = os.path.join(BASE_DIR, "news.csv")

print("[1] Loading news.csv...")
df = pd.read_csv(dataset_path)

print("[2] Inspecting shape and null values:")
print(f"Dataset shape: {df.shape}")
print(df.isnull().sum())

labels = df.label
print("\n[3] Sample labels:")
print(labels.head())

print("\n[4] Splitting dataset into train and test sets (test_size=0.2, random_state=20)...")
x_train, x_test, y_train, y_test = train_test_split(df['text'], labels, test_size=0.2, random_state=20)

print("\n[5] Initialising TfidfVectorizer (stop_words='english', max_df=0.7)...")
vector = TfidfVectorizer(stop_words='english', max_df=0.7)

tf_train = vector.fit_transform(x_train)
tf_test = vector.transform(x_test)

print("\n[6] Initialising PassiveAggressiveClassifier (max_iter=50)...")
pac = PassiveAggressiveClassifier(max_iter=50)
pac.fit(tf_train, y_train)

print("\n[7] Predicting on test dataset...")
y_pred = pac.predict(tf_test)

score = accuracy_score(y_test, y_pred)
print(f"Accuracy : {round(score*100, 2)}%")

cm = confusion_matrix(y_test, y_pred, labels=['FAKE', 'REAL'])
print("Confusion Matrix:")
print(cm)

# Save the trained model and vectorizer for the Flask web application
model_path = os.path.join(BASE_DIR, "model_news.pkl")
vector_path = os.path.join(BASE_DIR, "vectorizer_news.pkl")
joblib.dump(pac, model_path)
joblib.dump(vector, vector_path)
print(f"\nSaved news classifier to {model_path} and vectorizer to {vector_path}")
