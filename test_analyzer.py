from ml_pipeline import TextAnalyzer
import json

analyzer = TextAnalyzer()

texts = ["I am so happy and excited today!", "I am extremely sad and depressed.", "I want to explore new ideas and create art."]

for t in texts:
    res = analyzer.analyze(t)
    print(f"Text: {t}")
    print(f"Personality: {json.dumps(res['personality'], indent=2)}")
    print(f"Dominant Emotion: {res['emotions']['dominant']}")
    print("-" * 20)
