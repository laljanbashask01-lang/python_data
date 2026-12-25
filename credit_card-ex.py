# 1. Import required libraries
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix, classification_report, roc_auc_score
from imblearn.over_sampling import SMOTE
from imblearn.under_sampling import RandomUnderSampler
import warnings
warnings.filterwarnings("ignore")

# 2. Load and preprocess the dataset
df = pd.read_csv("creditcard.csv")

# Scale 'Amount' and drop 'Time'
print(df['Amount'])
df['Amount'] = StandardScaler().fit_transform(df[['Amount']])
print(df['Amount'])
df.drop('Time', axis=1, inplace=True)

# Split into features and target
X = df.drop('Class', axis=1)
y = df['Class']

# 3. Train-test split (stratify to preserve class ratio)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y)

# 4. Resampling

# 4.1 Apply SMOTE (oversampling minority class)
smote = SMOTE(random_state=42)
X_train_smote, y_train_smote = smote.fit_resample(X_train, y_train)

# 4.2 Apply Random Under Sampling (reducing majority class)
rus = RandomUnderSampler(random_state=42)
X_train_rus, y_train_rus = rus.fit_resample(X_train, y_train)

# 5. Train models

# 5.1 Logistic Regression on SMOTE data
lr = LogisticRegression(max_iter=1000)
lr.fit(X_train_smote, y_train_smote)
y_pred_lr = lr.predict(X_test)
y_proba_lr = lr.predict_proba(X_test)[:, 1]

# 5.2 Random Forest on Under-sampled data
rf = RandomForestClassifier(class_weight='balanced', random_state=42)
rf.fit(X_train_rus, y_train_rus)
y_pred_rf = rf.predict(X_test)
y_proba_rf = rf.predict_proba(X_test)[:, 1]

# 6. Evaluation

print("=== Logistic Regression with SMOTE ===")
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred_lr))
print("Classification Report:\n", classification_report(y_test, y_pred_lr))
print("AUC Score:", roc_auc_score(y_test, y_proba_lr))

print("\n=== Random Forest with UnderSampling ===")
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred_rf))
print("Classification Report:\n", classification_report(y_test, y_pred_rf))
print("AUC Score:", roc_auc_score(y_test, y_proba_rf))
