import pandas as pd

df = pd.read_csv("../dataset/diabetic_data.csv")

print("Number of rows:", len(df))
print("\nColumns:\n")
print(df.columns)