import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# 1. Create dataset
np.random.seed(42)

df = pd.DataFrame({
    "study_hours": np.random.uniform(1, 10, 50),
    "attendance": np.random.uniform(60, 100, 50),
    "assignments": np.random.randint(4, 11, 50)
})

df["marks"] = (
    30 + 4 * df["study_hours"]
    + 0.3 * df["attendance"]
    + 2 * df["assignments"]
    + np.random.normal(0, 3, 50)
).clip(0, 100)

# 2. Introduce and clean missing data
df.loc[5, "attendance"] = np.nan
df["attendance"] = df["attendance"].fillna(
    df["attendance"].median()
)

print("Dataset:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

# 3. Visualize study hours and marks
plt.scatter(df["study_hours"], df["marks"])
plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")
plt.show()

# 4. Display correlation
print("\nCorrelation:")
print(df.corr().round(2))

# 5. Split data into training and testing sets
data = df.sample(frac=1, random_state=42).reset_index(drop=True)

split = int(0.8 * len(data))
train = data.iloc[:split]
test = data.iloc[split:]

features = ["study_hours", "attendance", "assignments"]

X_train = np.column_stack([
    np.ones(len(train)),
    train[features].values
])
y_train = train["marks"].values

X_test = np.column_stack([
    np.ones(len(test)),
    test[features].values
])
y_test = test["marks"].values

# 6. Train linear regression model
coefficients = np.linalg.lstsq(
    X_train, y_train, rcond=None
)[0]

predictions = X_test @ coefficients

# 7. Evaluate model
mae = np.mean(np.abs(y_test - predictions))

ss_res = np.sum((y_test - predictions) ** 2)
ss_tot = np.sum((y_test - np.mean(y_test)) ** 2)
r2 = 1 - ss_res / ss_tot

print("\nMean Absolute Error:", round(mae, 2))
print("R2 Score:", round(r2, 3))

# 8. Save prediction results
results = test[features].copy()
results["actual_marks"] = y_test
results["predicted_marks"] = predictions.round(2)

results.to_csv("student_results.csv", index=False)

print("\nResults saved to student_results.csv")

# 9. Predict marks for a new student
new_student = np.array([1, 7.5, 90, 8])
predicted_marks = new_student @ coefficients

print("Predicted marks:", round(predicted_marks, 2))
