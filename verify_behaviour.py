from utils.behaviour_processing import predict_behaviour_traits
import numpy as np

with open("verify_result.txt", "w") as f:
    f.write("Starting Behaviour Test...\n")
    try:
        # App passes [[val, val, val]] -> shape (1,3)
        dummy_features = [[100, 0.5, 50]] 
        res = predict_behaviour_traits(dummy_features)
        f.write(f"Behaviour Result: {res} (Success)\n")
    except Exception as e:
        f.write(f"Behaviour Failed: {e}\n")
