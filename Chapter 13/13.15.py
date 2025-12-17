from azure.identity import DefaultAzureCredential
from azure.mgmt.authorization import AuthorizationManagementClient
# Authenticate using default credentials
credential = DefaultAzureCredential()
subscription_id = 'your-subscription-id'
# Initialize the Authorization Management client
auth_client = AuthorizationManagementClient(credential, subscription_id)
# Define the role definition ID for the "Owner" role
owner_role_definition_id = '/subscriptions/{subscription_id}/providers/Microsoft.Authorization/roleDefinitions/{role-definition-id}'
# Retrieve all role assignments
role_assignments = auth_client.role_assignments.list()
# Identify assignments with the "Owner" role
for assignment in role_assignments:
    if assignment.role_definition_id.lower() == owner_role_definition_id.lower():
        print(f'High-privilege assignment found:')
        print(f'Principal ID: {assignment.principal_id}')
        print(f'Scope: {assignment.scope}')
        print('---')
