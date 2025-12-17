From azure. Storage.blob import BlobServiceClient
blob_service_client = BlobServiceClient(account_url="https://<account-name>.blob.core.windows.net", credential="<access-key>")
container_client = blob_service_client.get_container_client("<container-name>")
blob_list = container_client.list_blobs()
for blob in blob_list:
    print(blob.name)
