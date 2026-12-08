import numpy as np
import matplotlib.pyplot as plt

# Step 1: Create dataset
hours = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
marks = np.array([42, 48, 53, 60, 64, 69, 74, 81, 85, 91])

# Step 2: Split data into training and testing sets
X_train = hours[:7]
y_train = marks[:7]

X_test = hours[7:]
y_test = marks[7:]

# Step 3: Train the linear regression model
slope, intercept = np.polyfit(X_train, y_train, 1)

# Step 4: Predict marks for test data
y_pred = slope * X_test + intercept

# Step 5: Calculate Mean Absolute Error (MAE)
mae = np.mean(np.abs(y_test - y_pred))

# Calculate R-squared (R2)
ss_res = np.sum((y_test - y_pred) ** 2)
ss_tot = np.sum((y_test - np.mean(y_test)) ** 2)
r2 = 1 - (ss_res / ss_tot)

# Display results
print("Slope:", round(slope, 2))
print("Intercept:", round(intercept, 2))
print("Actual marks:", y_test)
print("Predicted marks:", np.round(y_pred, 2))
print("MAE:", round(mae, 2))
print("R2 Score:", round(r2, 4))

# Step 6: Predict marks for 7.5 study hours
new_hours = 7.5
predicted_marks = slope * new_hours + intercept

print("Predicted marks for 7.5 hours:",
      round(predicted_marks, 2))

# Step 7: Visualize regression line
plt.scatter(hours, marks, color="blue", label="Actual marks")

x_line = np.linspace(hours.min(), hours.max(), 100)
y_line = slope * x_line + intercept

plt.plot(x_line, y_line, color="red", label="Regression line")

plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Simple Linear Regression")
plt.legend()
plt.grid(True)
plt.show()
Expected 
