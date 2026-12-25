import pandas as pd
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# Dataset
data = {'Hours': [1, 2, 3, 4, 5], 'Marks': [20, 40, 50, 65, 80]}
df = pd.DataFrame(data)

# Features and Target
X = df[['Hours']]
y = df['Marks']

# Model
model = LinearRegression()
model.fit(X, y)

# Prediction
predicted = model.predict([[6]])
print("Predicted Marks for 6 hours:", predicted[0])

# Plot
plt.scatter(X, y, color='blue')
plt.plot(X, model.predict(X), color='red')
plt.xlabel("Hours")
plt.ylabel("Marks")
plt.title("Linear Regression Example")
plt.show()
