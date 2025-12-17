url = "https://snowcapcyber.azurewebsites.net/api/login"
for i in range(1000):
    response = requests.post(url, data={"username": "admin", "password": "password"})
    if response.status_code == 429:
        print(f"Rate limiting enforced after {i} attempts.")
        break
    time.sleep(0.05)  # Reduce delay for more aggressive testing
