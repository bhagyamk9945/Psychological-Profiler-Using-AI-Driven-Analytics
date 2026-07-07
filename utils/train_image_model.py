import os
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Input

# Make sure 'models' folder exists
os.makedirs("models", exist_ok=True)

# Dummy model: 20 input features, 5 output classes (e.g., face emotions)
model = Sequential([
    Input(shape=(20,)),  # 20 dummy features
    Dense(32, activation='relu'),
    Dense(5, activation='softmax')
])

model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])

# Save the dummy model
model.save("models/image_model.h5")

print("✔ Dummy image_model.h5 created successfully!")
