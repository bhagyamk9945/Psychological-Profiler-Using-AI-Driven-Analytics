import librosa
import os

try:
    path = "not_an_audio.wav"
    with open(path, "w") as f:
        f.write("This is definitely not an audio file.")
    
    print(f"Attempting to load non-audio file: {path}")
    y, sr = librosa.load(path)
    print("Loaded successfully (surprisingly)")
except Exception as e:
    print(f"Caught expected error: {e}")
finally:
    if os.path.exists(path):
        os.remove(path)
