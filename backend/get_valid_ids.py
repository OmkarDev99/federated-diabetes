import pandas as pd

def get_valid_ids():
    df = pd.read_csv("../dataset/cleaned_diabetic_data.csv")
    
    for i in range(1, 6):
        h_df = df[df["hospital_id"] == i]
        if not h_df.empty:
            ids = h_df["ID"].head(5).tolist()
            count = len(h_df)
            print(f"Hospital {i} ({count} patients). Try these IDs: {ids}")
        else:
            print(f"Hospital {i} (0 records). (No data currently mapped in master dataset)")

if __name__ == "__main__":
    get_valid_ids()
