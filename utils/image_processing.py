import numpy as np
import cv2

# Remove top-level load
model = None

def extract_features(filepath):
    """
    Extracts 20 features from an image (simple resize and flatten for dummy model).
    """
    try:
        img = cv2.imread(filepath, cv2.IMREAD_GRAYSCALE)
        if img is None:
            raise ValueError("Image not found or invalid format")
        
        # Resize to 4x5 to get 20 pixels/features
        img_resized = cv2.resize(img, (5, 4)) 
        features = img_resized.flatten()
        return features
    except Exception as e:
        print(f"Error processing image: {e}")
        return np.zeros(20) # Return zeros on error

def predict_face_emotion(filepath):
    """
    filepath: path to the image file
    Returns: predicted class as int (0-4)
    """
    global model
    if model is None:
        from tensorflow.keras.models import load_model
        model = load_model("models/image_model.h5")

    features = extract_features(filepath)
    features = np.array(features).reshape(1, -1)
    pred = model.predict(features)
    class_index = np.argmax(pred, axis=1)[0]
    return class_index
