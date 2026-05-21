import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

# Load dataset
df = pd.read_csv("phishing.csv", header=None)

# Sirf first 10 columns use karo
X = df.iloc[:, :10]

# Last column target
y = df.iloc[:, -1]

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model
model = RandomForestClassifier()

# Train
model.fit(X_train, y_train)

# Save
joblib.dump(model, "model.pkl")

print("Model Trained Successfully")