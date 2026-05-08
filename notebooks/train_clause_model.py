import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pickle
import os

# Load dataset
df = pd.read_csv("data/legal_docs.csv")

# Use only required columns
df = df[["clause_text", "clause_type"]]

# Clean
df = df.dropna()
df["clause_text"] = df["clause_text"].str.lower()

# Features & labels
X = df["clause_text"]
y = df["clause_type"]

# Vectorize
import os
import pickle

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

vectorizer_path = os.path.join(BASE_DIR, "models", "vectorizer.pkl")
model_path = os.path.join(BASE_DIR, "models", "clause_model.pkl")

vectorizer = pickle.load(open(vectorizer_path, "rb"))
clause_model = pickle.load(open(model_path, "rb"))
X_vec = vectorizer.fit_transform(X)

# Split
X_train, X_test, y_train, y_test = train_test_split(X_vec, y, test_size=0.2)

# Train model
model = LogisticRegression(max_iter=500)
model.fit(X_train, y_train)

# Accuracy
print("Accuracy:", model.score(X_test, y_test))

# Save models
os.makedirs("models", exist_ok=True)

pickle.dump(vectorizer, open("models/vectorizer.pkl", "wb"))
pickle.dump(model, open("models/clause_model.pkl", "wb"))

print("✅ Model Saved")