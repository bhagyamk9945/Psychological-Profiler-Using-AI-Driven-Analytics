try:
    import flask_sqlalchemy
    print("flask_sqlalchemy: OK")
except ImportError as e:
    print(f"flask_sqlalchemy: MISSING ({e})")

try:
    import tensorflow
    print("tensorflow: OK")
except ImportError as e:
    print(f"tensorflow: MISSING ({e})")

try:
    import joblib
    print("joblib: OK")
except ImportError as e:
    print(f"joblib: MISSING ({e})")
