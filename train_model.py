import pandas as pd
import pickle
from xgboost import XGBClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

# Load dataset
df = pd.read_csv("data/symptom_disease_data.csv")

print("Columns found:", list(df.columns))

# Fill missing values
df.fillna("", inplace=True)

# Combine all symptoms into a single text column
df["Symptoms"] = df[["Symptom_1", "Symptom_2", "Symptom_3", 
                     "Symptom_4", "Symptom_5", "Symptom_6", 
                     "Symptom_7"]].agg(" ".join, axis=1)

# Create features
X = df["Symptoms"]
y = df["Disease"]

# Encode the labels (IMPORTANT FIX)
le = LabelEncoder()
y = le.fit_transform(y)

# Convert symptoms into numerical TF-IDF features
from sklearn.feature_extraction.text import TfidfVectorizer
vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(X)

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train XGBoost model
model = XGBClassifier(objective="multi:softmax", num_class=len(le.classes_))
model.fit(X_train, y_train)

print("Model trained successfully!")

# Save model, vectorizer, and encoder
with open("disease_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

with open("label_encoder.pkl", "wb") as f:
    pickle.dump(le, f)

print("All files saved: disease_model.pkl, vectorizer.pkl, label_encoder.pkl")
