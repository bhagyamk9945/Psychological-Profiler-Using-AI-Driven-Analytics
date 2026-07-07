import requests

def test_backend():
    try:
        r = requests.get("http://127.0.0.1:8000/", timeout=5)
        print("Root Status:", r.status_code)
        print("Root Response:", r.json())
        
        health = requests.get("http://127.0.0.1:8000/health", timeout=5)
        print("Health Status:", health.status_code)
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    test_backend()
