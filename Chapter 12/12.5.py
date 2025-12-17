from azure.mgmt.authorization import AuthorizationManagementClient

auth_client = AuthorizationManagementClient(credential, subscription_id)
assignments = auth_client.role_assignments.list()

for assignment in assignments:
    if "Owner" in assignment.role_definition_id or "Contributor" in assignment.role_definition_id:
        print(f"High privilege role assigned: {assignment.principal_id}")
