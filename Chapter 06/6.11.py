from azure. Storage.blob import BlobServiceClient
def list_all_containers_with_key(account_name, account_key):
    try:
        connection_string = f"DefaultEndpointsProtocol=https;AccountName={account_name};AccountKey={account_key};EndpointSuffix=core.windows.net"
        blob_service_client = BlobServiceClient.from_connection_string(connection_string)
        # List all containers
        containers = blob_service_client.list_containers()
        For a container in containers:
            print(f"Container Name: {container['name']}")
    Except Exception as e:
        print(f"Error listing containers: {e}")
# Simulate access with a compromised key
list_all_containers_with_key("your_account_name", "compromised_key")
