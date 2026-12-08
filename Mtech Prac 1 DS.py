import pandas as pd 
import numpy as np 
# Create student dataset 
data = { 
"student_id": [101, 
102, 103, 104, 105, 
106], 
"department": 
["CSE", "ECE", "CSE", 
"ME", "ECE", "CSE"], 
"attendance": [82, 
91, 76, 88, 95, 84], 
"marks": [78, 91, 
67, 73, 88, 81], 
"grade": ["B", "A", 
"C", "B", "A", "B"], 
"scholarship": 
[True, False, True, 
False, False, True] 
} 
# Convert data into a DataFrame 
df = pd.DataFrame(data) 
# Display the first five rows 
print("First Five Rows:") 
print(df.head()) 
# Display data types 
print("\nData Types:") 
print(df.dtypes) 
# Check missing values 
print("\nMissing Values:") 
print(df.isnull().sum()
) 
# Display numerical summary 
print("\nNumerical Summary:") 
print(df[["attendance", 
"marks"]].describe()) 
# Calculate mean marks 
print("\nMean Marks:", 
df["marks"].mean()) 
# Classify columns by data type 
print("\nData Classification:") 
print("Numerical:", 
["attendance", 
"marks"]) 
print("Categorical:", 
["department"]) 
print("Ordinal:", 
["grade"]) 
print("Boolean:", 
["scholarship"]) 
print("Identifier:", 
["student_id"]) 
