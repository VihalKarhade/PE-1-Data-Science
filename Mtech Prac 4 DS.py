import pandas as pd

# Create students DataFrame
students = pd.DataFrame({
    "student_id": [101, 102, 103, 104, 105],
    "name": ["Asha", "Ravi", "Neha", "Vijay", "Kiran"],
    "department": ["CSE", "ECE", "CSE", "ME", "ECE"]
})

# Create performance DataFrame
performance = pd.DataFrame({
    "student_id": [101, 102, 103, 106],
    "semester_marks": [82, 76, 91, 68],
    "attendance": [92, 84, 96, 80]
})

# INNER JOIN
inner = students.merge(
    performance,
    on="student_id",
    how="inner"
)

print("INNER JOIN:")
print(inner)

# LEFT JOIN
left = students.merge(
    performance,
    on="student_id",
    how="left"
)

print("\nLEFT JOIN:")
print(left)

# Find students without performance records
unmatched = left[left["semester_marks"].isna()]

print("\nStudents without performance records:")
print(unmatched[["student_id", "name"]])

# Add status column
left["status"] = left["semester_marks"].apply(
    lambda x: "Available" if pd.notna(x) else "Missing"
)

print("\nConsolidated student data:")
print(left)

# Save to CSV
left.to_csv("consolidated_students.csv", index=False)

print("\nSaved consolidated_students.csv")
