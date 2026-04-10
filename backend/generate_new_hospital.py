import pandas as pd
import os

def generate_new_hospital(hospital_num=4):
    dataset_dir = "../dataset"
    cleaned_data_path = os.path.join(dataset_dir, "cleaned_diabetic_data.csv")
    
    if not os.path.exists(cleaned_data_path):
        print(f"Error: Could not find {cleaned_data_path}")
        return
        
    df = pd.read_csv(cleaned_data_path)
    
    # Get the max ID from the existing dataset
    max_id = df['ID'].max()
    print(f"Max existing ID found: {max_id}. New IDs will start from {max_id + 1}.")
    
    # Randomly sample 1200 rows for training and 500 for testing
    train_data = df.sample(n=1200, random_state=100 + hospital_num).copy()
    test_data = df.sample(n=500, random_state=200 + hospital_num).copy()
    
    # Assign continuing unique IDs
    train_data['ID'] = range(max_id + 1, max_id + 1 + len(train_data))
    
    next_start_id = max_id + 1 + len(train_data)
    test_data['ID'] = range(next_start_id, next_start_id + len(test_data))
    
    train_dest = os.path.join(dataset_dir, f"hospital{hospital_num}.csv")
    test_dest = os.path.join(dataset_dir, f"hospital{hospital_num}_test.csv")
    
    train_data.to_csv(train_dest, index=False)
    test_data.to_csv(test_dest, index=False)
    
    print(f"Successfully generated new hospital dataset:")
    print(f" - Train: {train_dest} ({len(train_data)} rows, IDs {max_id+1} to {max_id+len(train_data)})")
    print(f" - Test:  {test_dest} ({len(test_data)} rows, IDs {next_start_id} to {next_start_id+len(test_data)-1})")

if __name__ == "__main__":
    # Generate hospital 4
    generate_new_hospital(4)
