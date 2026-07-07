import cv2
import os
from ml_pipeline.image import ImageAnalyzer

analyzer = ImageAnalyzer()

# List some files in uploads to test
upload_dir = "static/uploads"
if os.path.exists(upload_dir):
    files = [f for f in os.listdir(upload_dir) if f.endswith(('.jpg', '.jpeg', '.png'))]
    if files:
        test_file = os.path.join(upload_dir, files[-1])
        print(f"Testing with: {test_file}")
        res = analyzer.analyze(test_file)
        print(f"Result: {res['emotion']}")
        print(f"Micro: {res['micro_expressions']['detected']}")
        if res['micro_expressions']['detected']:
            print(f"Metrics: {res['micro_expressions']['metrics']}")
    else:
        print("No images found in uploads")
else:
    print("Uploads directory not found")
