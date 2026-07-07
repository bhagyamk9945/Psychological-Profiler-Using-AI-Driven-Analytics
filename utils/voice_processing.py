import numpy as np
import librosa

# Remove top-level load
model = None

def extract_features(filepath):
    """
    Extracts 10 MFCC features from an audio file.
    """
    try:
        print(f"DEBUG: Loading audio from: {filepath}")
        import os
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"File not found at: {filepath}")
            
        audio, sample_rate = librosa.load(filepath, res_type='kaiser_fast')
        mfccs = librosa.feature.mfcc(y=audio, sr=sample_rate, n_mfcc=10)
        mfccs_scaled_features = np.mean(mfccs.T, axis=0)
        return mfccs_scaled_features
    except Exception as e:
        print(f"Error processing audio file: {e}")
        return np.zeros(10) # Return zeros on failure to prevent crash

def predict_voice_emotion(filepath):
    """
    filepath: path to the audio file
    Returns: predicted class as int (0-4)
    """
    global model
    if model is None:
        from tensorflow.keras.models import load_model
        model = load_model("models/voice_model.h5")
        
    features = extract_features(filepath)
    features = np.array(features).reshape(1, -1)
    pred = model.predict(features)
    class_index = np.argmax(pred, axis=1)[0]
    return class_index
