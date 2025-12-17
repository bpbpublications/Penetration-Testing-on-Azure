From azure. Storage.blob import BlobServiceClient, ContainerClient
import datetime
# Azure Storage connection string
connection_string = "your_connection_string_here"
# Initialize BlobServiceClient
blob_service_client = BlobServiceClient.from_connection_string(connection_string)
def analyze_blob_logs(container_name):
    try:
        # Get container client
        container_client = blob_service_client.get_container_client(container_name)

        # Fetch blobs in the container
        blob_list = container_client.list_blobs()
        for blob in blob_list:
            # Analyze blob properties for unusual access
            props = container_client.get_blob_client(blob).get_blob_properties()
            print(f"Blob Name: {blob.name}, Last Accessed: {props['last_modified']}")
    Except Exception as e:
        print(f"Error analyzing logs: {e}")
# Analyze logs for a specific container
analyze_blob_logs("example-container")
