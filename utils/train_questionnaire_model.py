import pickle
import os
from sklearn.linear_model import LogisticRegression
import numpy as np

# Make sure 'models' folder exists
os.makedirs("models", exist_ok=True)

# Dummy dataset: 10 features, 5 personality types
X = np.random.rand(100, 10)  # 100 samples, 10 features
y = np.random.randint(0, 5, 100)  # 5 classes

# Train logistic regression
rule_model = LogisticRegression(max_iter=200)
rule_model.fit(X, y)

# Save the model
with open("models/questionnaire_model.pkl", "wb") as f:
    pickle.dump(rule_model, f)

print("✔ Dummy questionnaire_model.pkl created successfully!")
