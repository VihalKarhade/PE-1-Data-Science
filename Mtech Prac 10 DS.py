import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Create sales dataset
df = pd.DataFrame({
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug"],
    "sales": [120, 135, 128, 150, 165, 158, 180, 192],
    "advertising": [20, 22, 21, 25, 27, 26, 30, 32],
    "category": ["A", "B", "A", "C", "B", "A", "C", "B"]
})

# 1. Line chart
plt.plot(df["month"], df["sales"], marker="o")
plt.title("Monthly Sales")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()

# 2. Bar chart
df.groupby("category")["sales"].sum().plot(kind="bar")
plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Total Sales")
plt.show()

# 3. Scatter plot
plt.scatter(df["advertising"], df["sales"])
plt.title("Advertising vs Sales")
plt.xlabel("Advertising")
plt.ylabel("Sales")
plt.show()

# 4. Box plot
sns.boxplot(data=df, x="category", y="sales")
plt.title("Sales Distribution by Category")
plt.show()
