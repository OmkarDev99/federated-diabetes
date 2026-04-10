import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("../dataset/diabetic_data.csv")

print("Original shape:", df.shape)

# Convert readmitted to binary
df['readmitted'] = df['readmitted'].apply(
    lambda x: 1 if x == '<30' else 0
)

# Drop unnecessary columns
df = df.drop(columns=['encounter_id', 'patient_nbr'])

# Replace '?' with NaN
df = df.replace('?', np.nan)

# Identify numeric and categorical columns
numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
categorical_cols = df.select_dtypes(include=['object']).columns

# Fill missing numeric columns with median
for col in numeric_cols:
    df[col] = df[col].fillna(df[col].median())

# Fill missing categorical columns with "Unknown"
for col in categorical_cols:
    df[col] = df[col].fillna("Unknown")

# Add ID column
df.insert(0, "ID", range(1, len(df)+1))

print("After cleaning shape:", df.shape)

# Save cleaned dataset
df.to_csv("../dataset/cleaned_diabetic_data.csv", index=False)

print("Dataset cleaned and saved successfully!")