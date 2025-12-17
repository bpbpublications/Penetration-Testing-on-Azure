from   azure.identity import DefaultAzureCredential
from azure.mgmt.authorization import AuthorizationManagementClient
# Set up credentials and client
credential = DefaultAzureCredential()
authorization_client = AuthorizationManagementClient(credential, "<subscription_id>")
# Assign a "Virtual Machine Contributor" role with limited access
role_assignment = {
    "properties": {
        "roleDefinitionId": "/subscriptions/<subscription_id>/providers/Microsoft.Authorization/roleDefinitions/<role_definition_id>",
        "principalId": "<user_object_id>",
        "scope": "/subscriptions/<subscription_id>/resourceGroups/<resource_group>/providers/Microsoft.Compute/virtualMachines/<vm_name>"
    }
}
# Apply role assignment
authorization_client.role_assignments.create(
"/subscriptions/<subscription_id>/resourceGroups/<resource_group>/providers/Microsoft.Compute/virtualMachines/<vm_name>",
    "<role_assignment_name>",
    role_assignment
)
