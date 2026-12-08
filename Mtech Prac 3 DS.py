import pandas as pd
import numpy as np

df = pd.DataFrame({
    "name": ["Asha", "Ravi", "Neha", "Vijay", "Asha", "Kiran"],
    "department": ["CSE", "cse", "ECE", "CSE", "CSE", None],
    "attendance": [85, 91, None, 110, 85, 78],
    "marks": [82, 76, 91, None, 82, 69]
})

print("Before cleaning:")
print(df)

# 1. Standardize department labels
df["department"] = df["department"].str.upper().str.strip()

# 2. Remove duplicate records
df = df.drop_duplicates()

# 3. Replace invalid attendance with NaN
df.loc[~df["attendance"].between(0, 100), "attendance"] = np.nan

# 4. Fill missing numerical values with the median
for col in ["attendance", "marks"]:
    df[col] = df[col].fillna(df[col].median())

# 5. Fill missing department with the mode
df["department"] = df["department"].fillna(
    df["department"].mode()[0]
)

print("\nAfter cleaning:")
print(df)

# 6. Verify missing values
print("\nMissing values after cleaning:")
print(df.isnull().sum())
