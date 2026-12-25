import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Load dataset
dataframe = pd.read_csv('churn_modelling.csv')

# Independent and dependent features
X = dataframe.iloc[:, 3:13]
Y = dataframe.iloc[:, 13]

# One-hot encoding
geography = pd.get_dummies(X['Geography'], drop_first=True)
gender = pd.get_dummies(X['Gender'], drop_first=True)

# Drop original categorical columns
X.drop(['Geography', 'Gender'], axis=1, inplace=True)

# Concatenate encoded columns
X = pd.concat([X, geography, gender], axis=1)

print(X.head())

# Train-test split
from sklearn.model_selection import train_test_split

X_train, X_test, y_train, y_test = train_test_split(
    X, Y, test_size=0.2, random_state=0
)

# Feature scaling
from sklearn.preprocessing import StandardScaler

sc = StandardScaler()

X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)

print(X_train.shape)

# ANN
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout, LeakyReLU, PReLU, ELU

classifier = Sequential()

# Input layer + first hidden layer
classifier.add(Dense(units=11, activation='relu', input_dim=X_train.shape[1]))

# Hidden layers
classifier.add(Dense(units=7, activation='relu'))
classifier.add(Dense(units=6, activation='relu'))

# Output layer
classifier.add(Dense(units=1, activation='sigmoid'))

# Optimizer
opt = tf.keras.optimizers.Adam(learning_rate=0.01)

# Compile model
classifier.compile(
    optimizer=opt,
    loss='binary_crossentropy',
    metrics=['accuracy']
)

# Early stopping
earlystopping = tf.keras.callbacks.EarlyStopping(
    monitor='val_loss',
    min_delta=0.0001,
    patience=20,
    verbose=1,
    restore_best_weights=True
)

# Train model
model_history = classifier.fit(
    X_train,
    y_train,
    validation_split=0.33,
    batch_size=10,
    epochs=100,
    callbacks=[earlystopping],
    verbose=1
)

# History keys
print(model_history.history.keys())

# Plot accuracy
plt.plot(model_history.history['accuracy'])
plt.plot(model_history.history['val_accuracy'])

plt.title('Model Accuracy')
plt.ylabel('Accuracy')
plt.xlabel('Epoch')
plt.legend(['Train', 'Validation'])

plt.show()

# Plot loss
plt.plot(model_history.history['loss'])
plt.plot(model_history.history['val_loss'])

plt.title('Model Loss')
plt.ylabel('Loss')
plt.xlabel('Epoch')
plt.legend(['Train', 'Validation'])

plt.show()
print("\nModel Weights:")
print(classifier.get_weights())
y_pred_prob = classifier.predict(X_test)

y_pred = (y_pred_prob > 0.5).astype(int)

print("\nFirst 10 Predictions:")
print(y_pred[:10])
from sklearn.metrics import confusion_matrix, classification_report

cm = confusion_matrix(y_test, y_pred)

print("\nConfusion Matrix:")
print(cm)

print("\nClassification Report:")
print(classification_report(y_test, y_pred))
print(classifier.add(Dropout(0.3)))  # Prints None
