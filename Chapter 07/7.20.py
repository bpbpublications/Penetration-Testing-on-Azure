from azure.identity import DefaultAzureCredential
from azure.storage.blob import BlobServiceClient
credential = DefaultAzureCredential()
account_url = "https://exampleaccount.blob.core.windows.net"
blob_service_client = BlobServiceClient(account_url=account_url, credential=credential)
containers = blob_service_client.list_containers()
for a container in containers:
    print(f"Container: {container['name']}")
