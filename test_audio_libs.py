import librosa
import numpy as np
import os

try:
    print(f"Librosa version: {librosa.__version__}")
    # Create a dummy silent audio file
    import soundfile as sf
    dummy_path = "dummy_test.wav"
    sr = 22050
    duration = 1.0
    y = np.zeros(int(sr * duration))
    sf.write(dummy_path, y, sr)
    
    # Try to load it
    y_loaded, sr_loaded = librosa.load(dummy_path)
    print(f"Successfully loaded dummy audio. Shape: {y_loaded.shape}")
    
    # Try MFCC
    mfccs = librosa.feature.mfcc(y=y_loaded, sr=sr_loaded)
    print(f"Successfully calculated MFCCs. Shape: {mfccs.shape}")
    
    os.remove(dummy_path)
    print("Audio test passed.")
except Exception as e:
    print(f"Audio test failed: {e}")
    import traceback
    traceback.print_exc()
