try:
    import mediapipe as mp
    print("MEDIAPIPE_OK")
except Exception as e:
    print(f"MEDIAPIPE_ERROR: {e}")
