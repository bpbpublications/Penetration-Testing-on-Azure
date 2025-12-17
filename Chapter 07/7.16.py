import requests
url = "https://example-app-service.scm.azurewebsites.net"
response = requests.get(url, auth=("username", "password"))
if response.status_code == 200:
    print("Access to Kudu management endpoint granted!")
else:
    print("Access denied.")
