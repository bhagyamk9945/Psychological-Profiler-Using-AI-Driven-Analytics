import requests
import sys

def test_login():
    url = "http://localhost:8000/auth/login"
    data = {
        "username": "bmk1@gmail.com",
        "password": "password" # Adjust if you know the password
    }
    print(f"Testing login at {url}...")
    try:
        response = requests.post(url, data=data, timeout=5)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_login()
