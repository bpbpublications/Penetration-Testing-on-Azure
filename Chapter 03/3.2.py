
from msal import ConfidentialClientApplication

# Initialize the Confidential Client Application to acquire tokens
app = ConfidentialClientApplication(
    client_id='your-client-id',
    client_credential='your-client-secret',
    authority='https://login.microsoftonline.com/your-tenant-id',
)

# Acquire an OAuth2 access token
token_response = 
app.acquire_token_for_client(scopes=["https://graph.microsoft.com/.default"])

# Print the acquired token (could be vulnerable to manipulation if intercepted)
print(f"Access token: {token_response['access_token']}")

# Use the token to access resources (e.g., Microsoft Graph)
headers = {'Authorization': 'Bearer ' + token_response['access_token']}
response = requests.get('https://graph.microsoft.com/v1.0/me', headers=headers)
print(response.json())
