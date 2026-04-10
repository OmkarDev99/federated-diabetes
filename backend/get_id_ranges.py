import pandas as pd

def get_ranges():
    df = pd.read_csv("../dataset/cleaned_diabetic_data.csv")
    if "hospital_id" not in df.columns:
        print("hospital_id column not found")
        return
    
    for i in range(1, 6):
        h_df = df[df["hospital_id"] == i]
        if not h_df.empty:
            min_id = h_df["ID"].min()
            max_id = h_df["ID"].max()
            count = len(h_df)
            print(f"Hospital {i}: {count} records | ID Range: {min_id} to {max_id}")
        else:
            print(f"Hospital {i}: 0 records")

if __name__ == "__main__":
    get_ranges()
