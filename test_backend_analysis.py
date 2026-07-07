import os
import sys
import cv2
import numpy as np

# Add current directory to path
sys.path.append(os.getcwd())

from ml_pipeline.image import ImageAnalyzer

def test_analysis():
    analyzer = ImageAnalyzer()
    img_path = r"C:/Users/BASAVA-COMP/.gemini/antigravity/brain/4b156556-ed25-484b-b65f-62dee1c672fe/uploaded_media_1770060286531.png"
    
    if not os.path.exists(img_path):
        print(f"Error: Image not found at {img_path}")
        return

    try:
        print(f"Starting analysis for {img_path}...")
        results = analyzer.analyze(img_path)
        print("Analysis successful!")
        print(results)
    except Exception as e:
        print(f"Analysis FAILED: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_analysis()
