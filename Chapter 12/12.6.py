from azure.mgmt.storage import StorageManagementClient
from azure.mgmt.storage.models import StorageAccountCreateParameters, Sku, Kind

storage_client = StorageManagementClient(credential, subscription_id)

params = StorageAccountCreateParameters(
    sku=Sku(name='Standard_LRS'),
    kind=Kind.storage_v2,
    location='eastus',
    allow_blob_public_access=True )
storage_client.storage_accounts.begin_create('your-rg', 'vulnstorageacct', params)
