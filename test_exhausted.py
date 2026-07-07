from ml_pipeline.text import TextAnalyzer

def test():
    analyzer = TextAnalyzer()
    text = "exhausted"
    res = analyzer.analyze(text)
    print(f"Text: {text}")
    print(f"Sentiment Label: {res['sentiment']['label']}")
    print(f"Dominant Emotion: {res['emotions']['dominant']}")
    print(f"Emotion Confidence: {res['emotions']['confidence']}")
    print(f"Sadness Score: {res['emotions']['scores'].get('sadness')}")

if __name__ == "__main__":
    test()
