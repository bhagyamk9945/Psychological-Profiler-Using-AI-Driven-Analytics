import requests
import os

def test_local_api():
    url = "http://127.0.0.1:8000/health"
    try:
        print(f"Checking {url}...")
        r = requests.get(url, timeout=5)
        print(f"Status: {r.status_code}")
        print(f"Response: {r.json()}")
    except Exception as e:
        print(f"Request failed: {e}")

if __name__ == "__main__":
    test_local_api()
