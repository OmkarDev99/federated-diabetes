import pandas as pd

# Path to the new dataset provided by the user
new_dataset_path = r"C:\Users\PC\Desktop\newdiabetes.csv"
target_path = r"d:\PBL\Federated-Diabetes-System\dataset\cleaned_diabetic_data.csv"

print("Loading new dataset...")
df = pd.read_csv(new_dataset_path)

print("Adding unique ID column...")
# Insert 'ID' as the first column (index 0), starting from 1
df.insert(0, 'ID', range(1, len(df) + 1))

print(f"Saving to {target_path}...")
df.to_csv(target_path, index=False)

print("Dataset replaced successfully! Ready for splitting.")
