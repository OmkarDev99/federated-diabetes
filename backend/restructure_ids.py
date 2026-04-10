import pandas as pd
from sklearn.model_selection import train_test_split
import os

def restructure():
    master_path = "../dataset/cleaned_diabetic_data.csv"
    if not os.path.exists(master_path):
        print("Master dataset not found.")
        return
        
    df = pd.read_csv(master_path)
    
    # Sort the df so that hospitals group together
    df = df.sort_values(by=["hospital_id", "ID"]).reset_index(drop=True)
    
    # Overwrite ID sequentially
    df["ID"] = range(1, len(df) + 1)
    
    # Save the updated master
    df.to_csv(master_path, index=False)
    print("Master dataset rewritten sequentially.")
    
    # Rewrite hospital-specific datasets
    hospitals = sorted(df["hospital_id"].unique())
    
    for h in hospitals:
        h_df = df[df["hospital_id"] == h]
        
        train_df, test_df = train_test_split(h_df, test_size=0.30, random_state=42)
        
        train_dest = f"../dataset/hospital{h}.csv"
        test_dest = f"../dataset/hospital{h}_test.csv"
        
        # Save subsets
        train_df.to_csv(train_dest, index=False)
        test_df.to_csv(test_dest, index=False)
        
        min_id = h_df["ID"].min()
        max_id = h_df["ID"].max()
        print(f"Hospital {h}: Wrote {len(h_df)} records. ID range {min_id} to {max_id}")

    print("Restructuring Complete. All hospital subsets perfectly match their master block.")

if __name__ == "__main__":
    restructure()
