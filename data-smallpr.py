import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import pickle

# 2. Load Data
df = pd.read_csv('train.csv')

# 3. Basic Information
print(df.head())
print(df.info())
print(df.describe())

# 4. Check for Missing Values
print(df.isnull().sum())

# 5. Data Cleaning
# Fill missing Age values with mean
df['Age'].fillna(df['Age'].mean(), inplace=True)
# Fill missing Embarked values with mode
df['Embarked'].fillna(df['Embarked'].mode()[0], inplace=True)
# Drop Cabin because too many missing values
df.drop(columns=['Cabin'], inplace=True)
# Drop duplicates
df.drop_duplicates(inplace=True)

# 6. Feature Engineering
# Create FamilySize
df['FamilySize'] = df['SibSp'] + df['Parch'] + 1

# Encode Sex column
df['Sex'] = df['Sex'].map({'male': 0, 'female': 1})

# One-hot encode Embarked
df = pd.get_dummies(df, columns=['Embarked'], drop_first=True)

# Binning Age into groups
df['AgeGroup'] = pd.cut(df['Age'], bins=[0, 12, 18, 35, 60, 100],
                        labels=['Child', 'Teen', 'YoungAdult', 'Adult', 'Senior'])
# One-hot encode AgeGroup
df = pd.get_dummies(df, columns=['AgeGroup'], drop_first=True)

# 7. Exploratory Data Analysis (Visualization)
sns.countplot(data=df, x='Survived')
plt.title('Survival Count')
plt.show()

sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
plt.title('Feature Correlation')
plt.show()

# 8. Feature Selection
X = df.drop(['Survived', 'PassengerId', 'Name', 'Ticket'], axis=1)
y = df['Survived']

# 9. Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 10. Model Building
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# 11. Model Evaluation
y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))

# 12. Save the Model
with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("Model saved successfully!")

# Model Deployment hint:
# Later you can use Flask or FastAPI to load 'model.pkl' and create a prediction API.
 
