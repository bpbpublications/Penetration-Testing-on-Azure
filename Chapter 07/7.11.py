import requests
roles = ["admin", "user", "manager", "guest"]
url = "https://example-app-service.azurewebsites.net/api/resource"
for a role in roles:
    headers = {"Authorization": f"Bearer valid_token_with_{role}"}
    response = requests.get(url, headers=headers)
    print(f"Role: {role}, Status Code: {response.status_code}")
    if response.status_code == 200:
        print(f"Access granted with role: {role}")
        break
