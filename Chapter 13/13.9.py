from azure.identity import InteractiveBrowserCredential
from msgraph.core import GraphClient
credential = InteractiveBrowserCredential()
client = GraphClient(credential=credential)
response = client.get('/users')
if response.status_code == 200:
    users = response.json().get('value', [])
    for user in users:
        print(f"User: {user['displayName']} | Principal: {user['userPrincipalName']}")
else:
    print(f"Error fetching users: {response.status_code}")
