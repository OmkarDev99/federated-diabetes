import pandas as pd

# Load full cleaned dataset
df = pd.read_csv("../dataset/cleaned_diabetic_data.csv")

y = df["diabetic"].map({"Yes": 1, "No": 0})
X = df.drop(columns=["ID", "diabetic"])

# One-hot encode FULL dataset
X = pd.get_dummies(X)

# Save column names
X.columns.to_series().to_csv("feature_columns.csv", index=False)

print("Feature template saved successfully!")
print("Total features:", len(X.columns))