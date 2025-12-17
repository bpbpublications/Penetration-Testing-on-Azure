import json
import os
from azure.storage.blob import BlobServiceClient
def main(req):
    try:
        data = req.get_json()
        blob_name = data.get("blob_name")

        connection_string = os.getenv("AZURE_STORAGE_CONNECTION_STRING")
        blob_service_client = BlobServiceClient.from_connection_string(connection_string)
        container_name = "my-container"
        blob_client = blob_service_client.get_blob_client(container=container_name, blob=blob_name)
        blob_content = blob_client.download_blob().readall()
        return json.dumps({"status": "success", "content": blob_content.decode("utf-8")})
    except Exception as e:
        return json.dumps({"status": "error", "message": str(e)})
