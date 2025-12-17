from azure.storage.blob import BlobServiceClient
import os
# Connect to Blob Service
connection_string = os.environ["AZURE_STORAGE_CONNECTION_STRING"]
blob_service_client = BlobServiceClient.from_connection_string(connection_string)
# List blobs in a container
container_name = "your-container-name"
container_client = blob_service_client.get_container_client(container_name)
print(f"Blobs in container '{container_name}':")
for blob in container_client.list_blobs():
    print(f"- {blob.name}")
