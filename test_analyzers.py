import sys
import os

# Add the current directory to path so we can import backend/ml_pipeline
sys.path.append(os.getcwd())

print("Testing TextAnalyzer...")
try:
    from ml_pipeline.text import TextAnalyzer
    t = TextAnalyzer()
    print("TextAnalyzer initialized.")
    res = t.analyze("I am very happy today! This is amazing.")
    print("Text analysis result:", res)
except Exception as e:
    print("TextAnalyzer FAILED:", e)

print("\nTesting AudioAnalyzer...")
try:
    from ml_pipeline.audio import AudioAnalyzer
    # Create a dummy .wav if needed or skip actual analysis
    a = AudioAnalyzer()
    print("AudioAnalyzer initialized.")
    # res = a.analyze("test.wav") # Skip unless we have a file
except Exception as e:
    print("AudioAnalyzer FAILED:", e)

print("\nTesting ImageAnalyzer...")
try:
    from ml_pipeline.image import ImageAnalyzer
    i = ImageAnalyzer()
    print("ImageAnalyzer initialized.")
except Exception as e:
    print("ImageAnalyzer FAILED:", e)

print("\nTesting BehaviorAnalyzer...")
try:
    from ml_pipeline.behavior import BehaviorAnalyzer
    b = BehaviorAnalyzer()
    print("BehaviorAnalyzer initialized.")
    res = b.analyze(50.0, 5.0, 500.0)
    print("Behavior analysis result:", res)
except Exception as e:
    print("BehaviorAnalyzer FAILED:", e)

print("\nTesting MultimodalFusion...")
try:
    from ml_pipeline.fusion import MultimodalFusion
    f = MultimodalFusion()
    print("MultimodalFusion initialized.")
except Exception as e:
    print("MultimodalFusion FAILED:", e)
