import pickle
import numpy as np

# Load behaviour model
with open("models/behaviour_model.pkl", "rb") as f:
    model = pickle.load(f)

# Dummy prediction function
def predict_behaviour_traits(features):
    """
    features: list or numpy array of shape (10,)
    Returns: predicted class as int (0-4)
    """
    features = np.array(features).reshape(1, -1)
    pred = model.predict(features)
    return int(pred[0])
