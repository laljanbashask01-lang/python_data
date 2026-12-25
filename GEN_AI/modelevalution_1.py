from sklearn.datasets import load_iris
from sklearn.model_selection import (
    train_test_split,
    cross_val_score,
    GridSearchCV
)
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression

# Load Dataset
X, y = load_iris(return_X_y=True)

# -------------------------------
# 1. Train-Test Split
# -------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

print("Training Samples:", len(X_train))
print("Testing Samples:", len(X_test))

# -------------------------------
# 2. Cross Validation
# -------------------------------
dt = DecisionTreeClassifier(random_state=42)

cv_scores = cross_val_score(dt, X, y, cv=5)

print("\nCross Validation Scores:")
print(cv_scores)
print("Average CV Accuracy:", cv_scores.mean())

# -------------------------------
# 3. Model Selection
# -------------------------------
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Decision Tree": DecisionTreeClassifier(random_state=42),
    "Random Forest": RandomForestClassifier(random_state=42)
}

print("\nModel Comparison:")

for name, model in models.items():
    scores = cross_val_score(model, X, y, cv=5)
    print(f"{name}: {scores.mean():.4f}")

# -------------------------------
# 4. Hyperparameter Tuning
# -------------------------------
param_grid = {
    "max_depth": [2, 3, 4, 5, None],
    "min_samples_split": [2, 5, 10]
}

grid = GridSearchCV(
    DecisionTreeClassifier(random_state=42),
    param_grid,
    cv=5,
    scoring="accuracy"
)

grid.fit(X, y)

print("\nBest Parameters:")
print(grid.best_params_)

print("Best CV Accuracy:")
print(grid.best_score_)

# -------------------------------
# 5. Overfitting Detection
# -------------------------------
best_model = grid.best_estimator_

best_model.fit(X_train, y_train)

train_acc = best_model.score(X_train, y_train)
test_acc = best_model.score(X_test, y_test)

print("\nOverfitting Check")
print("Training Accuracy:", train_acc)
print("Testing Accuracy :", test_acc)

if train_acc - test_acc > 0.1:
    print("Model may be overfitting")
else:
    print("Model generalizes well")