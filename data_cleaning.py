import pandas as pd

# Step 1: Load dataset
file_path = "Final_Mobile_Brand_Comparison_CleanHeaders.xlsx"
df = pd.read_excel(file_path)

# Step 2: Display initial info
print("Initial dataset shape:", df.shape)
print("Missing values per column:\n", df.isnull().sum())

# Step 3: Drop columns and rows that are completely empty
df = df.dropna(axis=1, how='all')
df = df.dropna(axis=0, how='all')

# Step 4: Remove duplicates
df = df.drop_duplicates()

# Step 5: Clean column names
df.columns = df.columns.str.strip().str.replace(' ', '_').str.replace('[^A-Za-z0-9_]+', '', regex=True).str.lower()

# Step 6: Trim extra spaces
df = df.applymap(lambda x: x.strip() if isinstance(x, str) else x)

# Step 7: Convert numeric columns
for col in df.columns:
    df[col] = pd.to_numeric(df[col], errors='ignore')

# Step 8: Save cleaned dataset
output_path = "Cleaned_Mobile_Brand_Comparison.xlsx"
df.to_excel(output_path, index=False)
print("\n✅ Cleaned dataset saved as:", output_path)
