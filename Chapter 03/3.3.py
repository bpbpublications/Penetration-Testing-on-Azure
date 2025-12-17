from azure.identity import DefaultAzureCredential
from azure.mgmt.authorization import AuthorizationManagementClient

# Authenticate using default Azure credentials (e.g., Azure CLI, environment variables)
credential = DefaultAzureCredential()

# Initialize the Authorization Management Client
subscription_id = 'your-subscription-id'
auth_client = AuthorizationManagementClient(credential, subscription_id)

# List role assignments
role_assignments = auth_client.role_assignments.list()

# Output the role assignments and their scopes
for role_assignment in role_assignments:
    print(f"Principal: {role_assignment.principal_id}, Role: {role_assignment.role_definition_id}, Scope: {role_assignment.scope}"
