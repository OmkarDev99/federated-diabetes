import pandas as pd
import os

def migrate_dataset():
    dataset_path = "../dataset/cleaned_diabetic_data.csv"
    if not os.path.exists(dataset_path):
        print(f"Dataset not found at {dataset_path}")
        return

    df = pd.read_csv(dataset_path)
    
    if "hospital_id" not in df.columns:
        print("Adding hospital_id column to existing dataset with default value = 1")
        # We add hospital_id as the last column or anywhere.
        df["hospital_id"] = 1
        df.to_csv(dataset_path, index=False)
        print("Migration complete.")
    else:
        print("Dataset already contains hospital_id. No migration needed.")

if __name__ == "__main__":
    migrate_dataset()
