from app import app, db, UserProfile
from utils.text_processing import predict_text_personality
import json
import os

def verify_features():
    print("Verifying Features...")
    
    # 1. Test Text Processing -> OCEAN
    print("\n[1] Testing Text OCEAN output...")
    text = "I like to party and meet new people."
    ocean = predict_text_personality(text)
    print(f"Result: {ocean}")
    if isinstance(ocean, dict) and 'Openness' in ocean:
        print("✔ OCEAN Dict structure valid")
    else:
        print("❌ OCEAN Dict structure INVALID")

    # 2. Test DB Persistence
    print("\n[2] Testing Database Persistence...")
    if os.path.exists("profiles.db"):
        os.remove("profiles.db") # Clean start
    
    with app.app_context():
        db.create_all() # Should create profiles.db
        
        # Simulate saving a profile
        profile = UserProfile(
            input_type='test_text',
            input_data='Test Content',
            prediction_results=json.dumps(ocean)
        )
        db.session.add(profile)
        db.session.commit()
        
        # Read back
        saved = UserProfile.query.first()
        if saved:
            print(f"✔ Record saved: ID={saved.id}, Type={saved.input_type}")
            print(f"  Data: {saved.prediction_results}")
        else:
            print("❌ Database save FAILED")

if __name__ == "__main__":
    import sys
    with open("verification_log.txt", "w") as log:
        sys.stdout = log
        verify_features()
