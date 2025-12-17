import requests
url = "https://api.example.com/data"
headers = {"Authorization": "Bearer VALID_TOKEN"}
for i in range(15):
    response = requests.get(url, headers=headers)
    print(f"Attempt {i+1}: {response.status_code}")
