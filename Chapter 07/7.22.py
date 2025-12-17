import requests
url = "https://api.example.com/data?api_key=EXPOSEDAPIKEY"
response = requests.get(url)
print(response.json())
