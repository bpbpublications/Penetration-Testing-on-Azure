import requests
url = "https://example-app-service.azurewebsites.net/.env"
response = requests.get(url)
if response.status_code == 200:
    print("Exposed application settings:")
    print(response.text)
else:
    print("Application settings are secure.")
