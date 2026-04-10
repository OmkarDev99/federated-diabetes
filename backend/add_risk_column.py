import pandas as pd
import tensorflow as tf
import os

print("🔄 Loading Global Model...")
model = tf.keras.models.load_model("federated_global_model.h5")

feature_cols = pd.read_csv("feature_columns.csv", header=None)[0].tolist()

def generate_risk(probability):
    if probability < 0.4: return "Low"
    elif probability < 0.7: return "Moderate"
    else: return "High"

def process_file(filepath):
    print(f"Processing {filepath}...")
    df = pd.read_csv(filepath)
    
    # Preprocess (ignore Risk so model predictions remain exactly the same as before)
    X = df.drop(columns=["ID", "readmitted", "diabetic", "Risk"], errors="ignore")
    X = pd.get_dummies(X)
    X = X.reindex(columns=feature_cols, fill_value=0)
    X = X.astype("float32")
    
    probs = model.predict(X, batch_size=512)
    risks = [generate_risk(float(p[0])) for p in probs]
    df["Risk"] = risks
    
    df.to_csv(filepath, index=False)
    print(f"✅ Saved updated {filepath} with Risk column.")

datasets = [
    "../dataset/cleaned_diabetic_data.csv",
    "../dataset/hospital1.csv",
    "../dataset/hospital2.csv",
    "../dataset/hospital3.csv"
]

for d in datasets:
    if os.path.exists(d):
        process_file(d)
