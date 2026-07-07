import pickle
import os
from sklearn.linear_model import LogisticRegression
import numpy as np

# Create 'models' folder if it doesn't exist
os.makedirs("models", exist_ok=True)

# Dummy dataset: 3 features (Typing Speed, Error Rate, Mouse Speed), 5 classes
X = np.random.rand(100, 3)  # 100 samples, 3 features
y = np.random.randint(0, 5, 100)  # 5 classes

# Train a simple logistic regression
model = LogisticRegression(max_iter=200)
model.fit(X, y)

# Save the model
with open("models/behaviour_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✔ Dummy behaviour_model.pkl created successfully!")
