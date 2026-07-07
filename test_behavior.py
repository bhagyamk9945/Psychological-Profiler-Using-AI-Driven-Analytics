from ml_pipeline import BehaviorAnalyzer

try:
    analyzer = BehaviorAnalyzer()
    print("Analyzer initialized.")
    results = analyzer.analyze(60.0, 5.0, 500.0)
    print("Analysis results:")
    print(results)
except Exception as e:
    print(f"Error during analysis: {e}")
    import traceback
    traceback.print_exc()
