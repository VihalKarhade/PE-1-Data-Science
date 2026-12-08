import pandas as pd
import matplotlib.pyplot as plt

# Create dataset
marks = pd.Series([
    45, 52, 58, 61, 64, 65, 67, 68, 70, 71,
    72, 73, 74, 75, 76, 78, 80, 82, 85, 90
])

# Display dataset
print("Examination Marks:")
print(marks.tolist())

# Central tendency
print("\n--- Central Tendency ---")
print("Mean:", marks.mean())
print("Median:", marks.median())
print("Mode:", marks.mode().tolist())

# Measures of dispersion
print("\n--- Measures of Dispersion ---")
print("Range:", marks.max() - marks.min())
print("Variance:", marks.var())
print("Standard Deviation:", marks.std())

# Distribution characteristics
print("\n--- Distribution Characteristics ---")
print("Skewness:", marks.skew())

# Descriptive statistics
print("\n--- Descriptive Statistics ---")
print(marks.describe())

# Draw histogram
plt.figure(figsize=(8, 5))
plt.hist(marks, bins=6, edgecolor="black")
plt.xlabel("Marks")
plt.ylabel("Frequency")
plt.title("Distribution of Examination Marks")
plt.grid(axis="y", alpha=0.3)
plt.show()

