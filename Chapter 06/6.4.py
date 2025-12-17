From azure.mgmt.storage import StorageManagementClient
from azure.identity import DefaultAzureCredential
# Azure credentials and storage account details
credential = DefaultAzureCredential()
subscription_id = "your_subscription_id"
resource_group_name = "your_resource_group"
storage_account_name = "your_storage_account"
# Initialize StorageManagementClient
storage_client = StorageManagementClient(credential, subscription_id)
def enforce_https(storage_account_name, resource_group_name):
    try:
        # Get the storage account properties
        storage_account = storage_client.storage_accounts.get_properties(
            resource_group_name, storage_account_name
        )
        # Enforce HTTPS
        storage_account.enable_https_traffic_only = True
        storage_client.storage_accounts.update(
            resource_group_name, storage_account_name, storage_account
        )
        print(f"HTTPS enforced for storage account '{storage_account_name}'.")
    except Exception as e:
        print(f"Error enforcing HTTPS: {e}")
# Enforce HTTPS for the storage account
enforce_https(storage_account_name, resource_group_name)
