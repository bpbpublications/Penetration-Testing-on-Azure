import requests
endpoint = "http://169.254.169.254/metadata/identity/oauth2/token"
headers = {"Metadata": "true"}
params = {
    "resource": "https://management.azure.com/",
    "api-version": "2018-02-01"
}
response = requests.get(endpoint, headers=headers, params=params)
if response.status_code == 200:
    token = response.json()['access_token']
    print(f"Access Token: {token[:50]}...")
else:
    print(f"Failed to retrieve token: {response.status_code}")
