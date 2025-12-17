
import requests

def simulate_login(endpoint, username, wrong_password, attempts=5):
    for _ in range(attempts):
        response = requests.post(endpoint, json={"username": username, "password": wrong_password})
        print(f"Attempted login with status code: {response.status_code}")

simulate_login("https://your-login-endpoint.com/api/login", "admin", "wrongpass")
