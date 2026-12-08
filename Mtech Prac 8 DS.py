import numpy as np
import matplotlib.pyplot as plt

# 1. Generate synthetic data for two classes
np.random.seed(42)

class0 = np.random.randn(150, 2) * 1.2 + [-2, -2]
class1 = np.random.randn(150, 2) * 1.2 + [2, 2]

X = np.vstack((class0, class1))
y = np.array([0] * 150 + [1] * 150)

# Convert labels to -1 and +1 for SVM training
y_svm = np.where(y == 0, -1, 1)

# 2. Split data into training and testing sets
indices = np.random.permutation(len(X))
split = int(0.75 * len(X))

train_idx = indices[:split]
test_idx = indices[split:]

X_train = X[train_idx]
X_test = X[test_idx]
y_train = y_svm[train_idx]
y_test = y[test_idx]

# 3. Standardize features using training data only
mean = X_train.mean(axis=0)
std = X_train.std(axis=0)

X_train = (X_train - mean) / std
X_test = (X_test - mean) / std

# 4. Train a linear SVM-style classifier
learning_rate = 0.01
C = 1.0
epochs = 1000

weights = np.zeros(2)
bias = 0.0

for epoch in range(epochs):
    for i in range(len(X_train)):
        margin = y_train[i] * (
            np.dot(weights, X_train[i]) + bias
        )

        if margin >= 1:
            weights -= learning_rate * weights
        else:
            weights -= learning_rate * (
                weights - C * y_train[i] * X_train[i]
            )
            bias += learning_rate * C * y_train[i]

# 5. Predict test labels
scores = X_test @ weights + bias
pred = np.where(scores >= 0, 1, 0)

# 6. Calculate accuracy
accuracy = np.mean(pred == y_test)
print("Accuracy:", round(accuracy * 100, 2), "%")

# 7. Calculate confusion matrix without sklearn
cm = np.zeros((2, 2), dtype=int)

for actual, predicted in zip(y_test, pred):
    cm[actual, predicted] += 1

print("Confusion Matrix:")
print(cm)

# 8. Visualize the decision boundary
X_original = X
x_min, x_max = X_original[:, 0].min() - 1, X_original[:, 0].max() + 1
y_min, y_max = X_original[:, 1].min() - 1, X_original[:, 1].max() + 1

xx, yy = np.meshgrid(
    np.linspace(x_min, x_max, 200),
    np.linspace(y_min, y_max, 200)
)

grid = np.c_[xx.ravel(), yy.ravel()]
grid_scaled = (grid - mean) / std
Z = (grid_scaled @ weights + bias).reshape(xx.shape)

plt.contourf(xx, yy, Z >= 0, alpha=0.2)
plt.scatter(X[:, 0], X[:, 1], c=y, edgecolors="black")
plt.xlabel("Feature 1")
plt.ylabel("Feature 2")
plt.title("SVM-Style Classification Decision Boundary")
plt.show()
