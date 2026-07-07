import librosa
import numpy as np
import os

def check_librosa():
    print(f"Librosa version: {librosa.__version__}")
    try:
        # Create a dummy silent wav
        sr = 22050
        duration = 1
        y = np.zeros(sr * duration)
        dummy_path = "dummy_test.wav"
        # We need something to write it... scipy?
        from scipy.io import wavfile
        wavfile.write(dummy_path, sr, y.astype(np.float32))
        
        print(f"Loading dummy wav with librosa...")
        y_loaded, sr_loaded = librosa.load(dummy_path)
        print(f"Success! Loaded {len(y_loaded)} samples at {sr_loaded}Hz")
        os.remove(dummy_path)
    except Exception as e:
        print(f"Error checking librosa: {e}")

if __name__ == "__main__":
    check_librosa()
