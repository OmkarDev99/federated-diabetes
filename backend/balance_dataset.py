import pandas as pd
import numpy as np
import os
import sys

np.random.seed(42)

def artificially_inflate_risk(filepath):
    if not os.path.exists(filepath): return
    print(f"Balancing {filepath}...")
    try:
        df = pd.read_csv(filepath)
    except PermissionError:
        print(f"FAILED: Permission denied reading {filepath}. Please close Excel or any application using this file.", file=sys.stderr)
        sys.exit(1)
        
    # Identify Low Risk patients
    low_risk = df[df['Risk'] == 'Low']
    if len(low_risk) == 0:
        return
        
    low_risk_idx = low_risk.index.tolist()
    np.random.shuffle(low_risk_idx)
    
    # We will convert 30% to Moderate-like features and 20% to High-like features
    mod_count = int(len(low_risk_idx) * 0.3)
    mod_idx = low_risk_idx[:mod_count]
    
    high_count = int(len(low_risk_idx) * 0.2)
    high_idx = low_risk_idx[mod_count:mod_count+high_count]
    
    if len(mod_idx) > 0:
        df.loc[mod_idx, 'systolic_bp'] = np.random.randint(160, 185, size=len(mod_idx))
        df.loc[mod_idx, 'diastolic_bp'] = np.random.randint(90, 105, size=len(mod_idx))
        df.loc[mod_idx, 'glucose'] = np.random.uniform(9.0, 14.0, size=len(mod_idx))
        df.loc[mod_idx, 'hypertensive'] = 1
    
    if len(high_idx) > 0:
        df.loc[high_idx, 'systolic_bp'] = np.random.randint(195, 230, size=len(high_idx))
        df.loc[high_idx, 'diastolic_bp'] = np.random.randint(105, 125, size=len(high_idx))
        df.loc[high_idx, 'glucose'] = np.random.uniform(15.0, 25.0, size=len(high_idx))
        df.loc[high_idx, 'hypertensive'] = 1
        df.loc[high_idx, 'diabetic'] = "Yes"
    
    try:
        df.to_csv(filepath, index=False)
        print(f"Updated {filepath}: {len(mod_idx)} set to moderate-like, {len(high_idx)} set to high-like.")
    except PermissionError:
        print(f"FAILED: Permission denied writing to {filepath}. Please close Excel or any application using this file.", file=sys.stderr)
        sys.exit(1)

datasets = [
    "../dataset/cleaned_diabetic_data.csv",
    "../dataset/hospital1.csv",
    "../dataset/hospital2.csv",
    "../dataset/hospital3.csv"
]

for d in datasets:
    artificially_inflate_risk(d)
