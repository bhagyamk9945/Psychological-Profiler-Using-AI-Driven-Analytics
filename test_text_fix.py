import requests
import json

# Setup
BASE_URL = "http://localhost:8000"
TEST_EMAIL = "test_user_unique@example.com"
TEST_PASS = "test_password"
TEST_NAME = "Test User"

def run_test():
    # 1. Register test user
    print("\n[1] Registering user...")
    reg_res = requests.post(f"{BASE_URL}/auth/register", json={
        "name": TEST_NAME,
        "email": TEST_EMAIL,
        "password": TEST_PASS,
        "role": "user"
    })
    if reg_res.status_code != 200:
        print(f"Registration failed: {reg_res.text}")
        # Maybe already exists, proceed to login
    else:
        print("Registration successful.")

    # 2. Login
    print("\n[2] Logging in...")
    login_data = {"username": TEST_EMAIL, "password": TEST_PASS}
    login_res = requests.post(f"{BASE_URL}/auth/login", data=login_data)
    if login_res.status_code != 200:
        print(f"Login failed: {login_res.text}")
        return
    
    token = login_res.json().get("access_token")
    headers = {"Authorization": f"Bearer {token}"}
    print("Login successful.")

    # 3. Test Text Analysis with long and short text
    test_texts = [
        "I am very happy today! This project is amazing and I love working on it. Everything is wonderful.",
        "This is a total disaster. I am incredibly stressed out and overwhelmed by this situation. I feel hopeless and overwhelmed.",
        "Wait, what? I am shocked. This is totally unexpected and surprising. WOW!",
        "I'm feeling okay. Just a normal day with regular stuff happening. Nothing special."
    ]

    print("\n[3] Testing Text Analysis...")
    for i, t in enumerate(test_texts):
        print(f"\n--- Test {i+1} ---")
        print(f"Input: {t[:50]}...")
        res = requests.post(f"{BASE_URL}/analyze/text", data={"text": t}, headers=headers)
        if res.status_code == 200:
            data = res.json()
            print(f"Dominant Emotion: {data['emotions']['dominant']}")
            print(f"Sentiment: {data['sentiment']['label']}")
            print(f"Stress Score: {data['stress_analysis']['stress_score']}")
            # In personality, look for reasonable values (not all 0.3)
            p = data['personality']
            print(f"Personality: O:{p['Openness']}, C:{p['Conscientiousness']}, E:{p['Extraversion']}, A:{p['Agreeableness']}, N:{p['Neuroticism']}")
        else:
            print(f"Analysis failed: {res.text}")

if __name__ == "__main__":
    run_test()
