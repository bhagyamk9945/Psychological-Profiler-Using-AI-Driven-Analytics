import pickle
import numpy as np

# Load questionnaire model
with open("models/questionnaire_model.pkl", "rb") as f:
    rule_model = pickle.load(f)

# Dummy predict function
def predict_questionnaire_personality(features):
    """
    features: list or numpy array of shape (10,)
    Returns: predicted class as int (0-4)
    """
    features = np.array(features).reshape(1, -1)
    pred = rule_model.predict(features)
    return int(pred[0])
