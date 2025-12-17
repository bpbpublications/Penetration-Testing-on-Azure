import requests
# Define the policy name to check
policy_name = 'Require MFA for All Users'
# Obtain an access token for Microsoft Graph API
access_token = 'your-access-token'
# Set the request headers
headers = {
    'Authorization': f'Bearer {access_token}',
    'Content-Type': 'application/json'
}
# Send a request to retrieve Conditional Access policies
response = requests.get(
    'https://graph.microsoft.com/v1.0/identity/conditionalAccess/policies',
    headers=headers
)
# Parse the response
policies = response.json().get('value', [])

# Check if the specified policy exists
policy_exists = any(policy['displayName'] == policy_name for policy in policies)
if policy_exists:
    print(f'Policy "{policy_name}" exists.')
else:
    print(f'Policy "{policy_name}" not found.')
