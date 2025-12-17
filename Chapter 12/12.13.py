from azure.mgmt.storage import StorageManagementClient

storage_client = StorageManagementClient(credential, subscription_id)
resource_group = 'your-resource-group'
account_name = 'yourstorageaccount'

policy = storage_client.blob_services.get_service_properties(
    resource_group_name=resource_group,
    account_name=account_name
).delete_retention_policy

print("Immutability Enabled:", policy.enabled)
