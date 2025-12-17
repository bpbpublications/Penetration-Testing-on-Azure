invalid_token = "invalid-token"

headers = {"Authorization": f"Bearer {invalid_token}"}
response = requests.get("https://api.snowcapcyber.azure-api.net/data", headers=headers)

print("Status Code:", response.status_code)
print("Response Body:", response.text)
