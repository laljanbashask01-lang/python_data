import tensorflow as tf
from tensorflow.keras import datasets,layers,models
import matplotlib.pyplot as plt
import numpy as np

# ---------------------------
# Load Dataset
# ---------------------------

(X_train,y_train),(X_test,y_test)=datasets.cifar10.load_data()

print("Training Shape:",X_train.shape)
print("Testing Shape :",X_test.shape)

# ---------------------------
# Normalize
# ---------------------------

X_train=X_train/255.0
X_test=X_test/255.0

# ---------------------------
# Class Names
# ---------------------------

class_names=[
'airplane',
'automobile',
'bird',
'cat',
'deer',
'dog',
'frog',
'horse',
'ship',
'truck'
]

# ---------------------------
# Display Sample Image
# ---------------------------

plt.figure(figsize=(4,4))
plt.imshow(X_train[0])
plt.title(class_names[y_train[0][0]])
plt.show()

# ---------------------------
# CNN Model
# ---------------------------

model=models.Sequential()

# Convolution Layer 1
model.add(
    layers.Conv2D(
        filters=32,
        kernel_size=(3,3),
        activation='relu',
        padding='same',
        input_shape=(32,32,3)
    )
)

# Max Pooling
model.add(
    layers.MaxPooling2D(
        pool_size=(2,2)
    )
)

# Convolution Layer 2
model.add(
    layers.Conv2D(
        filters=64,
        kernel_size=(3,3),
        activation='relu',
        padding='same'
    )
)

# Max Pooling
model.add(
    layers.MaxPooling2D(
        pool_size=(2,2)
    )
)

# Convolution Layer 3
model.add(
    layers.Conv2D(
        filters=128,
        kernel_size=(3,3),
        activation='relu',
        padding='same'
    )
)

# Max Pooling
model.add(
    layers.MaxPooling2D(
        pool_size=(2,2)
    )
)

# Flatten
model.add(
    layers.Flatten()
)

# Dense Layer
model.add(
    layers.Dense(
        128,
        activation='relu'
    )
)

# Output Layer
model.add(
    layers.Dense(
        10,
        activation='softmax'
    )
)

# ---------------------------
# Model Summary
# ---------------------------

model.summary()

# ---------------------------
# Compile
# ---------------------------

model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

# ---------------------------
# Train
# ---------------------------

history=model.fit(
    X_train,
    y_train,
    epochs=10,
    validation_data=(X_test,y_test)
)

# ---------------------------
# Evaluate
# ---------------------------

test_loss,test_accuracy=model.evaluate(
    X_test,
    y_test
)

print("\nTest Accuracy:",test_accuracy)

# ---------------------------
# Prediction
# ---------------------------

predictions=model.predict(X_test)

index=10

predicted_class=np.argmax(
    predictions[index]
)

actual_class=y_test[index][0]

print("\nActual:",
      class_names[actual_class])

print("Predicted:",
      class_names[predicted_class])

# ---------------------------
# Display Prediction
# ---------------------------

plt.figure(figsize=(4,4))
plt.imshow(X_test[index])

plt.title(
f"Actual: {class_names[actual_class]}\nPredicted: {class_names[predicted_class]}"
)

plt.show()