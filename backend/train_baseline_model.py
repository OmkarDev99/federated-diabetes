import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
import joblib

# Load cleaned dataset
df = pd.read_csv("../dataset/cleaned_diabetic_data.csv")

print("Dataset shape:", df.shape)

# Separate target
y = df["readmitted"]

# Drop ID and target
X = df.drop(columns=["ID", "readmitted"])

# Convert categorical columns into numeric using one-hot encoding
X = pd.get_dummies(X)

print("Shape after encoding:", X.shape)

# Train test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = RandomForestClassifier(n_estimators=50, random_state=42)
model.fit(X_train, y_train)

# Predict
y_pred = model.predict(X_test)

# Accuracy
accuracy = accuracy_score(y_test, y_pred)

print("Baseline Model Accuracy:", accuracy)

# Save model
joblib.dump(model, "baseline_model.pkl")

print("Model saved successfully!")