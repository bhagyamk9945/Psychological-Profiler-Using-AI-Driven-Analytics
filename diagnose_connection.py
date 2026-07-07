import socket
import time
import requests
import sys

def check_port(host, port):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex((host, port)) == 0

def check_http(url):
    try:
        r = requests.get(url, timeout=2)
        return r.status_code
    except Exception as e:
        return str(e)

print("Checking backend on port 8000...")
if check_port("127.0.0.1", 8000):
    print("Port 8000 is OPEN.")
    print(f"HTTP Status: {check_http('http://127.0.0.1:8000/')}")
else:
    print("Port 8000 is CLOSED.")

