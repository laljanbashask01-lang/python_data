import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score


# Load data
df = pd.read_csv('TelcoCustomerChurn.csv')

# Check for missing values
print(df.isnull().sum())

# Gender mapping
df['gender'] = df['gender'].map({'Female': 0, 'Male': 1})
print(df['gender'].astype(int).head())

# Partner mapping
df['Partner'] = df['Partner'].map({'No': 0, 'Yes': 1})
print(df['Partner'].astype(int).head())

# Dependents
df['Dependents'] = df['Dependents'].map({'No': 0, 'Yes': 1})
print(df['Dependents'].astype(int).head())

# PhoneService
df['PhoneService'] = df['PhoneService'].map({'No': 0, 'Yes': 1})
df['PaperlessBilling'] = df['PaperlessBilling'].map({'Yes': 1, 'No': 0})

print(df['PhoneService'].astype(int).head())

# MultipleLines
df['MultipleLines'] = df['MultipleLines'].replace({'No': 0, 'Yes': 1, 'No phone service': 0})
print(df['MultipleLines'].isnull().sum())

# Convert TotalCharges to numeric
df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')
df['TotalCharges'].fillna(df['TotalCharges'].median(), inplace=True)
print(df['TotalCharges'].isnull().sum())

# Create a new feature
df['ChargesPerMonth'] = df['TotalCharges'] / (df['tenure'] + 1)

# Visualizations
sns.countplot(x='Churn', data=df)
plt.title("Churn Distribution")
plt.show()

sns.histplot(df['MonthlyCharges'], kde=True)
plt.title("Distribution of Monthly Charges")
plt.show()

# One-hot encoding
df_encoded = pd.get_dummies(df, drop_first=True)

# Standard Scaling
sc = StandardScaler()
numeric_cols = ['tenure', 'MonthlyCharges', 'TotalCharges', 'ChargesPerMonth']
df_encoded[numeric_cols] = sc.fit_transform(df_encoded[numeric_cols])

print(df_encoded[numeric_cols].head())
df.drop('customerID',axis=1,inplace=True)
print(df.info())
cols_to_map = ['OnlineSecurity', 'OnlineBackup', 'DeviceProtection', 
               'TechSupport', 'StreamingTV', 'StreamingMovies']
for col in cols_to_map:
    df[col] = df[col].replace({'Yes': 1, 'No': 0, 'No internet service': 0})
print(df.head())
df = pd.get_dummies(df, columns=['InternetService', 'Contract', 'PaymentMethod'], drop_first=True)

# Convert 'Churn' column to dummy variables
df_encoded = pd.get_dummies(df, columns=['Churn'], drop_first=True)
print(df.info())
print(df_encoded.info())
X = df_encoded.drop('Churn_Yes', axis=1)
y = df_encoded['Churn_Yes']

# === STEP 3: Split Dataset into Train and Test === #
X_train, X_test, y_train, y_test = train_test_split(
    X, y, 
    test_size=0.2, 
    random_state=42, 
    stratify=y
)

# === STEP 4: Train the Logistic Regression Model === #
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# === STEP 5: Predict on Test Data === #
y_pred = model.predict(X_test)

# === STEP 6: Evaluate the Model === #
print("Confusion Matrix:")
print(confusion_matrix(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("Accuracy Score:", accuracy_score(y_test, y_pred))

# === STEP 7: Simulate Deployment: Predict on New Data === #
# Example new customer (make sure the features match X.columns in order!)
new_customer = np.array([[  # one row of input features
    0.5,    # tenure (scaled)
    0.6,    # MonthlyCharges (scaled)
    0.7,    # TotalCharges (scaled)
    0.3,    # ChargesPerMonth (scaled)
    # continue adding values in same order as X.columns...
]]).reshape(1, -1)

# Predict
prediction = model.predict(new_customer)
print("\nPredicted Churn (1 = Yes, 0 = No):", prediction[0])