import numpy as np
import cv2
import wave
import os
import struct
from utils.voice_processing import predict_voice_emotion
from utils.image_processing import predict_face_emotion
from utils.behaviour_processing import predict_behaviour_traits

def create_dummy_wav(filename):
    with wave.open(filename, 'w') as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(22050)
        # Write some random data
        data = struct.pack('<' + ('h'*1000), *np.random.randint(-32000, 32000, 1000))
        f.writeframes(data)

def create_dummy_image(filename):
    img = np.random.randint(0, 255, (100, 100), dtype=np.uint8)
    cv2.imwrite(filename, img)

def verify():
    print("Starting verification...")

    # 1. Voice
    print("Testing Voice Module...")
    dummy_wav = "test_audio.wav"
    create_dummy_wav(dummy_wav)
    try:
        res = predict_voice_emotion(dummy_wav)
        print(f"Voice Result: {res} (Success)")
    except Exception as e:
        print(f"Voice Failed: {e}")
    
    # 2. Image
    print("Testing Image Module...")
    dummy_img = "test_image.jpg"
    create_dummy_image(dummy_img)
    try:
        res = predict_face_emotion(dummy_img)
        print(f"Image Result: {res} (Success)")
    except Exception as e:
        print(f"Image Failed: {e}")

    # 3. Behaviour
    print("Testing Behaviour Module...")
    # App passes [[val, val, val]] -> shape (1,3)
    dummy_features = [[100, 0.5, 50]] 
    try:
        res = predict_behaviour_traits(dummy_features)
        print(f"Behaviour Result: {res} (Success)")
    except Exception as e:
        print(f"Behaviour Failed: {e}")

    # Cleanup
    if os.path.exists(dummy_wav):
        os.remove(dummy_wav)
    if os.path.exists(dummy_img):
        os.remove(dummy_img)
    
    print("Verification complete.")

if __name__ == "__main__":
    verify()
