from azure.mgmt.authorization import AuthorizationManagementClient
auth_client = AuthorizationManagementClient(credential, subscription_id)
scope = f"/subscriptions/{subscription_id}/resourceGroups/{resource_group}/providers/Microsoft.OperationalInsights/workspaces/{workspace_name}"
assignments = auth_client.role_assignments.list_for_scope(scope)
for assign in assignments:
    print(f"Principal ID: {assign.principal_id} -> Role: {assign.role_definition_id}")
