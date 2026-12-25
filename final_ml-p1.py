import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import confusion_matrix
from sklearn.metrics import mean_squared_error, r2_score
study_hours = [1,2,3,4,5,6,7,8,9,10]
exam_scores = [50,55,65,70,75,78,85,88,90,95]
df = pd.DataFrame({
    'StudyHours': study_hours,
    'ExamScore': exam_scores
})
print(df.head())
X = df[['StudyHours']]  # Independent variable (input)
y = df['ExamScore'] 
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
l=LinearRegression()
l.fit(X_train,y_train)
y_pred=l.predict(X_test)
print("Mean Squared Error:", mean_squared_error(y_test, y_pred))
print("R² Score:", r2_score(y_test, y_pred))
new_score = l.predict([[9]])

print(new_score[0])