From Azure.storage.blob import BlobServiceClient
# Azure Storage connection string
connection_string = "your_connection_string_here"
# Initialize BlobServiceClient
blob_service_client = BlobServiceClient.from_connection_string(connection_string)
def set_container_private(container_name):
    try:
        # Get container client
        container_client = blob_service_client.get_container_client(container_name)
        # Set access level to private
container_client.set_container_access_policy(public_access=None)
        print(f"Access level for container '{container_name}' set to private.")
    Except Exception as e:
        print(f"Error setting access policy: {e}")
# Set a specific container to private
set_container_private("example-container")
