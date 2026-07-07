# utils/train_voice_model.py
import os
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Input

# Create 'models' folder if it doesn't exist
os.makedirs("models", exist_ok=True)

# Dummy model with 10 input features and 5 output classes
model = Sequential([
    Input(shape=(10,)),  # 10 dummy features
    Dense(32, activation='relu'),
    Dense(5, activation='softmax')  # 5 emotion classes
])

model.compile(optimizer='adam', loss='sparse_categorical_crossentropy', metrics=['accuracy'])

# Save the model
model.save("models/voice_model.h5")

print("✔ Dummy voice_model.h5 created successfully!")
