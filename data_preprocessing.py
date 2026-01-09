# -------------------------------
# 📊 MOBILE BRAND COMPARISON PROJECT
# Data Preprocessing Script
# -------------------------------

import pandas as pd
import numpy as np

# 🔹 Step 1: Load Dataset
file_path = "Cleaned_Mobile_Brand_Comparison.xlsx"   # make sure this file is in the same folder
df = pd.read_excel(file_path)

print("✅ Dataset Loaded Successfully!")
print("Shape before cleaning:", df.shape)

# 🔹 Step 2: Remove Columns with No Values
df.dropna(axis=1, how='all', inplace=True)

# 🔹 Step 3: Remove Duplicate Rows (if any)
df.drop_duplicates(inplace=True)

# 🔹 Step 4: Handle Missing Values
# Fill missing numerical columns with median
num_cols = df.select_dtypes(include=['float64', 'int64']).columns
df[num_cols] = df[num_cols].fillna(df[num_cols].median())

# Fill missing text columns with 'Unknown'
text_cols = df.select_dtypes(include=['object']).columns
df[text_cols] = df[text_cols].fillna('Unknown')

# 🔹 Step 5: Convert Numerical-like Columns Stored as Text
# Example: '₹20,000' → 20000
for col in df.columns:
    if df[col].dtype == 'object':
        df[col] = df[col].astype(str).str.replace('₹', '', regex=False)
        df[col] = df[col].str.replace(',', '', regex=False)
        # convert to numeric if possible
        df[col] = pd.to_numeric(df[col], errors='ignore')

# 🔹 Step 6: Clean Text Columns (for sentiment or keyword analysis)
for col in text_cols:
    df[col] = df[col].astype(str).str.lower().str.strip()

# 🔹 Step 7: Remove Unnecessary Spaces and Special Characters
df.columns = df.columns.str.strip().str.replace('\n', ' ', regex=False)

# 🔹 Step 8: Check Basic Info
print("\n✅ After Cleaning:")
print(df.info())
print("Shape after cleaning:", df.shape)

# 🔹 Step 9: Save Cleaned Dataset
output_file = "Preprocessed_Mobile_Brand_Comparison.xlsx"
df.to_excel(output_file, index=False)

print(f"\n🎉 Preprocessing Complete! Clean file saved as '{output_file}'")
