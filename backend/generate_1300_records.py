import pandas as pd
import os

def generate_1300_dataset():
    # Use absolute path relative to this script
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(current_dir)
    dataset_dir = os.path.join(project_root, "dataset")
    cleaned_data_path = os.path.join(dataset_dir, "cleaned_diabetic_data.csv")
    output_path = os.path.join(dataset_dir, "new_upload_dataset_1300.csv")
    
    if not os.path.exists(cleaned_data_path):
        print(f"Error: Could not find {cleaned_data_path}")
        return
        
    df = pd.read_csv(cleaned_data_path)
    
    # Sample 1300 records
    # We use a random state for reproducibility but the user wants "new" so they can upload it.
    new_data = df.sample(n=1300, random_state=42).copy()
    
    # The backend drops 'ID' and reassigns it, but we can just drop it here to be clean
    # or leave it. Let's see what hospital1.csv has.
    # hospital1.csv HAS an ID column.
    
    # We don't need to change the data, just save it.
    new_data.to_csv(output_path, index=False)
    
    print(f"Successfully generated a dataset with {len(new_data)} records.")
    print(f"Saved to: {output_path}")
    print(f"Parameters: {', '.join(new_data.columns)}")

if __name__ == "__main__":
    generate_1300_dataset()
