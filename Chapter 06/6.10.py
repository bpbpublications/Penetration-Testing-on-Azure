From azure.mgmt.storage import StorageManagementClient
from azure.identity import DefaultAzureCredential
# Azure credentials and storage account details
credential = DefaultAzureCredential()
subscription_id = "your_subscription_id"
resource_group_name = "your_resource_group"
storage_account_name = "your_storage_account"
# Initialize StorageManagementClient
storage_client = StorageManagementClient(credential, subscription_id)

def rotate_storage_keys(storage_account_name, resource_group_name):
    try:
        # Regenerate the primary key
        keys = storage_client.storage_accounts.regenerate_key(
            resource_group_name,
            storage_account_name,
            key_name="key1"
        )
        print(f"New Primary Key: {keys.key1}")
    except Exception as e:
        print(f"Error rotating storage keys: {e}")
# Rotate storage keys
rotate_storage_keys(storage_account_name, resource_group_name)
