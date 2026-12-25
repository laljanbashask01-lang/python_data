import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

train = pd.read_csv('Titanic-Dataset.csv')

print(train.head())

print(train.isnull())

sns.heatmap(
    train.isnull(),
    yticklabels=False,
    cbar=False,
    cmap='viridis'
)

plt.show()

sns.boxplot(
    x='Pclass',
    y='Age',
    data=train
)

plt.show()


def imp_age(row):
    Age = row['Age']
    Pclass = row['Pclass']

    if pd.isnull(Age):
        if Pclass == 1:
            return 39
        elif Pclass == 2:
            return 29
        else:
            return 24
    else:
        return Age

train['Age'] = train.apply(imp_age, axis=1)

sns.heatmap(
    train.isnull(),
    yticklabels=False,
    cbar=False,
    cmap='viridis'
)

plt.show()
print(train.info())
print(pd.get_dummies(train['Embarked'],drop_first=True).head())
sex = pd.get_dummies(train['Sex'], drop_first=True).astype(int)
embark = pd.get_dummies(train['Embarked'], drop_first=True).astype(int)
train = pd.concat([train, sex, embark], axis=1)
train.drop(['Name', 'Sex', 'Embarked', 'Cabin', 'Ticket', 'PassengerId'], axis=1, inplace=True)
print(train.head())
print(train.info())

# Logistic Regression
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.preprocessing import StandardScaler

# Define features and target
X = train.drop('Survived', axis=1)
y = train['Survived']

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Scale features
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Train model with more iterations
model = LogisticRegression(max_iter=1000)
model.fit(X_train_scaled, y_train)

# Predictions
y_pred = model.predict(X_test_scaled)

# Evaluate
print("\nAccuracy:", accuracy_score(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))
print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))

