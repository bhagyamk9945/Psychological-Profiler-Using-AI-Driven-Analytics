"""Test script to check for import errors"""
import sys
print("Python version:", sys.version)
print("\nTesting imports...\n")

try:
    print("1. Testing backend.main...")
    from backend.main import app
    print("   ✓ backend.main imported successfully")
except Exception as e:
    print(f"   ✗ Error: {e}")

try:
    print("\n2. Testing ml_pipeline...")
    from ml_pipeline import TextAnalyzer, AudioAnalyzer, ImageAnalyzer, BehaviorAnalyzer, MultimodalFusion
    print("   ✓ ml_pipeline imported successfully")
except Exception as e:
    print(f"   ✗ Error: {e}")

try:
    print("\n3. Testing backend.database...")
    from backend.database import engine, Base
    print("   ✓ backend.database imported successfully")
except Exception as e:
    print(f"   ✗ Error: {e}")

try:
    print("\n4. Testing backend.models...")
    from backend.models import User, Profile, AdminLog
    print("   ✓ backend.models imported successfully")
except Exception as e:
    print(f"   ✗ Error: {e}")

try:
    print("\n5. Testing backend.routers...")
    from backend.routers import auth, analysis, admin, reports
    print("   ✓ backend.routers imported successfully")
except Exception as e:
    print(f"   ✗ Error: {e}")

print("\n" + "="*50)
print("Import test complete!")
