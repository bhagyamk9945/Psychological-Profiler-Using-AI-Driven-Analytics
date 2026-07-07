import sys
print(f"Python version: {sys.version}")
try:
    import mediapipe as mp
    print(f"MediaPipe version: {mp.__version__}")
    print("SUCCESS: MediaPipe imported")
except ImportError as e:
    print(f"IMPORT ERROR: {e}")
except Exception as e:
    print(f"OTHER ERROR: {e}")

import cv2
print(f"OpenCV version: {cv2.__version__}")
