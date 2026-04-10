import pandas as pd
import glob
import os

def fix_hospital_ids():
    master_path = "../dataset/cleaned_diabetic_data.csv"
    if not os.path.exists(master_path):
        print("Master dataset not found.")
        return
    
    df = pd.read_csv(master_path)
    
    if 'hospital_id' not in df.columns:
        df['hospital_id'] = 1 # Default

    print("Fixing hospital IDs based on actual subset files...")
    
    for i in range(1, 6):
        train_file = f"../dataset/hospital{i}.csv"
        test_file = f"../dataset/hospital{i}_test.csv"
        
        ids = []
        if os.path.exists(train_file):
            df_train = pd.read_csv(train_file)
            ids.extend(df_train['ID'].tolist())
            
        if os.path.exists(test_file):
            df_test = pd.read_csv(test_file)
            ids.extend(df_test['ID'].tolist())
            
        if ids:
            print(f"Hospital {i}: Found {len(ids)} records")
            df.loc[df['ID'].isin(ids), 'hospital_id'] = i

    df.to_csv(master_path, index=False)
    print("Successfully mapped correct hospital IDs to master dataset.")

if __name__ == "__main__":
    fix_hospital_ids()
