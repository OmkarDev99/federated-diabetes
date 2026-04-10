import pandas as pd
from sklearn.model_selection import train_test_split
import numpy as np

df = pd.read_csv("../dataset/cleaned_diabetic_data.csv")

# 1. Split 70% for hospital training, 30% for global testing
train_data, test_data = train_test_split(df, test_size=0.30, random_state=42)

# 2. Divide the 70% training data equally among the 3 Hospitals
chunk_size = len(train_data) // 3
df1 = train_data.iloc[:chunk_size]
df2 = train_data.iloc[chunk_size:2*chunk_size]
df3 = train_data.iloc[2*chunk_size:]

# 3. Divide the 30% testing data equally among the 3 Hospitals
test_chunk_size = len(test_data) // 3
test1 = test_data.iloc[:test_chunk_size]
test2 = test_data.iloc[test_chunk_size:2*test_chunk_size]
test3 = test_data.iloc[2*test_chunk_size:]

# Save to distinct files
df1.to_csv("../dataset/hospital1.csv", index=False)
df2.to_csv("../dataset/hospital2.csv", index=False)
df3.to_csv("../dataset/hospital3.csv", index=False)

test1.to_csv("../dataset/hospital1_test.csv", index=False)
test2.to_csv("../dataset/hospital2_test.csv", index=False)
test3.to_csv("../dataset/hospital3_test.csv", index=False)

print("Hospital 1 (Train | Test):", df1.shape, "|", test1.shape)
print("Hospital 2 (Train | Test):", df2.shape, "|", test2.shape)
print("Hospital 3 (Train | Test):", df3.shape, "|", test3.shape)