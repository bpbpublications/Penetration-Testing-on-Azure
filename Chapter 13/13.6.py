from azure.identity import DefaultAzureCredential
from msgraph.core import GraphClient
# Authenticate
credential = DefaultAzureCredential()
client = GraphClient(credential=credential)
# List users
response = client.get('/users')
if response.status_code == 200:
    users = response.json().get('value', [])
    for user in users:
        print(f"User: {user['displayName']} - {user['userPrincipalName']}")
else:
    print(f"Failed to list users: {response.status_code}")
